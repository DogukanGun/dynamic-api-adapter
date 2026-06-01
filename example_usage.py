"""Example usage of the Dynamic API Adapter."""
import json
from src.inferrer import SchemaInferrer
from src.codegen import ClientGenerator

# Simulate API responses from a simple API
api_responses = {
    "GET /users": [
        {"id": 1, "name": "Alice", "email": "alice@example.com", "active": True},
        {"id": 2, "name": "Bob", "email": "bob@example.com", "active": True},
    ],
    "GET /posts": [
        {"id": 1, "title": "First Post", "author_id": 1, "likes": 42},
        {"id": 2, "title": "Second Post", "author_id": 1, "likes": 28},
    ],
    "POST /comments": [
        {"id": 1, "text": "Great post!", "author_id": 2, "post_id": 1},
    ]
}

# Step 1: Infer schema from responses
print("=" * 60)
print("STEP 1: Schema Inference")
print("=" * 60)

inferrer = SchemaInferrer()
for key, responses in api_responses.items():
    method, endpoint = key.split(" ", 1)
    for response in responses:
        inferrer.add_response(endpoint, method, response)

schema_dict = inferrer.to_dict()
print("\nInferred Schema:")
print(json.dumps(schema_dict, indent=2))

# Step 2: Generate Python client
print("\n" + "=" * 60)
print("STEP 2: Python Client Generation")
print("=" * 60)

base_url = "https://api.example.com"
python_code = ClientGenerator.generate_python(base_url, schema_dict["endpoints"])
print("\nGenerated Python Client:")
print(python_code[:500] + "...\n")

# Step 3: Generate TypeScript client
print("=" * 60)
print("STEP 3: TypeScript Client Generation")
print("=" * 60)

typescript_code = ClientGenerator.generate_typescript(base_url, schema_dict["endpoints"])
print("\nGenerated TypeScript Client:")
print(typescript_code[:500] + "...\n")

# Save outputs
with open("example_schema.json", "w") as f:
    json.dump(schema_dict, f, indent=2)
print("✅ Schema saved to example_schema.json")

with open("example_client.py", "w") as f:
    f.write(python_code)
print("✅ Python client saved to example_client.py")

with open("example_client.ts", "w") as f:
    f.write(typescript_code)
print("✅ TypeScript client saved to example_client.ts")
