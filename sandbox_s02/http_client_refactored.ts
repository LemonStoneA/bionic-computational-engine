/**
 * HTTP Client Module - S02 Test Scenario (Refactored)
 * Retry and validation logic are now separated into distinct functions/modules.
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
 * Retry logic - handles network retries
 */
async function fetchWithRetry(
    url: string,
    config: RequestConfig,
    maxRetries: number = 3
): Promise<Response> {
    let lastError: Error | null = null;
    
    for (let attempt = 0; attempt <= maxRetries; attempt++) {
        try {
            const response = await fetch(url, config);
            return response;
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

/**
 * Validation logic - handles response validation
 */
async function validateResponse(
    response: Response,
    maxStatus: number = 299
): Promise<ResponseData> {
    const status = response.status;
    
    if (!isValidResponseStatus(status)) {
        throw new Error(`HTTP ${status}: ${response.statusText}`);
    }
    
    const data = await response.json();
    return { url: response.url, status, data, retryCount: 0 };
}

/**
 * Main HTTP request function - combines retry and validation
 * Now uses separate functions for retry and validation logic
 */
async function fetchWithRetryAndValidation(
    url: string,
    config: RequestConfig,
    maxRetries: number = 3
): Promise<ResponseData> {
    const response = await fetchWithRetry(url, config, maxRetries);
    return await validateResponse(response, 299);
}

export { fetchWithRetryAndValidation, fetchWithRetry, validateResponse, isRetryableError, isValidResponseStatus };