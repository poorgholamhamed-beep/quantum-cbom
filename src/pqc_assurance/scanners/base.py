"""Base scanner interface. All scanners must implement this contract."""

from abc import ABC, abstractmethod

from pqc_assurance.models.asset import CoverageNote, CryptoAsset


class BaseScanner(ABC):
    """
    Every scanner must:
    - Declare a stable id and version.
    - Emit coverage notes alongside assets.
    - Assign a trust_label to every asset it produces.
    - Be deterministic: same version + same input → same output.
    """

    @property
    @abstractmethod
    def scanner_id(self) -> str:
        """Stable, unique identifier for this scanner (e.g. 'tls_sslyze')."""

    @property
    @abstractmethod
    def scanner_version(self) -> str:
        """Semantic version of this scanner implementation."""

    @abstractmethod
    async def scan(self, target: str) -> tuple[list[CryptoAsset], CoverageNote]:
        """
        Scan the given target and return discovered assets alongside a coverage note.

        Args:
            target: Scanner-specific target string (e.g. 'example.com:443', '/path/to/file').

        Returns:
            A tuple of (assets, coverage_note). assets may be empty; coverage_note is mandatory.
        """
