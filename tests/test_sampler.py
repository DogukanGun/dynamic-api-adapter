"""Tests for endpoint sampling."""
import pytest
import json
from unittest.mock import AsyncMock, patch, MagicMock
from src.sampler import EndpointSampler


class TestEndpointSampler:
    """Test endpoint discovery and sampling."""

    def test_init(self):
        sampler = EndpointSampler("https://api.example.com")
        assert sampler.base_url == "https://api.example.com"
        assert sampler.timeout == 10
        assert sampler.max_endpoints == 50

    def test_extract_endpoints_from_openapi(self):
        sampler = EndpointSampler("https://api.example.com")

        spec = {
            "paths": {
                "/users": {
                    "get": {},
                    "post": {}
                },
                "/posts": {
                    "get": {},
                    "delete": {}
                }
            }
        }

        endpoints = sampler._extract_endpoints_from_openapi(spec)
        assert len(endpoints) == 4
        assert ("/users", "GET") in endpoints
        assert ("/users", "POST") in endpoints
        assert ("/posts", "GET") in endpoints
        assert ("/posts", "DELETE") in endpoints

    @pytest.mark.asyncio
    async def test_sample_endpoint_success(self):
        """Test successful endpoint sampling."""
        sampler = EndpointSampler("https://api.example.com")

        # Create a real mock object for response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = '{"id": 1, "name": "Test"}'
        mock_response.json = MagicMock(return_value={"id": 1, "name": "Test"})

        mock_client = AsyncMock()

        async def mock_get(*args, **kwargs):
            return mock_response

        mock_client.get = mock_get

        result = await sampler.sample_endpoint(mock_client, "/users", "GET")

        assert result == {"id": 1, "name": "Test"}
        assert "GET /users" in sampler.responses

    @pytest.mark.asyncio
    async def test_sample_endpoint_empty_response(self):
        """Test sampling endpoint with empty response."""
        sampler = EndpointSampler("https://api.example.com")

        mock_response = AsyncMock()
        mock_response.status_code = 204
        mock_response.text = ""

        mock_client = AsyncMock()
        mock_client.delete = AsyncMock(return_value=mock_response)

        result = await sampler.sample_endpoint(mock_client, "/users/1", "DELETE")

        assert result == {}

    @pytest.mark.asyncio
    async def test_sample_endpoint_failure(self):
        """Test sampling endpoint that returns error."""
        sampler = EndpointSampler("https://api.example.com")

        mock_response = AsyncMock()
        mock_response.status_code = 404

        mock_client = AsyncMock()
        mock_client.get = AsyncMock(return_value=mock_response)

        result = await sampler.sample_endpoint(mock_client, "/nonexistent", "GET")

        assert result is None

    def test_extract_endpoints_empty_spec(self):
        sampler = EndpointSampler("https://api.example.com")
        endpoints = sampler._extract_endpoints_from_openapi({})
        assert len(endpoints) == 0

    def test_extract_endpoints_no_paths(self):
        sampler = EndpointSampler("https://api.example.com")
        spec = {"swagger": "2.0", "info": {}}
        endpoints = sampler._extract_endpoints_from_openapi(spec)
        assert len(endpoints) == 0
