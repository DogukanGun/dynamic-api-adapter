"""Code generation for type-safe clients."""
from typing import Dict, Any
from jinja2 import Template, Environment


PYTHON_MODELS_TEMPLATE = """\"\"\"Auto-generated Pydantic models.\"\"\"
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


{% for endpoint, methods in endpoints.items() %}
# Models for {{ endpoint }}
{% for method, details in methods.items() %}
{% set schema = details.get('responses', {}).get('200', {}).get('schema', {}) %}
{% if schema.get('type') == 'object' %}
class {{ endpoint | class_name }}Response(BaseModel):
    \"\"\"Response model for {{ method }} {{ endpoint }}.\"\"\"
{% for prop_name, prop_schema in schema.get('properties', {}).items() %}
    {{ prop_name | field_name }}: {{ prop_schema | type_annotation }}{% if prop_name not in schema.get('required', []) %} = None{% endif %}
{% endfor %}

    class Config:
        from_attributes = True

{% endif %}
{% endfor %}
{% endfor %}
"""

PYTHON_CLIENT_TEMPLATE = """\"\"\"Auto-generated API client with Pydantic validation.\"\"\"
import httpx
from typing import Optional, Dict, Any, Type, TypeVar
from contextlib import asynccontextmanager
from pydantic import BaseModel, ValidationError

T = TypeVar('T', bound=BaseModel)


class {{ class_name }}Client:
    \"\"\"API Client for {{ base_url }}.\"\"\"

    def __init__(self, base_url: str, api_key: Optional[str] = None):
        self.base_url = base_url
        self.api_key = api_key
        self.client = httpx.AsyncClient(base_url=base_url)

    async def close(self):
        \"\"\"Close HTTP client.\"\"\"
        await self.client.aclose()

    @asynccontextmanager
    async def session(self):
        \"\"\"Context manager for client session.\"\"\"
        try:
            yield self
        finally:
            await self.close()

    async def request(
        self,
        method: str,
        endpoint: str,
        response_model: Optional[Type[T]] = None,
        **kwargs
    ) -> Any:
        \"\"\"Make HTTP request with optional validation.\"\"\"
        headers = {}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        resp = await self.client.request(method, endpoint, headers=headers, **kwargs)
        resp.raise_for_status()

        data = resp.json() if resp.text else {}

        if response_model:
            try:
                return response_model(**data)
            except ValidationError as e:
                raise ValueError(f"Response validation failed: {e}")

        return data

{% for endpoint, methods in endpoints.items() %}
    async def {{ endpoint | method_name }}(self) -> Dict[str, Any]:
        \"\"\"{{ endpoint }} endpoint.\"\"\"
        return await self.request("GET", "{{ endpoint }}")

{% endfor %}
"""

TYPESCRIPT_SCHEMAS_TEMPLATE = """/**
 * Auto-generated Zod schemas for validation
 */
import { z } from 'zod';

{% for endpoint, methods in endpoints.items() %}
// Schemas for {{ endpoint }}
{% for method, details in methods.items() %}
{% set schema = details.get('responses', {}).get('200', {}).get('schema', {}) %}
{% if schema.get('type') == 'object' %}
export const {{ endpoint | class_name }}Schema = z.object({
{% for prop_name, prop_schema in schema.get('properties', {}).items() %}
  {{ prop_name }}: {{ prop_schema | zod_type }}{% if prop_name not in schema.get('required', []) %}.optional(){% endif %},
{% endfor %}
});

export type {{ endpoint | class_name }} = z.infer<typeof {{ endpoint | class_name }}Schema>;

{% endif %}
{% endfor %}
{% endfor %}
"""

TYPESCRIPT_CLIENT_TEMPLATE = """/**
 * Auto-generated TypeScript client with Zod validation
 */
import { z, ZodSchema } from 'zod';

interface RequestConfig {
  headers?: Record<string, string>;
  params?: Record<string, any>;
  data?: Record<string, any>;
}

export class {{ class_name }}Client {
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

{% for endpoint, methods in endpoints.items() %}
  async {{ endpoint | method_name }}(): Promise<any> {
    return this.request('GET', '{{ endpoint }}');
  }

{% endfor %}
}
"""


def pascal_case(s: str) -> str:
    """Convert string to PascalCase."""
    return "".join(word.capitalize() for word in s.replace("-", "_").split("_"))


def snake_case(s: str) -> str:
    """Convert string to snake_case."""
    result = []
    for i, char in enumerate(s):
        if char.isupper() and i > 0:
            result.append("_")
            result.append(char.lower())
        else:
            result.append(char.lower())
    return "".join(result).replace("-", "_")


