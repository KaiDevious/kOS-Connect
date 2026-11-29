# Pairing and Trusted Device Requirements

**Status:** Draft, pre-alpha

## User-visible lifecycle

1. User opens the device-management or Connect interface.
2. The initiating device discovers a peer or uses a manual fallback.
3. The initiating device sends a short-lived pairing request.
4. The receiving device displays the requester and requested permissions.
5. The user explicitly approves or denies on the receiving device.
6. Both devices verify a short authentication string or equivalent out-of-band confirmation.
7. A reviewed authenticated key-exchange establishes the secure session.
8. The devices store public identity and trust metadata using platform facilities.
9. The user can inspect permissions, rename a device locally, pause sync, or revoke trust.

## Requirements

- Discovery MUST NOT imply trust.
- Approval MUST occur on the device being enrolled.
- Pairing requests MUST expire and be single-use.
- Pairing secrets MUST NOT be written to logs or analytics.
- A device may be trusted without enabling every sync category.
- Revocation MUST prevent future sessions and sync operations.
- Re-pairing after revocation requires a new explicit approval.
- Device names are labels, not proof of identity.

## Cryptographic implementation gate

Do not invent a handshake, key derivation scheme, cipher suite, or authentication protocol. Select a reviewed standard protocol and platform-supported library, document version negotiation and test vectors, and obtain security review before implementation.

## Recovery

Lost, reset, or replaced devices require a clear re-enrollment path. A cloud account must not silently restore local device trust without user confirmation on the receiving device.
