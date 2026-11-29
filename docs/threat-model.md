# Initial Threat Model

**Status:** Initial draft; must evolve with implementation.

## Assets to protect

- Device identity private keys.
- Pairing approval and session-establishment material.
- User-selected files and sync payloads.
- Device trust registry and per-category permissions.
- Cloud authentication tokens, if cloud is enabled.
- Integrity of transferred content and sync state.

## Threat actors and conditions

- An unknown device on the same Wi-Fi or local network.
- A malicious or compromised local network.
- A device impersonating a known display name.
- A malicious peer sending malformed or oversized messages.
- A lost or stolen paired device.
- A compromised client or cloud endpoint.
- Accidental disclosure through logs, diagnostics, or backups.

## Required mitigations

| Threat | Mitigation |
|---|---|
| Spoofed discovery response | Discovery is untrusted; authenticate during pairing/session establishment |
| Unauthorized pairing | Explicit approval on receiving device and short-lived confirmation |
| Network interception | Reviewed authenticated encryption protocol |
| Malformed payload | Strict schema validation, size limits, safe parsing |
| Malicious file path | Path normalization, sandboxed destination, traversal prevention |
| Lost device | Device revocation and reauthentication |
| Excessive sync access | Per-category authorization and least privilege |
| Secret leakage | Secure storage, redacted logs, no secret synchronization |
| Network disruption | Bounded retry, safe checkpoints, integrity verification |

## Assumptions and limitations

A compromised endpoint may expose data available to that endpoint. End-to-end encryption, key recovery, and server-side trust boundaries require a separate detailed design before cloud launch. Local-network presence is not proof of trust.

## Review triggers

Update this threat model before selecting the cryptographic handshake, before implementing persistent device identity, before adding cloud authentication, and before enabling arbitrary file transfer.
