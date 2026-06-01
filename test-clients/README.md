# 6-Language API Client Test Project

Auto-generated API clients for **Vyonica API** (https://be.vyonica.com) in all 6 supported languages:

| Language | File | Size | Features |
|---|---|---|---|
| 🐍 Python | `client.py` + `models.py` | 64 KB | `httpx`, Pydantic models |
| 📘 TypeScript | `client.ts` + `schemas.ts` | 53 KB | Native `fetch`, Zod validation |
| 🐹 Go | `client.go` | 97 KB | `net/http`, JSON unmarshaling |
| 🦀 Rust | `client.rs` | 73 KB | `reqwest`, serde derives |
| ☕ Java | `Client.java` | 81 KB | `HttpClient`, Jackson |
| 💎 Ruby | `client.rb` | 34 KB | Faraday, Hash responses |

**Schema**: 153 endpoints discovered from OpenAPI 3.1.0 spec
**Total Generated Code**: 412 KB across 9 files

---

## Quick Start

### Python
```bash
pip install httpx pydantic
python3 << 'PYTHON'
import asyncio
from test_clients.client import ApiBeVyonicaComClient

async def main():
    async with ApiBeVyonicaComClient("https://be.vyonica.com") as client:
        result = await client.health()
        print(f"✅ Health: {result}")

asyncio.run(main())
PYTHON
```

### TypeScript/Node.js
```bash
npm install zod
node << 'JS'
const {ApiBeVyonicaComClient} = require('./test-clients/client');
const client = new ApiBeVyonicaComClient('https://be.vyonica.com');
client.health().then(r => console.log('✅ Health:', r));
JS
```

### Go
```bash
cat > example.go << 'GOEND'
package main
import (
    "context"
    "fmt"
    "client" // your generated client
)
func main() {
    c := client.NewClient("https://be.vyonica.com")
    result, _ := c.HealthGet(context.Background())
    fmt.Printf("✅ Health: %+v\n", result)
}
GOEND
go run example.go
```

### Rust
```toml
[dependencies]
reqwest = { version = "0.11", features = ["json"] }
serde = { version = "1.0", features = ["derive"] }
tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
```

```rust
#[tokio::main]
async fn main() {
    let client = client::Client::new("https://be.vyonica.com");
    let result = client.health_get().await;
    println!("✅ Health: {:?}", result);
}
```

### Java
```bash
javac Client.java
cat > Example.java << 'JAVAEND'
public class Example {
    public static void main(String[] args) throws Exception {
        ApiBeVyonicaComClient client = new ApiBeVyonicaComClient("https://be.vyonica.com");
        Object result = client.health_get();
        System.out.println("✅ Health: " + result);
    }
}
JAVAEND
javac Example.java && java Example
```

### Ruby
```bash
gem install faraday
ruby << 'RUBYEND'
require_relative 'test-clients/client'
client = ApiClient::Client.new(base_url: 'https://be.vyonica.com')
result = client.health_get
puts "✅ Health: #{result.inspect}"
RUBYEND
```

---

## What This Demonstrates

✨ **The Dynamic API Adapter** can:

1. **Discover** 153 real endpoints from a live OpenAPI API in seconds
2. **Infer** complete endpoint schema (request/response types, parameters) without manual configuration
3. **Generate** fully typed, idiomatic client libraries in **6 languages** automatically
4. **Handle** complex schemas: nested objects, arrays, enums, required vs optional fields
5. **Support** all HTTP methods: GET, POST, PUT, DELETE, PATCH with proper request body handling

All from a **single line**:
```bash
python -m src.cli infer https://be.vyonica.com --gen-python --gen-typescript --gen-go --gen-rust --gen-java --gen-ruby
```

---

## File Structure

```
test-clients/
├── schema.json          # Complete extracted OpenAPI schema (153 endpoints)
├── client.py            # Python async client (httpx)
├── models.py            # Pydantic models for all response types
├── client.ts            # TypeScript client (Zod validation)
├── schemas.ts           # Zod schemas for all types
├── client.go            # Go client (net/http)
├── client.rs            # Rust async client (reqwest + serde)
├── Client.java          # Java client (HttpClient)
├── client.rb            # Ruby client (Faraday)
└── README.md            # This file
```

---

## Regenerate from Schema

If you modify the OpenAPI spec or want to regenerate clients with different options:

```bash
python -m src.cli codegen test-clients/schema.json \
  --python test-clients/client_v2.py \
  --typescript test-clients/client_v2.ts \
  --go test-clients/client_v2.go \
  --rust test-clients/client_v2.rs \
  --java test-clients/ClientV2.java \
  --ruby test-clients/client_v2.rb
```

Or infer from a **different API**:

```bash
# Try with any OpenAPI-compatible API
python -m src.cli infer https://api.example.com/openapi.json \
  --gen-python --gen-typescript --gen-go --gen-rust --gen-java --gen-ruby
```

---

## Language-Specific Notes

### Python
- Uses `httpx` async client for modern Python 3.8+
- Pydantic models provide runtime validation
- All response types inferred from OpenAPI `responses` schema

### TypeScript
- Native Fetch API, no axios/superagent dependency
- Zod validates responses at runtime
- Fully typed async methods

### Go
- Idiomatic `net/http` client with context support
- No external HTTP library dependency (stdlib only)
- Structs with JSON tags for automatic unmarshaling

### Rust
- Async/await with tokio runtime
- Serde for serialization, derives for struct definitions
- Result<T> error handling

### Java
- HttpClient (Java 11+) for modern, non-blocking HTTP
- Jackson ObjectMapper for JSON parsing
- Static methods on response classes

### Ruby
- Faraday HTTP client for simplicity
- Duck-typed responses as Hashes
- Block-based request configuration

All clients follow the **same call pattern**: `client.method_name(params) -> response`

✨ **That's it!** Paste any OpenAPI URL, generate clients for all 6 languages instantly.
