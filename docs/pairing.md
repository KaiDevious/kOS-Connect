# Pairing and Trusted Device Requirements

**Status:** Draft, pre-alpha. Payload contracts are maintained in kOS-Core.

## User-visible lifecycle

1. The initiator discovers a peer or uses a manual fallback.
2. The initiator submits a versioned pairing request with a short expiry.
3. The receiving device displays the requester and requested capabilities.
4. The receiving user explicitly approves or denies the request.
5. The user grants only the capabilities they want; approval does not imply every requested capability is granted.
6. Both devices complete authenticated transport bootstrap and verify peer identity.
7. Public identity and trust metadata are stored using platform facilities.
8. The user can inspect grants, pause sync, or revoke trust.

## Contract

Use the kOS-Core 0.1.0 schemas:

- `pairing-request.schema.json`
- `pairing-decision.schema.json`
- `trusted-device.schema.json`
- `device-info.schema.json`

Requests expire within 180 seconds in the initial profile, are single-use, and use a cryptographically random nonce for request correlation/replay defense. The nonce is not peer authentication and MUST NOT be treated as a password or a substitute for an authenticated transport.

## Security requirements

- Discovery MUST NOT imply trust.
- Approval MUST occur on the receiving device.
- A request MUST be rejected if expired, already decided, malformed, or over capability limits.
- The granted capability set MUST be a subset of the requested set.
- Pairing secrets and private keys MUST NOT be written to logs or analytics.
- Revocation MUST prevent new sessions and sync operations.
- Re-pairing after revocation requires a fresh request and explicit approval.
- Device names are labels, not proof of identity.

## Transport gate

The [transport profile](transport-profile.md) describes the TLS 1.3 and first-contact identity-verification requirements. No production cryptographic handshake, certificate enrollment, QR verification, or network daemon is implemented yet. Do not expose the in-memory reference state machine to a network.

## Recovery

Lost, reset, or replaced devices require a clear re-enrollment path. A cloud account must not silently restore local device trust without user confirmation on the receiving device.
