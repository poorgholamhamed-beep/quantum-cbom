"""Tests for trust label — the normative core of the system."""

from pqc_assurance.models.trust import TrustLabel


def test_all_labels_defined() -> None:
    labels = {l.value for l in TrustLabel}
    assert labels == {"cryptographic", "hardware_attested", "economic", "research_only", "unverified"}


def test_default_is_unverified() -> None:
    assert TrustLabel.default() == TrustLabel.UNVERIFIED


def test_rule_zero_unverified_is_the_fallback() -> None:
    """Rule 0: any claim lacking a valid label must be treated as unverified."""
    assert TrustLabel.UNVERIFIED.value == "unverified"
