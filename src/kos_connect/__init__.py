"""kOS Connect pre-alpha reference components.

Network transport, cryptographic enrollment, and platform key storage are not
implemented by this package.
"""

from .pairing import PairingCoordinator, TrustStore

__all__ = ["PairingCoordinator", "TrustStore"]
