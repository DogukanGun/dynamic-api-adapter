"""Auto-generated API client with Pydantic validation."""
import httpx
from typing import Optional, Dict, Any, Type, TypeVar
from contextlib import asynccontextmanager
from pydantic import BaseModel, ValidationError

T = TypeVar('T', bound=BaseModel)


class ApiExampleComClient:
    """API Client for https://api.example.com."""

    def __init__(self, base_url: str, api_key: Optional[str] = None):
        self.base_url = base_url
        self.api_key = api_key
        self.client = httpx.AsyncClient(base_url=base_url)

    async def close(self):
        """Close HTTP client."""
        await self.client.aclose()

    @asynccontextmanager
    async def session(self):
        """Context manager for client session."""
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
        """Make HTTP request with optional validation."""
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


    async def users(self) -> Dict[str, Any]:
        """/users endpoint."""
        return await self.request("GET", "/users")


    async def products(self) -> Dict[str, Any]:
        """/products endpoint."""
        return await self.request("GET", "/products")

