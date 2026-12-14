"""Property checker for hybrid KEM constructions (e.g., X25519MLKEM768)."""

# Checked properties:
#   1. Hybrid key material depends on BOTH classical and PQC components.
#   2. No silent classical-only fallback — if PQC component is absent, construction fails.
#   3. Basic size / fragmentation feasibility.
#
# All check results are themselves trust-labeled.
# Checkers are pure: same inputs → same result, no side effects.

from dataclasses import dataclass

from pqc_assurance.models.trust import TrustLabel


@dataclass
class PropertyCheckResult:
    property_name: str
    passed: bool
    trust_label: TrustLabel
    evidence_summary: str
    verification_recipe: str  # exact command/steps an independent party can run to re-check


class HybridKEMChecker:
    """
    Checks security-critical properties of hybrid KEM constructions.

    Start narrow: X25519MLKEM768 is the primary target for MVP.
    """

    def check(self, construction: str, evidence: dict) -> list[PropertyCheckResult]:
        """
        Run all property checks for the given hybrid KEM construction.

        Args:
            construction: Name of the hybrid (e.g. 'X25519MLKEM768').
            evidence: Raw evidence dict from the scanner that discovered this construction.

        Returns:
            List of PropertyCheckResult — one per checked property.
        """
        raise NotImplementedError("HybridKEMChecker.check is not yet implemented")
