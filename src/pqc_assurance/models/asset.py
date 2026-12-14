"""Cryptographic asset domain model."""

from datetime import datetime
from typing import Any
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from .trust import TrustLabel


class Evidence(BaseModel):
    """Verifiable evidence backing a cryptographic asset claim."""

    scanner_id: str
    scanner_version: str
    input_identifier: str
    output_hash: str
    raw: dict[str, Any] = Field(default_factory=dict)
    collected_at: datetime = Field(default_factory=datetime.utcnow)


class CoverageNote(BaseModel):
    """Explicit statement of what a scanner examined and what it did not."""

    examined: list[str]
    not_examined: list[str]
    reason: str = ""


class CryptoAsset(BaseModel):
    """
    A single cryptographic asset with a mandatory trust label.

    Rule 0: trust_label defaults to UNVERIFIED — it must be explicitly
    upgraded by a scanner that has verified the claim.
    """

    id: UUID = Field(default_factory=uuid4)
    asset_type: str  # e.g. "tls_cipher_suite", "certificate", "key", "source_usage"
    algorithm: str  # e.g. "RSA-2048", "X25519", "ML-KEM-768", "X25519MLKEM768"
    location: str  # e.g. "example.com:443", "path/to/cert.pem", "src/crypto.py:42"
    trust_label: TrustLabel = TrustLabel.UNVERIFIED
    evidence: Evidence
    coverage: CoverageNote
    is_quantum_vulnerable: bool | None = None
    notes: str = ""
    discovered_at: datetime = Field(default_factory=datetime.utcnow)
