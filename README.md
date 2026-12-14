# quantum-cbom

Verifiable cryptographic inventory and migration assurance engine that attaches an explicit `trust_label` to every claim about cryptographic assets and migration readiness. Nothing is trusted by default.

## Problem Statement

Existing post-quantum cryptography (PQC) discovery and migration tools produce incomplete inventories, opaque recommendations, and "false complete" migrations. High-assurance teams and autonomous agents require honest, labeled, and independently re-checkable assurance rather than black-box outputs.

## Key Features (MVP)

- Multi-source cryptographic asset discovery (TLS endpoints, certificates/keys, source code patterns, configuration files)
- Trust-labeled Cryptographic Bill of Materials (CBOM) compatible with CycloneDX
- Risk prioritization focused on Harvest-Now-Decrypt-Later (HNDL) exposure, with separate tracks for key exchange versus signatures
- Hybrid migration guidance with automated property checks (e.g., hybrid key material depends on both classical and PQC components — no silent classical-only fallback)
- Agent-native interface via Model Context Protocol (MCP) that returns verification instructions with every claim
- Explicit coverage reporting so gaps are visible rather than hidden

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3.12+ |
| API | FastAPI |
| CLI | Typer |
| Data Models | Pydantic v2 |
| CBOM | cyclonedx-python-lib |
| Database | PostgreSQL + SQLAlchemy 2.0 + Alembic |
| Agent Interface | MCP Python SDK |
| TLS Scanning | SSLyze |
| Cert/Key Analysis | cryptography |
| Testing | pytest |
| Packaging | uv |
| Infra | Docker Compose |

## Quick Start

### Prerequisites

- Python 3.12+
- Docker and Docker Compose (for PostgreSQL)
- [uv](https://docs.astral.sh/uv/)

### Installation

```bash
git clone https://github.com/poorgholamhamed-beep/quantum-cbom.git
cd quantum-cbom

# Install dependencies
uv sync

# Start PostgreSQL
docker compose up -d db

# Run migrations
uv run alembic upgrade head
```

### Basic Usage

```bash
# Scan a TLS endpoint
uv run pqc-assurance scan-tls example.com:443

# Generate a trust-labeled CBOM
uv run pqc-assurance generate-cbom --output cbom.json

# Start the MCP server for agents
uv run pqc-assurance mcp
```

## Project Structure

```
quantum-cbom/
├── src/pqc_assurance/
│   ├── scanners/        # Pluggable discovery plugins (TLS, certs, source, config)
│   ├── cbom/            # CBOM construction and storage
│   ├── risk/            # Risk prioritization engine
│   ├── properties/      # Hybrid property checkers
│   ├── interfaces/      # MCP server, REST API, CLI
│   └── models/          # Pydantic domain models
├── tests/
├── alembic/
├── docs/
├── docker-compose.yml
└── pyproject.toml
```

## Trust Labels

Every asset, score, recommendation, and property-check result carries exactly one label:

| Label | Meaning |
|-------|---------|
| `cryptographic` | Verified by cryptographic proof or direct inspection |
| `hardware_attested` | Attested by hardware (TPM, HSM) |
| `economic` | Based on economic assumptions |
| `research_only` | From research sources; not production-validated |
| `unverified` | Default; no verification performed |

Rule 0: any claim without a valid label is treated as `unverified`.

## License

Apache License 2.0

See [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) for the full architecture, design decisions, and roadmap.
