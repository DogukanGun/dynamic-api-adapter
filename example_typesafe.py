"""Example demonstrating type-safe client usage with Pydantic validation."""
from pydantic import BaseModel, ValidationError
from typing import List

# Simulate generated Pydantic models
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    active: bool

    class Config:
        from_attributes = True


class ProductResponse(BaseModel):
    id: int
    title: str
    price: float
    stock: int

    class Config:
        from_attributes = True


def simulate_api_client(endpoint: str, response_model=None):
    """Simulate API client that validates responses."""
    # Mock API responses
    responses = {
        "/users": {"id": 1, "name": "Alice", "email": "alice@example.com", "active": True},
        "/products": {"id": 101, "title": "Laptop", "price": 999.99, "stock": 5},
    }

    data = responses.get(endpoint)

    if response_model:
        try:
            return response_model(**data)
        except ValidationError as e:
            raise ValueError(f"Validation failed: {e}")

    return data


print("=" * 70)
print("TYPE-SAFE API CLIENT EXAMPLE")
print("=" * 70)

# Example 1: Valid response
print("\n1. VALID RESPONSE - Type-safe validation")
print("-" * 70)

user = simulate_api_client("/users", UserResponse)
print(f"✅ User retrieved: {user}")
print(f"   ID: {user.id} (type: {type(user.id).__name__})")
print(f"   Name: {user.name} (type: {type(user.name).__name__})")
print(f"   Active: {user.active} (type: {type(user.active).__name__})")

# Example 2: Invalid response detection
print("\n2. INVALID RESPONSE - Type validation prevents bugs")
print("-" * 70)

# Simulate invalid response (missing required field)
invalid_data = {"id": "invalid", "name": "Bob"}
print(f"Invalid data: {invalid_data}")

try:
    invalid_user = UserResponse(**invalid_data)
except ValidationError as e:
    print(f"❌ Validation caught the error:")
    for error in e.errors():
        print(f"   - {error['loc'][0]}: {error['msg']}")

# Example 3: Type coercion
print("\n3. TYPE COERCION - Automatic conversion")
print("-" * 70)

# Numeric string is coerced to int
coerced_data = {"id": "42", "name": "Charlie", "email": "charlie@example.com", "active": 1}
print(f"Input: {coerced_data}")

coerced_user = UserResponse(**coerced_data)
print(f"✅ Automatically coerced types:")
print(f"   id: '42' → {coerced_user.id} (type: {type(coerced_user.id).__name__})")
print(f"   active: 1 → {coerced_user.active} (type: {type(coerced_user.active).__name__})")

# Example 4: Serialization
print("\n4. SERIALIZATION - Export to JSON")
print("-" * 70)

print(f"Original object: {user}")
json_data = user.model_dump_json()
print(f"Serialized: {json_data}")

# Example 5: Product response
print("\n5. DIFFERENT MODEL - Product response")
print("-" * 70)

product = simulate_api_client("/products", ProductResponse)
print(f"✅ Product retrieved: {product}")
print(f"   Title: {product.title}")
print(f"   Price: ${product.price:.2f}")
print(f"   Stock: {product.stock} units")

print("\n" + "=" * 70)
print("KEY BENEFITS OF TYPE-SAFE CLIENTS")
print("=" * 70)
print("1. ✅ Runtime validation - catch errors early")
print("2. ✅ Type safety - full IDE autocomplete")
print("3. ✅ Automatic coercion - flexible input handling")
print("4. ✅ Clear errors - easy to debug issues")
print("5. ✅ Serialization - automatic JSON handling")
print("=" * 70 + "\n")
