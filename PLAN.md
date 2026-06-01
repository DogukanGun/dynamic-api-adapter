# Dynamic API Adapter — Implementation Plan

## Phase 1: Schema Inference Engine (Week 1)
- [x] Implement endpoint discovery (OPTIONS, /health, /docs, /.well-known)
- [x] Build response analyzer: JSON schema extraction from examples
- [x] Parameter inference: test endpoints with varied inputs (types, ranges)
- [ ] Validate on 5 public APIs (GitHub, Stripe, OpenWeather)

## Phase 2: Code Generation (Week 2)
- [x] Generate Python async client (httpx)
- [x] Generate TypeScript client (fetch)
- [x] Type safety: pydantic models (Python), zod (TypeScript)
- [x] Test: generated clients work against inferred schema

## Phase 3: CLI & Caching (Week 3)
- [x] `api-adapter infer <url>` command
- [ ] Schema caching (SQLite/persistent)
- [x] Drift detection: re-infer → compare → warn if schema changed
- [x] Output: schema.json + client code (models + client)

## Phase 4: Error Handling & Robustness (Week 4)
- [ ] Rate limiting awareness (detect 429 responses)
- [ ] Auth support (API keys, OAuth detection)
- [ ] Fallback to dynamic typing if schema too complex
- [ ] Timeouts, retries, partial schema tolerance

## Phase 5: Deployment & Pilots (Week 5+)
- [ ] PyPI package: `pip install api-adapter`
- [ ] Docker: `docker run api-adapter infer`
- [ ] Find 2-3 pilot companies (SaaS integrators, enterprises)
- [ ] Benchmark on legacy systems (SAP, Salesforce, internal APIs)

## Tech Stack

- **Language**: Python 3.10+
- **HTTP**: httpx (async), aiohttp
- **Schema**: JSON Schema validation
- **Code gen**: Jinja2 templates
- **Testing**: pytest + mock APIs
- **CLI**: Click

## Success Criteria

- **MVP in 3 weeks**
- **Schema inference accuracy > 95%**
- **Supports: REST APIs, GraphQL (optional)**
- **1+ paid pilot customer**
