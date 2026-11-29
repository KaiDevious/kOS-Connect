# kOS-Connect Architecture

**Status:** Draft, pre-alpha  
**Date:** 2026-11-29

## 1. Responsibilities

kOS-Connect is the client-side connectivity layer for kOS Everywhere. It coordinates discovery, pairing, trusted-device sessions, and synchronization. It consumes canonical contracts from kOS-Core and leaves cloud server behavior to kOS-Cloud.

## 2. Logical components

1. **Discovery adapter** — finds possible peers on a local network or accepts a manual connection target.
2. **Pairing coordinator** — guides a user through explicit approval and delegates the cryptographic handshake to a reviewed implementation.
3. **Identity adapter** — creates and accesses per-installation identity material through platform secure storage.
4. **Session transport** — maintains authenticated encrypted sessions and applies timeouts and resource limits.
5. **Authorization layer** — checks trusted-device status and per-category permissions before an operation.
6. **Sync coordinator** — exchanges manifests and changes using kOS-Core schemas and conflict policies.
7. **Transfer manager** — coordinates bounded, resumable file transfer and verifies content integrity.
8. **Platform adapter** — integrates native networking, secure storage, notifications, background execution, and UI lifecycle.

## 3. Dependency direction

- kOS-Connect depends on versioned kOS-Core contracts.
- OS applications depend on kOS-Connect through platform-appropriate adapters or bindings.
- kOS-Cloud may implement the same logical sync contract remotely, but does not become a dependency for local operation.
- kOS-Design informs the host application's UI; it is not a networking dependency.

## 4. Local and cloud paths

Local path: discover or manually select peer → request pairing → user approval → authenticated session → authorized sync or transfer.

Cloud path: user explicitly enables cloud → client authenticates to the configured kOS-Cloud service → service authorizes device and category → sync operations use the shared Core data model.

Local and cloud transports must not bypass the same authorization and data-category rules.

## 5. Failure behavior

- Discovery failure: show manual connection option; do not imply no devices exist.
- Pairing denied or expired: discard temporary pairing state.
- Authentication failure: close the session and avoid retry loops.
- Network loss: preserve safe transfer checkpoints and retry only within bounded policy.
- Revocation: reject subsequent operations and clear session credentials.
- Unsupported schema or protocol: return a structured compatibility error.

## 6. Platform independence

The shared logic should avoid assuming one UI toolkit or one operating system. Native adapters provide secure key storage, background task scheduling, network APIs, and user-facing permission prompts.

## 7. Implementation gate

Before production pairing code is written, select and document a reviewed authenticated key-exchange and session protocol, define interoperability test vectors, and complete a security review. This repository's requirements are not a substitute for that work.
