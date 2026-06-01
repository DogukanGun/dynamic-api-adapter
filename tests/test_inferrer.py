"""Tests for schema inference."""
import pytest
from src.inferrer import (
    infer_type,
    infer_property_schema,
    infer_object_schema,
    infer_endpoint_schema,
    merge_schemas,
    SchemaInferrer,
    JSONSchemaType,
)


class TestTypeInference:
    """Test type inference from values."""

    def test_infer_string(self):
        assert infer_type("hello") == JSONSchemaType.STRING

    def test_infer_integer(self):
        assert infer_type(42) == JSONSchemaType.INTEGER

    def test_infer_float(self):
        assert infer_type(3.14) == JSONSchemaType.NUMBER

    def test_infer_boolean(self):
        assert infer_type(True) == JSONSchemaType.BOOLEAN

    def test_infer_null(self):
        assert infer_type(None) == JSONSchemaType.NULL

    def test_infer_array(self):
        assert infer_type([1, 2, 3]) == JSONSchemaType.ARRAY

    def test_infer_object(self):
        assert infer_type({"key": "value"}) == JSONSchemaType.OBJECT


class TestPropertyInference:
    """Test property schema inference."""

    def test_simple_string_property(self):
        schema = infer_property_schema("hello")
        assert schema["type"] == "string"

    def test_simple_integer_property(self):
        schema = infer_property_schema(42)
        assert schema["type"] == "integer"

    def test_array_of_integers(self):
        schema = infer_property_schema([1, 2, 3])
        assert schema["type"] == "array"
        assert schema["items"]["type"] == "integer"

    def test_array_of_objects(self):
        items = [
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"},
        ]
        schema = infer_property_schema(items)
        assert schema["type"] == "array"
        assert schema["items"]["type"] == "object"
        assert "properties" in schema["items"]


class TestObjectInference:
    """Test object schema inference."""

    def test_simple_object(self):
        obj = {"id": 1, "name": "John"}
        schema = infer_object_schema(obj)

        assert schema["type"] == "object"
        assert "properties" in schema
        assert schema["properties"]["id"]["type"] == "integer"
        assert schema["properties"]["name"]["type"] == "string"

    def test_nested_object(self):
        obj = {
            "id": 1,
            "user": {
                "name": "John",
                "email": "john@example.com"
            }
        }
        schema = infer_object_schema(obj)

        assert schema["type"] == "object"
        assert schema["properties"]["user"]["type"] == "object"
        assert "properties" in schema["properties"]["user"]

    def test_object_with_required_fields(self):
        examples = [
            {"id": 1, "name": "Alice"},
            {"id": 2, "name": "Bob"},
        ]
        schema = infer_object_schema(examples[0], examples[1:])

        assert "required" in schema
        assert "id" in schema["required"]
        assert "name" in schema["required"]

    def test_object_with_optional_fields(self):
        examples = [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob"},
        ]
        schema = infer_object_schema(examples[0], examples[1:])

        assert "required" in schema
        assert "id" in schema["required"]
        assert "email" not in schema["required"]


class TestSchemaMerging:
    """Test schema merging."""

    def test_merge_compatible_objects(self):
        schema1 = {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "name": {"type": "string"}
            },
            "required": ["id", "name"]
        }

        schema2 = {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "name": {"type": "string"},
                "email": {"type": "string"}
            },
            "required": ["id"]
        }

        merged = merge_schemas(schema1, schema2)
        assert "email" in merged["properties"]
        assert "id" in merged["required"]
        assert "name" not in merged["required"]


class TestEndpointSchemaInference:
    """Test endpoint schema inference from multiple responses."""

    def test_infer_from_single_response(self):
        responses = [{"id": 1, "name": "Item"}]
        schema = infer_endpoint_schema(responses)

        assert schema["type"] == "object"
        assert schema["properties"]["id"]["type"] == "integer"

    def test_infer_from_multiple_responses(self):
        responses = [
            {"id": 1, "name": "Item 1"},
            {"id": 2, "name": "Item 2"},
        ]
        schema = infer_endpoint_schema(responses)

        assert schema["type"] == "object"
        assert "id" in schema["required"]
        assert "name" in schema["required"]


class TestSchemaInferrer:
    """Test main SchemaInferrer class."""

    def test_add_response_and_infer(self):
        inferrer = SchemaInferrer()
        inferrer.add_response("/users", "GET", {"id": 1, "name": "John"})
        inferrer.add_response("/users", "GET", {"id": 2, "name": "Jane"})

        schema = inferrer.infer_schema()
        assert "/users" in schema
        assert "GET" in schema["/users"]

    def test_export_to_dict(self):
        inferrer = SchemaInferrer(base_url="https://api.example.com")
        inferrer.add_response("/users", "GET", {"id": 1, "name": "John"})

        data = inferrer.to_dict()
        assert "base_url" in data
        assert data["base_url"] == "https://api.example.com"
        assert "endpoints" in data
        assert "version" in data

    def test_export_to_json(self):
        inferrer = SchemaInferrer()
        inferrer.add_response("/users", "GET", {"id": 1, "name": "John"})

        json_str = inferrer.to_json()
        assert "{" in json_str
        assert "endpoints" in json_str


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
