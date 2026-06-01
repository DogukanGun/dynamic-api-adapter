"""Smart endpoint discovery and sampling."""
import asyncio
import httpx
from typing import Dict, List, Optional, Set, Tuple
from urllib.parse import urljoin, urlparse
import json


class EndpointSampler:
    """Discovers and samples API endpoints."""

    def __init__(self, base_url: str, timeout: int = 10, max_endpoints: int = 50):
        self.base_url = base_url
        self.timeout = timeout
        self.max_endpoints = max_endpoints
        self.discovered_endpoints: Set[Tuple[str, str]] = set()
        self.responses: Dict[str, dict] = {}
        self.openapi_spec: Optional[dict] = None

    async def discover_endpoints(self, client: httpx.AsyncClient) -> Set[Tuple[str, str]]:
        """Try various discovery methods to find endpoints."""
        endpoints = set()

        # Try common discovery endpoints
        discovery_paths = [
            "/openapi.json",
            "/swagger.json",
            "/.well-known/openapi.json",
            "/api/docs",
            "/docs/swagger.json",
            "/v1/docs",
            "/__docs__/openapi.json",
        ]

        for path in discovery_paths:
            try:
                url = urljoin(self.base_url, path)
                resp = await client.get(url, timeout=self.timeout)
                if resp.status_code == 200:
                    try:
                        spec = resp.json()
                        self.openapi_spec = spec
                        endpoints.update(self._extract_endpoints_from_openapi(spec))
                    except json.JSONDecodeError:
                        pass
            except (httpx.RequestError, asyncio.TimeoutError):
                pass

        # Try OPTIONS method on base URL
        try:
            resp = await client.options(self.base_url, timeout=self.timeout)
            if "Allow" in resp.headers:
                methods = resp.headers["Allow"].split(",")
                endpoints.add(("/", methods[0].strip()))
        except (httpx.RequestError, asyncio.TimeoutError):
            pass

        # Try health/status endpoints
        health_paths = ["/health", "/status", "/ping", "/api/health", "/healthz"]
        for path in health_paths:
            try:
                url = urljoin(self.base_url, path)
                resp = await client.get(url, timeout=self.timeout)
                if resp.status_code in (200, 204):
                    endpoints.add((path, "GET"))
            except (httpx.RequestError, asyncio.TimeoutError):
                pass

        self.discovered_endpoints = endpoints
        return endpoints

    def _extract_endpoints_from_openapi(self, spec: dict) -> Set[Tuple[str, str]]:
        """Extract endpoints from OpenAPI/Swagger spec."""
        endpoints = set()

        if "paths" in spec:
            for path, methods in spec["paths"].items():
                for method in ["get", "post", "put", "delete", "patch", "head"]:
                    if method in methods:
                        endpoints.add((path, method.upper()))

        return endpoints

    def _resolve_schema_ref(self, schema: dict) -> dict:
        """Resolve $ref in schema to actual schema."""
        if not isinstance(schema, dict):
            return schema

        if "$ref" in schema:
            ref_path = schema["$ref"].split("/")[-1]
            components = self.openapi_spec.get("components", {}) if self.openapi_spec else {}
            schemas = components.get("schemas", {})
            return self._resolve_schema_ref(schemas.get(ref_path, {}))

        return schema

    def _extract_example_from_schema(self, schema: dict, depth: int = 0) -> dict:
        """Generate a synthetic example from a JSON schema."""
        if not isinstance(schema, dict) or depth > 5:
            return {}

        # Resolve references
        schema = self._resolve_schema_ref(schema)

        schema_type = schema.get("type")
        if not schema_type and "properties" in schema:
            schema_type = "object"
        if not schema_type and "items" in schema:
            schema_type = "array"

        if schema_type == "object":
            props = schema.get("properties", {})
            example = {}
            for prop_name, prop_schema in props.items():
                example[prop_name] = self._extract_example_from_schema(prop_schema, depth + 1)
            return example

        elif schema_type == "array":
            items_schema = schema.get("items", {})
            item_example = self._extract_example_from_schema(items_schema, depth + 1)
            return [item_example] if item_example else []

        elif schema_type == "string":
            return schema.get("example", "example")

        elif schema_type == "integer":
            return schema.get("example", 1)

        elif schema_type == "number":
            return schema.get("example", 1.0)

        elif schema_type == "boolean":
            return schema.get("example", True)

        elif schema_type == "null":
            return None

        return {}

    def _extract_responses_from_openapi(self) -> Dict[str, dict]:
        """Extract example responses from OpenAPI spec."""
        responses = {}
        if not self.openapi_spec or "paths" not in self.openapi_spec:
            return responses

        for path, methods in self.openapi_spec["paths"].items():
            for method_name, method_spec in methods.items():
                if method_name not in ["get", "post", "put", "delete", "patch", "head"]:
                    continue

                method_upper = method_name.upper()
                response_spec = method_spec.get("responses", {})

                # Try to find a 200 response
                for status in ["200", "201", "default"]:
                    if status in response_spec:
                        resp = response_spec[status]
                        content = resp.get("content", {})

                        # Look for JSON content
                        if "application/json" in content:
                            schema = content["application/json"].get("schema", {})
                            example = self._extract_example_from_schema(schema)
                            # Always add, even if empty, to represent all discovered endpoints
                            responses[f"{method_upper} {path}"] = example if isinstance(example, dict) else {}
                            break

        return responses

    async def sample_endpoint(self, client: httpx.AsyncClient, endpoint: str, method: str = "GET") -> Optional[dict]:
        """Sample a single endpoint and get response."""
        url = urljoin(self.base_url, endpoint)

        try:
            if method == "GET":
                resp = await client.get(url, timeout=self.timeout, follow_redirects=True)
            elif method == "POST":
                resp = await client.post(url, timeout=self.timeout, follow_redirects=True, json={})
            elif method == "PUT":
                resp = await client.put(url, timeout=self.timeout, follow_redirects=True, json={})
            elif method == "DELETE":
                resp = await client.delete(url, timeout=self.timeout, follow_redirects=True)
            else:
                return None

            if resp.status_code in (200, 201, 204):
                try:
                    data = resp.json() if resp.text else {}
                    self.responses[f"{method} {endpoint}"] = data
                    return data
                except json.JSONDecodeError:
                    return None
        except (httpx.RequestError, asyncio.TimeoutError):
            pass

        return None

    async def smart_sample(self, limit: Optional[int] = None) -> Dict[str, dict]:
        """Intelligently sample endpoints with limit."""
        limit = limit or self.max_endpoints

        async with httpx.AsyncClient() as client:
            # Discover endpoints
            await self.discover_endpoints(client)

            endpoints_to_sample = list(self.discovered_endpoints)[:limit]

            # Sample in parallel
            tasks = [
                self.sample_endpoint(client, endpoint, method)
                for endpoint, method in endpoints_to_sample
            ]

            await asyncio.gather(*tasks, return_exceptions=True)

        # If we have an OpenAPI spec, use it to fill in endpoints that didn't get sampled
        if self.openapi_spec:
            openapi_responses = self._extract_responses_from_openapi()
            for key, example in openapi_responses.items():
                if key not in self.responses:
                    self.responses[key] = example

        return self.responses

    async def run_async(self) -> Dict[str, dict]:
        """Run sampling asynchronously."""
        return await self.smart_sample()

    def run(self) -> Dict[str, dict]:
        """Run sampling synchronously."""
        return asyncio.run(self.smart_sample())