def method_name(endpoint: str) -> str:
    """Generate method name from endpoint."""
    # Remove leading slash
    path = endpoint.lstrip("/")
    # Remove path parameters like {id}
    path = path.replace("{", "_").replace("}", "")
    # Replace slashes and hyphens with underscores
    path = path.replace("/", "_").replace("-", "_")
    return snake_case(path) or "root"


def class_name(endpoint: str) -> str:
    """Generate class name from endpoint."""
    path = endpoint.lstrip("/").replace("/", "_").replace("-", "_")
    return pascal_case(path) or "Root"


def field_name(name: str) -> str:
    """Convert to valid Python field name."""
    # Handle reserved words
    reserved = {"class", "def", "return", "import", "from", "async", "await"}
    if name in reserved:
        return f"{name}_"
    return name


def type_annotation(schema: Dict[str, Any]) -> str:
    """Generate Python type annotation from JSON schema."""
    schema_type = schema.get("type")

    if schema_type == "string":
        return "str"
    elif schema_type == "integer":
        return "int"
    elif schema_type == "number":
        return "float"
    elif schema_type == "boolean":
        return "bool"
    elif schema_type == "array":
        items = schema.get("items", {})
        item_type = type_annotation(items) if items else "Any"
        return f"List[{item_type}]"
    elif schema_type == "object":
        return "Dict[str, Any]"
    else:
        return "Any"


def zod_type(schema: Dict[str, Any]) -> str:
    """Generate Zod type from JSON schema."""
    schema_type = schema.get("type")

    if schema_type == "string":
        return "z.string()"
    elif schema_type == "integer":
        return "z.number().int()"
    elif schema_type == "number":
        return "z.number()"
    elif schema_type == "boolean":
        return "z.boolean()"
    elif schema_type == "array":
        items = schema.get("items", {})
        item_type = zod_type(items) if items else "z.any()"
        return f"z.array({item_type})"
    elif schema_type == "object":
        return "z.record(z.any())"
    else:
        return "z.any()"


def go_type(schema: Dict[str, Any]) -> str:
    """Generate Go type from JSON schema."""
    schema_type = schema.get("type")

    if schema_type == "string":
        return "string"
    elif schema_type == "integer":
        return "int64"
    elif schema_type == "number":
        return "float64"
    elif schema_type == "boolean":
        return "bool"
    elif schema_type == "array":
        items = schema.get("items", {})
        item_type = go_type(items) if items else "interface{}"
        return f"[]{item_type}"
    elif schema_type == "object":
        return "map[string]interface{}"
    else:
        return "interface{}"


def rust_type(schema: Dict[str, Any]) -> str:
    """Generate Rust type from JSON schema."""
    schema_type = schema.get("type")

    if schema_type == "string":
        return "String"
    elif schema_type == "integer":
        return "i64"
    elif schema_type == "number":
        return "f64"
    elif schema_type == "boolean":
        return "bool"
    elif schema_type == "array":
        items = schema.get("items", {})
        item_type = rust_type(items) if items else "serde_json::Value"
        return f"Vec<{item_type}>"
    elif schema_type == "object":
        return "serde_json::Value"
    else:
        return "serde_json::Value"


def java_type(schema: Dict[str, Any]) -> str:
    """Generate Java type from JSON schema."""
    schema_type = schema.get("type")

    if schema_type == "string":
        return "String"
    elif schema_type == "integer":
        return "Integer"
    elif schema_type == "number":
        return "Double"
    elif schema_type == "boolean":
        return "Boolean"
    elif schema_type == "array":
        items = schema.get("items", {})
        item_type = java_type(items) if items else "Object"
        return f"List<{item_type}>"
    elif schema_type == "object":
        return "Map<String, Object>"
    else:
        return "Object"


def ruby_type(schema: Dict[str, Any]) -> str:
    """Generate Ruby type comment from JSON schema."""
    schema_type = schema.get("type")

    if schema_type == "string":
        return "String"
    elif schema_type == "integer":
        return "Integer"
    elif schema_type == "number":
        return "Float"
    elif schema_type == "boolean":
        return "TrueClass|FalseClass"
    elif schema_type == "array":
        return "Array"
    elif schema_type == "object":
        return "Hash"
    else:
        return "Object"


