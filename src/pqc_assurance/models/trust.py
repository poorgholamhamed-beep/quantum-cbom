"""Trust label definitions — the normative core of every claim in the system."""

from enum import Enum


class TrustLabel(str, Enum):
    """
    Every asset, score, recommendation, and property-check result carries exactly one label.

    Rule 0: any claim lacking a valid label is treated as UNVERIFIED.
    """

    CRYPTOGRAPHIC = "cryptographic"
    """Verified by cryptographic proof or direct inspection of key/certificate material."""

    HARDWARE_ATTESTED = "hardware_attested"
    """Attested by hardware (TPM, HSM, secure enclave)."""

    ECONOMIC = "economic"
    """Based on economic assumptions (e.g., computational cost estimates)."""

    RESEARCH_ONLY = "research_only"
    """Sourced from research; not production-validated."""

    UNVERIFIED = "unverified"
    """Default. No verification has been performed."""

    @classmethod
    def default(cls) -> "TrustLabel":
        return cls.UNVERIFIED
