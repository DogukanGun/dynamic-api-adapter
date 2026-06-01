"""Pytest configuration and fixtures."""
import pytest
import json
from pathlib import Path


@pytest.fixture
def mock_api_responses():
    """Fixture providing mock API responses."""
    return {
        "GET /users": [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"},
        ],
        "GET /posts": [
            {"id": 1, "title": "First Post", "author_id": 1, "likes": 10},
            {"id": 2, "title": "Second Post", "author_id": 1, "likes": 25},
        ],
        "POST /comments": [
            {"id": 1, "text": "Great post!", "author_id": 2, "post_id": 1},
        ],
    }


@pytest.fixture
def sample_schema_file(tmp_path):
    """Fixture providing a sample schema file."""
    schema = {
        "endpoints": {
            "/users": {
                "GET": {
                    "responses": {
                        "200": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "id": {"type": "integer"},
                                    "name": {"type": "string"},
                                }
                            }
                        }
                    }
                }
            }
        },
        "version": "1.0"
    }

    schema_path = tmp_path / "schema.json"
    schema_path.write_text(json.dumps(schema))
    return schema_path
