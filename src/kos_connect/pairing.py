"""In-memory pairing lifecycle reference for kOS Connect.

This module demonstrates request expiry, explicit decisions, capability
reduction, single-use requests, and revocation. It is NOT a network protocol,
cryptographic identity system, or production trust store. Callers must provide
an independently authenticated transport and verify the peer identity before
using the resulting decision to enroll a device.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import hashlib
import hmac
import re
import secrets
import threading
import time
import uuid
from typing import Callable, Iterable

SUPPORTED_CAPABILITIES = frozenset(
    {
        "file_transfer",
        "appearance_sync",
        "notification_preferences_sync",
        "game_save_sync",
    }
)
DEFAULT_TTL_SECONDS = 180
_FINGERPRINT_RE = re.compile(r"^sha256:[A-Fa-f0-9]{64}$")


class PairingError(ValueError):
    """Raised when a pairing lifecycle transition is invalid."""


@dataclass(frozen=True)
class PairingRequest:
    request_id: str
    device_id: str
    requested_capabilities: frozenset[str]
    nonce_digest: bytes
    expires_monotonic: float
    created_at: str
    expires_at: str
    consumed: bool = False


class PairingCoordinator:
    """Thread-safe, process-local pairing request state machine."""

    def __init__(
        self,
        ttl_seconds: int = DEFAULT_TTL_SECONDS,
        clock: Callable[[], float] = time.monotonic,
        max_pending: int = 256,
    ) -> None:
        if not 1 <= ttl_seconds <= DEFAULT_TTL_SECONDS:
            raise ValueError("ttl_seconds must be between 1 and 180")
        if max_pending < 1:
            raise ValueError("max_pending must be positive")
        self._ttl = ttl_seconds
        self._clock = clock
        self._max_pending = max_pending
        self._requests: dict[str, PairingRequest] = {}
        self._lock = threading.RLock()

    def _prune_expired(self) -> None:
        now = self._clock()
        expired = [
            request_id
            for request_id, request in self._requests.items()
            if not request.consumed and now >= request.expires_monotonic
        ]
        for request_id in expired:
            del self._requests[request_id]

    def create_request(
        self, device_id: str, requested_capabilities: Iterable[str]
    ) -> dict[str, object]:
        if not device_id or len(device_id) > 128:
            raise PairingError("device_id must contain 1 to 128 characters")
        capabilities = frozenset(requested_capabilities)
        unknown = capabilities - SUPPORTED_CAPABILITIES
        if unknown:
            raise PairingError(f"unsupported capabilities: {sorted(unknown)}")

        now = datetime.now(timezone.utc)
        expires = now + timedelta(seconds=self._ttl)
        nonce = secrets.token_urlsafe(32)
        request_id = str(uuid.uuid4())
        record = PairingRequest(
            request_id=request_id,
            device_id=device_id,
            requested_capabilities=capabilities,
            nonce_digest=hashlib.sha256(nonce.encode("ascii")).digest(),
            expires_monotonic=self._clock() + self._ttl,
            created_at=now.isoformat(),
            expires_at=expires.isoformat(),
        )
        with self._lock:
            self._prune_expired()
            pending = sum(not item.consumed for item in self._requests.values())
            if pending >= self._max_pending:
                raise PairingError("too many pending pairing requests")
            self._requests[request_id] = record
        return {
            "schema_version": "0.1.0",
            "request_id": request_id,
            "created_at": record.created_at,
            "expires_at": record.expires_at,
            "requester_device_id": device_id,
            "requested_capabilities": sorted(capabilities),
            "nonce": nonce,
        }

    def decide(
        self,
        request_id: str,
        nonce: str,
        approved: bool,
        granted_capabilities: Iterable[str] = (),
    ) -> dict[str, object]:
        """Record a receiver-side user decision; approval is never implicit."""
        if not isinstance(approved, bool):
            raise PairingError("approved must be an explicit boolean decision")
        if not isinstance(nonce, str):
            raise PairingError("nonce must be a string")
        try:
            supplied_digest = hashlib.sha256(nonce.encode("ascii")).digest()
        except UnicodeEncodeError as exc:
            raise PairingError("nonce must be ASCII") from exc
        grants = frozenset(granted_capabilities)
        with self._lock:
            record = self._requests.get(request_id)
            if record is None:
                raise PairingError("unknown pairing request")
            if record.consumed:
                raise PairingError("pairing request has already been decided")
            if self._clock() >= record.expires_monotonic:
                del self._requests[request_id]
                raise PairingError("pairing request has expired")
            if not hmac.compare_digest(record.nonce_digest, supplied_digest):
                raise PairingError("pairing request nonce does not match")
            if not approved and grants:
                raise PairingError("denied requests cannot grant capabilities")
            if not grants.issubset(record.requested_capabilities):
                raise PairingError("grants must be a subset of requested capabilities")
            if not grants.issubset(SUPPORTED_CAPABILITIES):
                raise PairingError("unsupported capability grant")

            self._requests[request_id] = PairingRequest(
                **{**record.__dict__, "consumed": True}
            )
            return {
                "schema_version": "0.1.0",
                "request_id": request_id,
                "decision": "approve" if approved else "deny",
                "decided_at": datetime.now(timezone.utc).isoformat(),
                **({"granted_capabilities": sorted(grants)} if approved else {}),
            }


class TrustStore:
    """In-memory example of public trust metadata and revocation behavior."""

    def __init__(self) -> None:
        self._devices: dict[str, dict[str, object]] = {}
        self._lock = threading.RLock()

    def enroll(
        self,
        device_id: str,
        display_name: str,
        identity_fingerprint: str,
        granted_capabilities: Iterable[str],
    ) -> dict[str, object]:
        if not device_id or len(device_id) > 128:
            raise PairingError("invalid device_id")
        if not display_name or len(display_name) > 80:
            raise PairingError("invalid display_name")
        if not _FINGERPRINT_RE.fullmatch(identity_fingerprint):
            raise PairingError("identity_fingerprint must be a SHA-256 SPKI fingerprint")
        grants = frozenset(granted_capabilities)
        if not grants.issubset(SUPPORTED_CAPABILITIES):
            raise PairingError("unsupported capability grant")
        record = {
            "schema_version": "0.1.0",
            "device_id": device_id,
            "display_name": display_name,
            "identity_fingerprint": identity_fingerprint,
            "paired_at": datetime.now(timezone.utc).isoformat(),
            "status": "active",
            "granted_capabilities": sorted(grants),
        }
        with self._lock:
            if device_id in self._devices and self._devices[device_id]["status"] == "active":
                raise PairingError("device is already trusted")
            self._devices[device_id] = record
        return dict(record)

    def revoke(self, device_id: str) -> dict[str, object]:
        with self._lock:
            record = self._devices.get(device_id)
            if record is None:
                raise PairingError("unknown device")
            if record["status"] == "revoked":
                return dict(record)
            revoked = dict(record)
            revoked["status"] = "revoked"
            revoked["revoked_at"] = datetime.now(timezone.utc).isoformat()
            self._devices[device_id] = revoked
            return dict(revoked)

    def authorize(self, device_id: str, capability: str) -> bool:
        with self._lock:
            record = self._devices.get(device_id)
            return bool(
                record
                and record["status"] == "active"
                and capability in record["granted_capabilities"]
            )

    def get(self, device_id: str) -> dict[str, object] | None:
        with self._lock:
            record = self._devices.get(device_id)
            return dict(record) if record else None
