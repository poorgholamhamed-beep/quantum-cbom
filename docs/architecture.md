# Architecture Notes

See [PROJECT_OVERVIEW.md](../PROJECT_OVERVIEW.md) for the full architecture diagram and data flow.

## Module Responsibilities

| Module | Responsibility |
|--------|---------------|
| `models/trust.py` | Normative trust label enum — the invariant every other module depends on |
| `models/asset.py` | `CryptoAsset`, `Evidence`, `CoverageNote` domain models |
| `scanners/base.py` | Scanner contract — all scanners must implement this |
| `scanners/tls.py` | TLS endpoint scanning via SSLyze |
| `cbom/builder.py` | Assembles CycloneDX CBOM from trust-labeled assets |
| `risk/engine.py` | Deterministic risk scoring, two-track output |
| `properties/hybrid_kem.py` | Property checks for hybrid KEM constructions |
| `interfaces/cli.py` | Typer CLI |
| `interfaces/api.py` | FastAPI REST API (to be added) |
| `interfaces/mcp_server.py` | MCP server for agent-native access (to be added) |
