/**
 * Auto-generated TypeScript client with Zod validation
 */
import { z, ZodSchema } from 'zod';

interface RequestConfig {
  headers?: Record<string, string>;
  params?: Record<string, any>;
  data?: Record<string, any>;
}

export class ApiExampleComClient {
  private baseUrl: string;
  private apiKey?: string;

  constructor(baseUrl: string, apiKey?: string) {
    this.baseUrl = baseUrl;
    this.apiKey = apiKey;
  }

  private getHeaders(): Record<string, string> {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
    };

    if (this.apiKey) {
      headers['Authorization'] = `Bearer ${this.apiKey}`;
    }

    return headers;
  }

  private async request<T>(
    method: string,
    endpoint: string,
    schema?: ZodSchema<T>,
    config?: RequestConfig
  ): Promise<T | any> {
    const url = `${this.baseUrl}${endpoint}`;
    const options: RequestInit = {
      method,
      headers: this.getHeaders(),
    };

    if (config?.data) {
      options.body = JSON.stringify(config.data);
    }

    const response = await fetch(url, options);
    if (!response.ok) {
      throw new Error(`API Error: ${response.statusText}`);
    }

    const text = await response.text();
    const data = text ? JSON.parse(text) : null;

    if (schema) {
      try {
        return schema.parse(data);
      } catch (error) {
        throw new Error(`Response validation failed: ${error}`);
      }
    }

    return data;
  }


  async users(): Promise<any> {
    return this.request('GET', '/users');
  }


  async products(): Promise<any> {
    return this.request('GET', '/products');
  }


}