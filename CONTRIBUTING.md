# Contributing to kOS-Connect

## Development rules

- Read the relevant kOS-Core protocol and schema documents before changing behavior.
- Keep transport and platform adapters separate from sync policy.
- Do not introduce a second source of truth for device or sync data models.
- Never implement custom cryptographic primitives.
- Treat all discovered devices and network input as untrusted until authenticated.
- Avoid logging payloads, pairing secrets, tokens, or private identifiers.

## Pull requests

Include:
1. A concise problem statement and design.
2. Affected platforms and adapters.
3. Security and privacy impact.
4. Offline, retry, timeout, and failure behavior.
5. Tests or reproducible validation steps.
6. Compatibility with the supported kOS-Core contract version.

## Testing expectations

Connectivity changes should cover discovery failure, duplicate devices, user denial, expired pairing, lost network, interrupted transfer, integrity mismatch, revocation, and unsupported protocol versions.

## Security-sensitive changes

Changes to pairing, identity, authentication, authorization, encryption, or key storage require threat-model review. Use established protocols and platform cryptographic libraries.

By contributing, you agree that your contributions are provided under the repository's Apache-2.0 license, subject to applicable third-party rights.
