"""Phase 2 Example: Code Generation with Type Safety (Pydantic & Zod)."""
import json
from src.inferrer import SchemaInferrer
from src.codegen import ClientGenerator

# Simulate API responses
api_responses = {
    "GET /users": [
        {"id": 1, "name": "Alice", "email": "alice@example.com", "active": True},
        {"id": 2, "name": "Bob", "email": "bob@example.com", "active": False},
    ],
    "GET /products": [
        {"id": 101, "title": "Laptop", "price": 999.99, "stock": 5},
        {"id": 102, "title": "Mouse", "price": 29.99, "stock": 150},
    ],
}

print("=" * 70)
print("PHASE 2: Code Generation with Type Safety")
print("=" * 70)

# Step 1: Infer schema
print("\n1. SCHEMA INFERENCE")
print("-" * 70)

inferrer = SchemaInferrer()
for key, responses in api_responses.items():
    method, endpoint = key.split(" ", 1)
    for response in responses:
        inferrer.add_response(endpoint, method, response)

schema = inferrer.to_dict()
print(f"✅ Inferred schema for {len(schema['endpoints'])} endpoints")

base_url = "https://api.example.com"

# Step 2: Generate Python with Pydantic
print("\n2. PYTHON CODE GENERATION (with Pydantic)")
print("-" * 70)

models_py = ClientGenerator.generate_python_models(base_url, schema["endpoints"])
client_py = ClientGenerator.generate_python(base_url, schema["endpoints"])

print("\nGenerated Pydantic Models:")
print(models_py[:400])
print("...")

print("\nGenerated Python Client:")
print(client_py[:400])
print("...")

# Step 3: Generate TypeScript with Zod
print("\n3. TYPESCRIPT CODE GENERATION (with Zod)")
print("-" * 70)

schemas_ts = ClientGenerator.generate_typescript_schemas(base_url, schema["endpoints"])
client_ts = ClientGenerator.generate_typescript(base_url, schema["endpoints"])

print("\nGenerated Zod Schemas:")
print(schemas_ts[:400])
print("...")

print("\nGenerated TypeScript Client:")
print(client_ts[:400])
print("...")

# Step 4: Validation Examples
print("\n4. TYPE SAFETY FEATURES")
print("-" * 70)

from src.codegen import type_annotation, zod_type

print("\nPython Type Annotations:")
print(f"  string   → {type_annotation({'type': 'string'})}")
print(f"  integer  → {type_annotation({'type': 'integer'})}")
print(f"  array    → {type_annotation({'type': 'array', 'items': {'type': 'string'}})}")
print(f"  object   → {type_annotation({'type': 'object'})}")

print("\nTypeScript Zod Types:")
print(f"  string   → {zod_type({'type': 'string'})}")
print(f"  integer  → {zod_type({'type': 'integer'})}")
print(f"  array    → {zod_type({'type': 'array', 'items': {'type': 'string'}})}")
print(f"  object   → {zod_type({'type': 'object'})}")

# Save outputs
with open("phase2_schema.json", "w") as f:
    json.dump(schema, f, indent=2)
print(f"\n✅ Schema saved to phase2_schema.json")

with open("phase2_models.py", "w") as f:
    f.write(models_py)
print(f"✅ Pydantic models saved to phase2_models.py")

with open("phase2_client.py", "w") as f:
    f.write(client_py)
print(f"✅ Python client saved to phase2_client.py")

with open("phase2_schemas.ts", "w") as f:
    f.write(schemas_ts)
print(f"✅ TypeScript schemas saved to phase2_schemas.ts")

with open("phase2_client.ts", "w") as f:
    f.write(client_ts)
print(f"✅ TypeScript client saved to phase2_client.ts")

print("\n" + "=" * 70)
print("✨ Phase 2 Complete - Type-Safe Clients Generated!")
print("=" * 70 + "\n")
