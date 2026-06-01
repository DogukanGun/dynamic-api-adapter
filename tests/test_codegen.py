"""Tests for code generation."""
import pytest
from src.codegen import (
    pascal_case,
    snake_case,
    method_name,
    ClientGenerator,
)


class TestCaseConversion:
    """Test case conversion utilities."""

    def test_pascal_case(self):
        assert pascal_case("hello_world") == "HelloWorld"
        assert pascal_case("user-name") == "UserName"
        assert pascal_case("api") == "Api"

    def test_snake_case(self):
        assert snake_case("HelloWorld") == "hello_world"
        assert snake_case("getUserName") == "get_user_name"
        assert snake_case("API") == "a_p_i"

    def test_method_name(self):
        assert method_name("/users") == "users"
        assert method_name("/users/{id}") == "users__id"
        assert method_name("/api/v1/users") == "api_v1_users"
        assert method_name("/") == "root"


class TestClientGenerator:
    """Test client generation."""

    def test_generate_python_client(self):
        """Test Python client generation."""
        base_url = "https://api.example.com"
        endpoints = {
            "/users": {
                "GET": {
                    "responses": {
                        "200": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "id": {"type": "integer"},
                                    "name": {"type": "string"}
                                }
                            }
                        }
                    }
                }
            }
        }

        code = ClientGenerator.generate_python(base_url, endpoints)

        assert "class" in code
        assert "AsyncClient" in code or "async" in code
        assert "example.com" in code or "ExampleCom" in code

    def test_generate_typescript_client(self):
        """Test TypeScript client generation."""
        base_url = "https://api.example.com"
        endpoints = {
            "/users": {
                "GET": {
                    "responses": {
                        "200": {
                            "schema": {
                                "type": "object"
                            }
                        }
                    }
                }
            }
        }

        code = ClientGenerator.generate_typescript(base_url, endpoints)

        assert "class" in code
        assert "fetch" in code or "request" in code
        assert "example.com" in code or "ExampleCom" in code

    def test_python_client_structure(self):
        """Test structure of generated Python client."""
        base_url = "https://api.example.com"
        endpoints = {
            "/users": {"GET": {"responses": {"200": {"schema": {}}}}},
            "/posts": {"GET": {"responses": {"200": {"schema": {}}}}}
        }

        code = ClientGenerator.generate_python(base_url, endpoints)

        assert "__init__" in code
        assert "async" in code
        assert "self.base_url" in code

    def test_typescript_client_structure(self):
        """Test structure of generated TypeScript client."""
        base_url = "https://api.example.com"
        endpoints = {
            "/users": {"GET": {"responses": {"200": {"schema": {}}}}}
        }

        code = ClientGenerator.generate_typescript(base_url, endpoints)

        assert "class" in code
        assert "constructor" in code
        assert "private" in code or "baseUrl" in code


class TestPydanticModels:
    """Test Pydantic model generation."""

    def test_generate_python_models(self):
        """Test Python Pydantic model generation."""
        endpoints = {
            "/users": {
                "GET": {
                    "responses": {
                        "200": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "id": {"type": "integer"},
                                    "name": {"type": "string"},
                                    "email": {"type": "string"}
                                },
                                "required": ["id", "name"]
                            }
                        }
                    }
                }
            }
        }

        code = ClientGenerator.generate_python_models("https://api.example.com", endpoints)

        assert "BaseModel" in code
        assert "pydantic" in code or "Pydantic" in code
        assert "id" in code
        assert "name" in code

    def test_type_annotations(self):
        """Test type annotation generation."""
        from src.codegen import type_annotation

        assert type_annotation({"type": "string"}) == "str"
        assert type_annotation({"type": "integer"}) == "int"
        assert type_annotation({"type": "number"}) == "float"
        assert type_annotation({"type": "boolean"}) == "bool"
        assert "List" in type_annotation({"type": "array", "items": {"type": "string"}})
        assert "Dict" in type_annotation({"type": "object"})


class TestZodSchemas:
    """Test Zod schema generation."""

    def test_generate_typescript_schemas(self):
        """Test TypeScript Zod schema generation."""
        endpoints = {
            "/users": {
                "GET": {
                    "responses": {
                        "200": {
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "id": {"type": "integer"},
                                    "name": {"type": "string"}
                                },
                                "required": ["id", "name"]
                            }
                        }
                    }
                }
            }
        }

        code = ClientGenerator.generate_typescript_schemas("https://api.example.com", endpoints)

        assert "z.object" in code or "z.string" in code
        assert "zod" in code or "z.infer" in code
        assert "Schema" in code

    def test_zod_types(self):
        """Test Zod type generation."""
        from src.codegen import zod_type

        assert "z.string()" in zod_type({"type": "string"})
        assert "z.number()" in zod_type({"type": "integer"})
        assert "z.number()" in zod_type({"type": "number"})
        assert "z.boolean()" in zod_type({"type": "boolean"})
        assert "z.array" in zod_type({"type": "array"})
        assert "z.record" in zod_type({"type": "object"})


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