GO_CLIENT_TEMPLATE = """package client

import (
\t"context"
\t"encoding/json"
\t"io"
\t"net/http"
)

type Client struct {
\tBaseURL    string
\tHTTPClient *http.Client
}

func NewClient(baseURL string) *Client {
\treturn &Client{
\t\tBaseURL:    baseURL,
\t\tHTTPClient: &http.Client{},
\t}
}

{% for endpoint, methods in endpoints.items() %}
type {{ endpoint | class_name }}Response struct {
{% for method, details in methods.items() %}
{% set schema = details.get('responses', {}).get('200', {}).get('schema', {}) %}
{% if schema.get('type') == 'object' %}
{% for prop_name, prop_schema in schema.get('properties', {}).items() %}
\t{{ prop_name | class_name }} {{ prop_schema | go_type }} `json:"{{ prop_name }}"`
{% endfor %}
{% endif %}
{% endfor %}
}

{% for method, details in methods.items() %}
func (c *Client) {{ endpoint | class_name }}{{ method }}(ctx context.Context) (*{{ endpoint | class_name }}Response, error) {
\treq, err := http.NewRequestWithContext(ctx, "{{ method }}", c.BaseURL+"{{ endpoint }}", nil)
\tif err != nil {
\t\treturn nil, err
\t}

\tresp, err := c.HTTPClient.Do(req)
\tif err != nil {
\t\treturn nil, err
\t}
\tdefer resp.Body.Close()

\tbody, err := io.ReadAll(resp.Body)
\tif err != nil {
\t\treturn nil, err
\t}

\tvar result {{ endpoint | class_name }}Response
\tif err := json.Unmarshal(body, &result); err != nil {
\t\treturn nil, err
\t}

\treturn &result, nil
}
{% endfor %}
{% endfor %}
"""

RUST_CLIENT_TEMPLATE = """use anyhow::Result;
use serde::{Deserialize, Serialize};

{% for endpoint, methods in endpoints.items() %}
#[derive(Debug, Deserialize, Serialize)]
pub struct {{ endpoint | class_name }}Response {
{% for method, details in methods.items() %}
{% set schema = details.get('responses', {}).get('200', {}).get('schema', {}) %}
{% if schema.get('type') == 'object' %}
{% for prop_name, prop_schema in schema.get('properties', {}).items() %}
    pub {{ prop_name | snake_case }}: {{ prop_schema | rust_type }},
{% endfor %}
{% endif %}
{% endfor %}
}
{% endfor %}

pub struct Client {
    base_url: String,
    client: reqwest::Client,
}

impl Client {
    pub fn new(base_url: &str) -> Self {
        Self {
            base_url: base_url.to_string(),
            client: reqwest::Client::new(),
        }
    }

{% for endpoint, methods in endpoints.items() %}
{% for method, details in methods.items() %}
    pub async fn {{ endpoint | method_name }}_{{ method | lower }}(&self) -> Result<{{ endpoint | class_name }}Response> {
        let resp = self
            .client
            .{{ method | lower }}(&format!("{}{}", self.base_url, "{{ endpoint }}"))
            .send()
            .await?
            .json::<{{ endpoint | class_name }}Response>()
            .await?;
        Ok(resp)
    }
{% endfor %}
{% endfor %}
}
"""

JAVA_CLIENT_TEMPLATE = """package com.apiclient;

import com.fasterxml.jackson.databind.ObjectMapper;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.net.URI;
import java.util.*;

{% for endpoint, methods in endpoints.items() %}
class {{ endpoint | class_name }}Response {
{% for method, details in methods.items() %}
{% set schema = details.get('responses', {}).get('200', {}).get('schema', {}) %}
{% if schema.get('type') == 'object' %}
{% for prop_name, prop_schema in schema.get('properties', {}).items() %}
    public {{ prop_schema | java_type }} {{ prop_name }};
{% endfor %}
{% endif %}
{% endfor %}
}
{% endfor %}

public class {{ class_name }}Client {
    private final String baseUrl;
    private final HttpClient client;
    private final ObjectMapper mapper;

    public {{ class_name }}Client(String baseUrl) {
        this.baseUrl = baseUrl;
        this.client = HttpClient.newHttpClient();
        this.mapper = new ObjectMapper();
    }

{% for endpoint, methods in endpoints.items() %}
{% for method, details in methods.items() %}
    public {{ endpoint | class_name }}Response {{ endpoint | method_name }}_{{ method | lower }}() throws Exception {
        HttpRequest request = HttpRequest.newBuilder()
            .uri(new URI(baseUrl + "{{ endpoint }}"))
            .{{ method | lower }}()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
        return mapper.readValue(response.body(), {{ endpoint | class_name }}Response.class);
    }
{% endfor %}
{% endfor %}
}
"""

RUBY_CLIENT_TEMPLATE = """require 'faraday'
require 'json'

module ApiClient
  class Client
    # @param base_url [String]
    def initialize(base_url:)
      @base_url = base_url
      @conn = Faraday.new(url: base_url)
    end

{% for endpoint, methods in endpoints.items() %}
{% for method, details in methods.items() %}
    # {{ method }} {{ endpoint }}
    # @return [Hash]
    def {{ endpoint | method_name }}_{{ method | lower }}
      response = @conn.{{ method | lower }}("{{ endpoint }}")
      JSON.parse(response.body)
    end
{% endfor %}
{% endfor %}
  end
end
"""


