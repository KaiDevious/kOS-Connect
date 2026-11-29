# kOS-Connect

Cross-platform device discovery, pairing, local communication, and synchronization clients for **kOS Everywhere**.

kOS-Connect implements client-side connectivity workflows against the platform-neutral contracts defined in [kOS-Core](https://github.com/KaiDevious/kOS-Core). It is intended to be integrated by kOS Desktop, PhoneOS, WatchOS, and ConsoleOS through native platform adapters.

## Scope

- Local device discovery with manual fallback.
- User-approved device pairing and trust management.
- Authenticated, encrypted device sessions.
- Client-side synchronization orchestration.
- Resumable file-transfer coordination and integrity verification.
- Platform adapter interfaces for native secure storage, networking, and background execution.

## Non-goals

- Defining a competing data model or protocol independent of kOS-Core.
- Implementing a cloud account or cloud storage backend; that belongs in kOS-Cloud.
- Replacing platform secure storage or native permission systems.
- Treating discovery as proof of device identity.
- Shipping a custom cryptographic algorithm or unaudited handshake.

## Current status

**Pre-alpha / architecture phase.** This repository currently establishes requirements and architecture. It does not yet provide a production-ready pairing service, cryptographic protocol, or sync client.

## Architecture

- `docs/architecture.md` — component boundaries and platform adapters.
- `docs/discovery.md` — local discovery requirements.
- `docs/pairing.md` — pairing lifecycle and trust requirements.
- `docs/sync-client.md` — client synchronization behavior.
- `docs/threat-model.md` — initial threats and mitigations.

## Related repositories

- [kOS-Core](https://github.com/KaiDevious/kOS-Core) — canonical contracts and schemas.
- [kOS-Design](https://github.com/KaiDevious/kOS-Design) — shared visual language.
- [kOS-Cloud](https://github.com/KaiDevious/kOS-Cloud) — optional remote service.
- [kOS Desktop](https://github.com/KaiDevious/kOS)
- [kOS-PhoneOS](https://github.com/KaiDevious/kOS-PhoneOS)
- [kOS-WatchOS](https://github.com/KaiDevious/kOS-WatchOS)
- [kOS-ConsoleOS](https://github.com/KaiDevious/kOS-ConsoleOS)

## Dependencies and boundaries

kOS-Connect MUST follow the versioned contracts published by kOS-Core. It MAY use platform-specific implementations for discovery, secure key storage, networking, and background work. Platform-specific UI belongs in the relevant OS repository and should follow kOS-Design.

## License

Apache License 2.0. See LICENSE. Third-party dependencies and assets retain their own licenses and notices.
