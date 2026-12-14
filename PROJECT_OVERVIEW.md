# quantum-cbom — Project Overview

**Audience**: AI agents, new developers, technical leads  
**Status**: MVP specification  
**Last Updated**: 2026-12-14

This document is the single source of truth for understanding, implementing, and extending quantum-cbom. Every claim in the system itself carries a trust label; this document states the design decisions that enforce that rule.

---

## Vision & Goals

quantum-cbom provides a machine-readable, independently checkable view of an organization's cryptographic posture together with a prioritized, property-checked path toward post-quantum readiness.

**Core promise**: Every claim about cryptographic assets or migration readiness carries an explicit `trust_label`. Nothing is trusted by default.

**Primary goals**:

1. Produce honest inventories that surface coverage gaps rather than hide them.
2. Prioritize migration work by real risk, especially Harvest-Now-Decrypt-Later (HNDL) exposure for key-exchange material.
3. Generate concrete hybrid migration guidance and verify critical security properties of those constructions.
4. Expose all results through an agent-native interface that includes verification instructions so an independent agent or human can re-check claims.

The system is deliberately designed so that an autonomous agent can both consume its outputs and re-verify them without trusting the original tool.

---

## Target Users & Use Cases

**Primary users**:

- High-assurance security teams responsible for PQC migration programs
- Autonomous agents (and the humans who supervise them) performing cryptographic inventory, risk assessment, or migration tasks
- Auditors and compliance reviewers who require evidence rather than assertions

**Key use cases**:

- Generate a trust-labeled CBOM for a service or repository and export it in CycloneDX format.
- Prioritize which TLS endpoints or key-exchange usages must be migrated first because of long-lived data.
- Obtain hybrid KEM recommendations (e.g., X25519MLKEM768) with automated checks that the hybrid construction actually depends on both components.
- Allow a second agent to re-execute a subset of scanners or property checks using the supplied evidence and verification recipe.

---

## Core Value Proposition

Radical honesty and machine-checkable claims. Most existing PQC discovery tools optimize for coverage claims; this system optimizes for labeled, re-verifiable claims and explicit statements of what was not examined. This foundation is required before later layers (agent coordination or verifiable compute) can be trusted.

---

## Scope

### In Scope (MVP)

- Discovery of cryptographic assets from:
  - TLS endpoints (via SSLyze)
  - Certificates and key files (PEM and common formats via the cryptography library)
  - Source-code patterns and dependency manifests (Python, Go, Java — initial targets)
  - Selected configuration files (OpenSSL, nginx, common TLS configs)
- Construction of an extended CycloneDX CBOM where every asset and derived claim carries a `trust_label`, evidence, and coverage notes
- Deterministic risk scoring with separate tracks for key-exchange (higher urgency) and signatures/certificates
- Concrete hybrid migration guidance plus automated property checks for the highest-value hybrid constructions (starting with hybrid KEMs)
- Agent-native interface via the official MCP Python SDK
- Minimal human interface via CLI and REST API

### Explicitly Out of Scope (MVP)

- Full formal verification of complete PQC implementations
- Binary reverse engineering at scale or firmware analysis
- Full network packet capture or continuous traffic monitoring
- Production-grade FIPS 140 validation support
- Agent policy engine, capability-scoped keys, or verifiable compute marketplace

---

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   MCP Server    │     │   REST API       │     │      CLI        │
│  (primary)      │     │  (secondary)     │     │   (secondary)   │
└────────┬────────┘     └────────┬─────────┘     └────────┬────────┘
         │                       │                        │
         └───────────────────────┼────────────────────────┘
                                 │
                    ┌────────────▼────────────┐
                    │     Core Orchestrator   │
                    │  (scan, prioritize,     │
                    │   check, label)         │
                    └────────────┬────────────┘
                                 │
         ┌───────────────┬───────┴────────┬──────────────┐
         │               │                │              │
┌────────▼──────┐ ┌──────▼──────┐ ┌───────▼──────┐ ┌─────▼──────┐
│  Scanners     │ │ CBOM Store  │ │ Risk Engine  │ │ Property   │
│  (plugins)    │ │ (Postgres)  │ │              │ │ Checkers   │
└───────────────┘ └─────────────┘ └──────────────┘ └────────────┘
```

**Data flow**:

1. A request arrives via MCP, REST, or CLI.
2. The orchestrator selects and runs the appropriate scanners against the supplied targets.
3. Raw findings are normalized into domain models, assigned trust labels, and stored with evidence.
4. The CBOM builder assembles a CycloneDX document with custom properties for trust labels and evidence.
5. The risk engine scores assets and produces prioritized tracks.
6. Property checkers (when requested) evaluate hybrid constructions against the evidence.
7. The response always includes the trust label, evidence references, coverage notes, and a verification recipe.

All scanners are versioned. Evidence includes the exact scanner version, input identifier, and output hash so re-verification is deterministic.

---

## Key Design Decisions

**Trust labels are mandatory and normative**  
Every asset, score, recommendation, and property-check result must carry exactly one label from: `cryptographic`, `hardware_attested`, `economic`, `research_only`, `unverified`. Rule 0: any claim lacking a valid label is treated as `unverified`.

**Explicit coverage is first-class**  
Scanners must report what they examined and what they did not. "Complete" is never claimed without a coverage statement.

**MCP is the primary interface**  
REST and CLI exist for humans and integration, but the system is designed first for autonomous agents that can re-verify.

**Deterministic, versioned scanners**  
Scanner versions are recorded with evidence. Re-running the same scanner version on the same input must produce the same result.

**Hybrid property checks start narrow**  
Only the highest-value, statically checkable properties of concrete hybrid constructions (starting with X25519MLKEM768-style KEMs) are implemented first.

---

## Glossary

| Term | Definition |
|------|-----------|
| **CBOM** | Cryptography Bill of Materials (CycloneDX cryptographic-asset components) |
| **Trust label** | One of `cryptographic` / `hardware_attested` / `economic` / `research_only` / `unverified` |
| **HNDL** | Harvest-Now-Decrypt-Later — risk that data captured today can be decrypted by a future quantum computer |
| **Hybrid KEM** | A key-encapsulation construction combining classical (e.g., X25519) and post-quantum (e.g., ML-KEM-768) algorithms |
| **Verification recipe** | Exact instructions (tool version, command, input hash, expected evidence format) to independently re-check a claim |
| **Coverage note** | Explicit statement of what a scanner examined and what it did not |

---

## Roadmap

**Phase 1 — MVP**  
Trust-labeled discovery for TLS, certificates, and selected source/config sources; CBOM export; risk prioritization; initial hybrid property checks; MCP interface with verification recipes.

**Phase 2 — Depth**  
Additional scanners (more languages, cloud KMS APIs, limited binary signatures); stronger property checks; continuous re-scan and drift detection.

**Phase 3 — Coordination**  
Agent coordination primitives, capability-scoped access to findings, policy-aware recommendations.

**Phase 4 — Marketplace foundations**  
Verifiable compute primitives that build on the same trust-label and evidence model.

---

## Contributing

1. Preserve the trust-label invariant: no claim may be emitted without a valid label.
2. New scanners must emit coverage notes and versioned evidence.
3. Property checkers must be pure with respect to their inputs and must label their own results.
4. Add golden-file tests for any new scanner or checker.
5. Update this document when a design decision changes.
