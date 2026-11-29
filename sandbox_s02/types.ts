/**
 * Type definitions for HTTP Client Module
 */

export interface RequestConfig {
    method?: 'GET' | 'POST' | 'PUT' | 'DELETE';
    headers?: Record<string, string>;
    body?: any;
}

export interface ResponseData {
    url: string;
    status: number;
    data: any;
    retryCount: number;
}