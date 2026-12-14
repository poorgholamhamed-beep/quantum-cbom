"""CBOM builder — assembles a CycloneDX document from trust-labeled assets."""

# TODO: Implement CBOM builder
# - Accept a list of CryptoAsset objects
# - Map each to a CycloneDX cryptographic-asset component
# - Attach trust_label, evidence, and coverage as custom properties
# - Serialize to CycloneDX JSON (1.6+)

from pqc_assurance.models.asset import CryptoAsset


class CBOMBuilder:
    """Assembles a CycloneDX CBOM from discovered, trust-labeled cryptographic assets."""

    def build(self, assets: list[CryptoAsset]) -> dict:
        """
        Build a CycloneDX CBOM document.

        Args:
            assets: Trust-labeled cryptographic assets from one or more scanners.

        Returns:
            A CycloneDX-compatible dict ready for JSON serialization.
        """
        raise NotImplementedError("CBOMBuilder.build is not yet implemented")
