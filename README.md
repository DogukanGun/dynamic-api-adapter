# Dynamic API Adapter

**Problem:** AI agents & integrations break when APIs evolve or lack OpenAPI specs (legacy systems, internal APIs).

**Solution:** Auto-discover API schemas at runtime, adapt to changes, generate type-safe clients.

**Target Market:** SaaS integrators, AI workflows, enterprises calling 100s of legacy APIs (fintech, ERP, HR systems).

## MVP

CLI tool + Python library: given an API base URL, infer the schema (endpoints, parameters, response types) without docs.

```bash
api-adapter infer https://api.internal-erp.com --output schema.json
# Generates: endpoints, parameter types, response schemas
# Auto-generates: Python client, TypeScript types
```

## Technical Approach

- **Schema inference**: Call endpoints → analyze responses → infer JSON schema
- **Smart sampling**: Low API call overhead (10-20 calls to infer full schema)
- **Caching**: Store inferred schemas, detect drift on next run
- **Code gen**: Generate type-safe clients (Python, TypeScript, Go)
- **Real-time adaptation**: Fallback to dynamic typing if schema drifts

## Success Metrics

- **Schema accuracy > 95%** vs. hand-written OpenAPI
- **Overhead < 1 min** to infer 50-endpoint API
- **Adoption**: 3+ SaaS integrations using it

## Folder Structure

```
dynamic-api-adapter/
├── README.md
├── PLAN.md
├── src/
│   ├── inferrer.py          # Schema inference from API responses
│   ├── sampler.py           # Smart endpoint discovery
│   ├── codegen.py           # Generate clients
│   └── cli.py               # Command-line tool
├── generators/
│   ├── python_client.py
│   └── typescript_client.ts
├── tests/
│   ├── test_inferrer.py
│   └── fixtures/            # Mock APIs for testing
└── requirements.txt
```
