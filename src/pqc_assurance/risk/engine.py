"""Risk prioritization engine with separate tracks for key-exchange and signatures."""

# TODO: Implement risk engine
# Scoring factors:
#   - HNDL exposure (key exchange prioritized over signatures)
#   - Data lifetime / sensitivity
#   - System criticality
#   - Migration difficulty
# Output: two ordered tracks — key_exchange and signatures — each asset with a score and label.

from pqc_assurance.models.asset import CryptoAsset
from pqc_assurance.models.trust import TrustLabel


class RiskScore:
    asset: CryptoAsset
    score: float          # 0.0 (low) – 1.0 (critical)
    track: str            # "key_exchange" | "signature"
    hndl_exposed: bool
    trust_label: TrustLabel
    rationale: str


class RiskEngine:
    """Deterministic scoring engine. Same inputs always produce the same scores."""

    def prioritize(self, assets: list[CryptoAsset]) -> dict[str, list[RiskScore]]:
        """
        Score and sort assets into prioritized tracks.

        Returns:
            {"key_exchange": [...], "signature": [...]} — each list ordered by descending score.
        """
        raise NotImplementedError("RiskEngine.prioritize is not yet implemented")
