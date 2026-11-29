/**
 * Tests for Refactored HTTP Client Module - S02
 */

import { describe, it, expect } from 'node:test';
import { fetchWithRetryAndValidation, fetchWithRetry, validateResponse, isRetryableError, isValidResponseStatus } from './http_client_refactored';
import { RequestConfig } from './types';

describe('Refactored HTTP Client Module', () => {
    describe('Separated Functions', () => {
        it('should have separate retry function', async () => {
            expect(typeof fetchWithRetry).toBe('function');
        });

        it('should have separate validation function', async () => {
            expect(typeof validateResponse).toBe('function');
        });

        it('should have separate isRetryableError function', async () => {
            expect(typeof isRetryableError).toBe('function');
        });

        it('should have separate isValidResponseStatus function', async () => {
            expect(typeof isValidResponseStatus).toBe('function');
        });
    });

    describe('isValidResponseStatus', () => {
        it('should return true for 200', () => {
            expect(isValidResponseStatus(200)).toBe(true);
        });

        it('should return true for 201', () => {
            expect(isValidResponseStatus(201)).toBe(true);
        });

        it('should return false for 404', () => {
            expect(isValidResponseStatus(404)).toBe(false);
        });

        it('should return false for 500', () => {
            expect(isValidResponseStatus(500)).toBe(false);
        });
    });

    describe('isRetryableError', () => {
        it('should identify ECONNRESET as retryable', () => {
            const error = new Error('Connection reset: ECONNRESET');
            expect(isRetryableError(error)).toBe(true);
        });

        it('should identify ETIMEDOUT as retryable', () => {
            const error = new Error('Request timed out: ETIMEDOUT');
            expect(isRetryableError(error)).toBe(true);
        });

        it('should identify non-retryable errors', () => {
            const error = new Error('Invalid response');
            expect(isRetryableError(error)).toBe(false);
        });
    });
});