"""Schema inference from API responses."""
import json
from typing import Any, Dict, List, Optional, Union
from enum import Enum


class JSONSchemaType(str, Enum):
    """JSON Schema type definitions."""
    STRING = "string"
    NUMBER = "number"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    ARRAY = "array"
    OBJECT = "object"
    NULL = "null"


def infer_type(value: Any) -> JSONSchemaType:
    """Infer JSON Schema type from a Python value."""
    if value is None:
        return JSONSchemaType.NULL
    elif isinstance(value, bool):
        return JSONSchemaType.BOOLEAN
    elif isinstance(value, int):
        return JSONSchemaType.INTEGER
    elif isinstance(value, float):
        return JSONSchemaType.NUMBER
    elif isinstance(value, str):
        return JSONSchemaType.STRING
    elif isinstance(value, list):
        return JSONSchemaType.ARRAY
    elif isinstance(value, dict):
        return JSONSchemaType.OBJECT
    else:
        return JSONSchemaType.STRING


def infer_object_schema(obj: Dict[str, Any], examples: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
    """Infer JSON schema for an object from examples."""
    properties = {}
    required = set(obj.keys())

    all_objects = [obj]
    if examples:
        all_objects.extend(examples)

    for key, value in obj.items():
        prop_schema = infer_property_schema(value, key, all_objects)
        properties[key] = prop_schema

    # Check which properties appear in all examples
    if len(all_objects) > 1:
        for key in list(required):
            for example in all_objects[1:]:
                if key not in example:
                    required.discard(key)

    schema = {
        "type": "object",
        "properties": properties,
    }

    if required:
        schema["required"] = sorted(list(required))

    return schema


def infer_property_schema(value: Any, key: str = "", examples: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
    """Infer schema for a single property."""
    value_type = infer_type(value)

    schema = {"type": value_type.value}

    if value_type == JSONSchemaType.OBJECT:
        nested = infer_object_schema(value)
        schema.update(nested)

    elif value_type == JSONSchemaType.ARRAY and isinstance(value, list) and len(value) > 0:
        # Infer array item type from examples
        item_schemas = []
        for item in value:
            item_schemas.append(infer_type(item))

        # Take the most common type
        if item_schemas:
            item_type = max(set(item_schemas), key=item_schemas.count)
            schema["items"] = {"type": item_type.value}

            # If items are objects, infer their schema
            if item_type == JSONSchemaType.OBJECT:
                objects = [item for item in value if isinstance(item, dict)]
                if objects:
                    schema["items"] = infer_object_schema(objects[0], objects[1:])

    return schema


def merge_schemas(schema1: Dict[str, Any], schema2: Dict[str, Any]) -> Dict[str, Any]:
    """Merge two JSON schemas (take union of properties)."""
    if schema1.get("type") != schema2.get("type"):
        # Incompatible types, return first schema
        return schema1

    if schema1.get("type") == "object":
        merged = schema1.copy()
        merged["properties"] = {**schema1.get("properties", {}), **schema2.get("properties", {})}

        # Union of required fields from both schemas
        required1 = set(schema1.get("required", []))
        required2 = set(schema2.get("required", []))
        required = required1 & required2  # Intersection: only required if in both

        if required:
            merged["required"] = sorted(list(required))
        elif "required" in merged:
            del merged["required"]

        return merged

    return schema1


def infer_endpoint_schema(responses: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Infer endpoint schema from multiple response examples."""
    if not responses:
        return {"type": "object"}

    # Use first response as base
    schema = infer_property_schema(responses[0])

    # Merge with other responses
    for response in responses[1:]:
        other_schema = infer_property_schema(response)
        schema = merge_schemas(schema, other_schema)

    return schema


class SchemaInferrer:
    """Main schema inference engine."""

    def __init__(self, base_url: str = ""):
        self.base_url = base_url
        self.endpoints: Dict[str, Dict[str, Any]] = {}
        self.response_cache: Dict[str, List[Dict[str, Any]]] = {}

    def add_response(self, endpoint: str, method: str, response: Dict[str, Any], status_code: int = 200) -> None:
        """Add a response example for an endpoint."""
        key = f"{method.upper()} {endpoint}"

        if key not in self.response_cache:
            self.response_cache[key] = []

        self.response_cache[key].append(response)

    def infer_schema(self) -> Dict[str, Dict[str, Any]]:
        """Infer complete schema from collected responses."""
        for key, responses in self.response_cache.items():
            method, endpoint = key.split(" ", 1)
            schema = infer_endpoint_schema(responses)

            if endpoint not in self.endpoints:
                self.endpoints[endpoint] = {}

            self.endpoints[endpoint][method] = {
                "responses": {
                    "200": {
                        "schema": schema
                    }
                }
            }

        return self.endpoints

    def to_dict(self) -> Dict[str, Any]:
        """Export inferred schema as dictionary."""
        return {
            "base_url": self.base_url,
            "endpoints": self.infer_schema(),
            "version": "1.0"
        }

    def to_json(self) -> str:
        """Export inferred schema as JSON string."""
        return json.dumps(self.to_dict(), indent=2, default=str)


def extract_field_signatures(schema: Dict[str, Any], max_depth: int = 3, _depth: int = 0) -> set[tuple[str, str, str, str]]:
    """Flatten all endpoints into (endpoint, method, field_path, type) 4-tuples.
    Recurses into nested objects up to max_depth. Arrays contribute their item schema fields."""
    signatures = set()

    if _depth >= max_depth:
        return signatures

    endpoints = schema.get("endpoints", {})

    for endpoint, methods in endpoints.items():
        for method, details in methods.items():
            responses = details.get("responses", {})
            response_200 = responses.get("200", {})
            resp_schema = response_200.get("schema", {})

            def extract_from_schema(s: Dict[str, Any], prefix: str = "") -> None:
                s_type = s.get("type")

                if s_type == "object":
                    props = s.get("properties", {})
                    for prop_name, prop_schema in props.items():
                        field_path = f"{prefix}.{prop_name}" if prefix else prop_name
                        prop_type = prop_schema.get("type", "unknown")
                        signatures.add((endpoint, method, field_path, prop_type))

                        if _depth + 1 < max_depth:
                            extract_from_schema(prop_schema, field_path)

                elif s_type == "array":
                    items = s.get("items", {})
                    if items:
                        item_type = items.get("type", "unknown")
                        field_path = f"{prefix}.items" if prefix else "items"
                        signatures.add((endpoint, method, field_path, item_type))
                        if _depth + 1 < max_depth:
                            extract_from_schema(items, field_path)

            extract_from_schema(resp_schema)

    return signatures


def compute_similarity(old_schema: Dict[str, Any], new_schema: Dict[str, Any]) -> float:
    """Jaccard similarity of field signatures. Returns 0.0–1.0."""
    old_sigs = extract_field_signatures(old_schema)
    new_sigs = extract_field_signatures(new_schema)

    if not old_sigs and not new_sigs:
        return 1.0

    if not old_sigs or not new_sigs:
        return 0.0

    intersection = old_sigs & new_sigs
    union = old_sigs | new_sigs

    return len(intersection) / len(union) if union else 1.0


def compute_drift_diff(old_schema: Dict[str, Any], new_schema: Dict[str, Any]) -> Dict[str, Any]:
    """Compute structured diff between two schemas.
    Returns dict with added_endpoints, removed_endpoints, added_fields, removed_fields, changed_types, similarity."""
    old_eps = set(old_schema.get("endpoints", {}).keys())
    new_eps = set(new_schema.get("endpoints", {}).keys())

    added_endpoints = sorted(list(new_eps - old_eps))
    removed_endpoints = sorted(list(old_eps - new_eps))

    old_sigs = extract_field_signatures(old_schema)
    new_sigs = extract_field_signatures(new_schema)

    added_fields = []
    removed_fields = []
    changed_types = []

    for endpoint, method, field_path, field_type in new_sigs - old_sigs:
        added_fields.append({
            "endpoint": endpoint,
            "method": method,
            "field": field_path,
            "type": field_type
        })

    for endpoint, method, field_path, field_type in old_sigs - new_sigs:
        removed_fields.append({
            "endpoint": endpoint,
            "method": method,
            "field": field_path,
            "type": field_type
        })

    for endpoint, method, field_path in [(e, m, f) for e, m, f, _ in old_sigs]:
        old_type = next((t for e, m, f, t in old_sigs if e == endpoint and m == method and f == field_path), None)
        new_type = next((t for e, m, f, t in new_sigs if e == endpoint and m == method and f == field_path), None)
        if old_type and new_type and old_type != new_type:
            changed_types.append({
                "endpoint": endpoint,
                "method": method,
                "field": field_path,
                "old_type": old_type,
                "new_type": new_type
            })

    similarity = compute_similarity(old_schema, new_schema)

    return {
        "added_endpoints": added_endpoints,
        "removed_endpoints": removed_endpoints,
        "added_fields": added_fields,
        "removed_fields": removed_fields,
        "changed_types": changed_types,
        "similarity": similarity
    }
