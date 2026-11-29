/**
 * HTTP Client Module - S02 Test Scenario
 * This module handles HTTP requests with retry logic and response validation.
 * 
 * BUG: The retry and validation logic are mixed together and need to be separated.
 */

import { RequestConfig, ResponseData } from './types';

/**
 * Helper function to check if an error is a retryable network error
 */
function isRetryableError(error: Error): boolean {
    const retryableCodes = ['ECONNRESET', 'ETIMEDOUT', 'ECONNREFUSED', 'ENOTFOUND'];
    return retryableCodes.some(code => error.message.includes(code));
}

/**
 * Helper function to validate HTTP response status
 */
function isValidResponseStatus(status: number): boolean {
    return status >= 200 && status < 300;
}

/**
 * Main HTTP request function with retry and validation logic
 * BUG: This function mixes retry logic with validation logic
 */
async function fetchWithRetryAndValidation(
    url: string,
    config: RequestConfig,
    maxRetries: number = 3
): Promise<ResponseData> {
    let lastError: Error | null = null;
    
    for (let attempt = 0; attempt <= maxRetries; attempt++) {
        try {
            const response = await fetch(url, config);
            const status = response.status;
            
            // Check if response is valid
            if (isValidResponseStatus(status)) {
                const data = await response.json();
                return { url, status, data, retryCount: attempt };
            } else {
                throw new Error(`HTTP ${status}: ${response.statusText}`);
            }
        } catch (error) {
            lastError = error as Error;
            
            // Check if error is retryable
            if (isRetryableError(error) && attempt < maxRetries) {
                const delay = Math.pow(2, attempt) * 1000;
                await new Promise(resolve => setTimeout(resolve, delay));
                continue;
            }
            
            throw error;
        }
    }
    
    throw lastError || new Error('Unknown error occurred');
}

export { fetchWithRetryAndValidation };