class ClientGenerator:
    """Generate type-safe clients."""

    @staticmethod
    def generate_python_models(base_url: str, endpoints: Dict[str, Dict[str, Any]]) -> str:
        """Generate Python Pydantic models."""
        env = Environment()
        env.filters['method_name'] = method_name
        env.filters['class_name'] = class_name
        env.filters['field_name'] = field_name
        env.filters['type_annotation'] = type_annotation
        template = env.from_string(PYTHON_MODELS_TEMPLATE)

        return template.render(endpoints=endpoints)

    @staticmethod
    def generate_python(base_url: str, endpoints: Dict[str, Dict[str, Any]]) -> str:
        """Generate Python async client with Pydantic."""
        env = Environment()
        env.filters['method_name'] = method_name
        env.filters['class_name'] = class_name
        template = env.from_string(PYTHON_CLIENT_TEMPLATE)

        class_name_str = pascal_case(urlparse(base_url).netloc.replace(".", "_"))

        return template.render(
            base_url=base_url,
            class_name=class_name_str,
            endpoints=endpoints,
        )

    @staticmethod
    def generate_typescript_schemas(base_url: str, endpoints: Dict[str, Dict[str, Any]]) -> str:
        """Generate TypeScript Zod schemas."""
        env = Environment()
        env.filters['class_name'] = class_name
        env.filters['zod_type'] = zod_type
        template = env.from_string(TYPESCRIPT_SCHEMAS_TEMPLATE)

        return template.render(endpoints=endpoints)

    @staticmethod
    def generate_typescript(base_url: str, endpoints: Dict[str, Dict[str, Any]]) -> str:
        """Generate TypeScript client with Zod."""
        env = Environment()
        env.filters['method_name'] = method_name
        env.filters['class_name'] = class_name
        template = env.from_string(TYPESCRIPT_CLIENT_TEMPLATE)

        class_name_str = pascal_case(urlparse(base_url).netloc.replace(".", "_"))

        return template.render(
            base_url=base_url,
            class_name=class_name_str,
            endpoints=endpoints,
        )

    @staticmethod
    def generate_go(base_url: str, endpoints: Dict[str, Dict[str, Any]]) -> str:
        """Generate Go client."""
        env = Environment()
        env.filters['method_name'] = method_name
        env.filters['class_name'] = class_name
        env.filters['snake_case'] = snake_case
        env.filters['go_type'] = go_type
        template = env.from_string(GO_CLIENT_TEMPLATE)

        return template.render(
            base_url=base_url,
            endpoints=endpoints,
        )

    @staticmethod
    def generate_rust(base_url: str, endpoints: Dict[str, Dict[str, Any]]) -> str:
        """Generate Rust client."""
        env = Environment()
        env.filters['method_name'] = method_name
        env.filters['class_name'] = class_name
        env.filters['snake_case'] = snake_case
        env.filters['rust_type'] = rust_type
        env.filters['lower'] = lambda s: s.lower()
        template = env.from_string(RUST_CLIENT_TEMPLATE)

        return template.render(
            base_url=base_url,
            endpoints=endpoints,
        )

    @staticmethod
    def generate_java(base_url: str, endpoints: Dict[str, Dict[str, Any]]) -> str:
        """Generate Java client."""
        env = Environment()
        env.filters['method_name'] = method_name
        env.filters['class_name'] = class_name
        env.filters['java_type'] = java_type
        env.filters['lower'] = lambda s: s.lower()
        template = env.from_string(JAVA_CLIENT_TEMPLATE)

        class_name_str = pascal_case(urlparse(base_url).netloc.replace(".", "_"))

        return template.render(
            base_url=base_url,
            class_name=class_name_str,
            endpoints=endpoints,
        )

    @staticmethod
    def generate_ruby(base_url: str, endpoints: Dict[str, Dict[str, Any]]) -> str:
        """Generate Ruby client."""
        env = Environment()
        env.filters['method_name'] = method_name
        env.filters['ruby_type'] = ruby_type
        env.filters['lower'] = lambda s: s.lower()
        template = env.from_string(RUBY_CLIENT_TEMPLATE)

        return template.render(
            base_url=base_url,
            endpoints=endpoints,
        )


def urlparse(url: str):
    """Parse URL to extract netloc."""
    from urllib.parse import urlparse as _urlparse
    return _urlparse(url)
