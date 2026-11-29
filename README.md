# kOS Connect

Local-first device discovery, pairing, transfers, and synchronization clients for kOS Everywhere.

## Current status

Pre-alpha. This repository contains architecture documents, versioned discovery metadata, and an in-memory pairing/trust lifecycle reference.

The Python reference demonstrates request expiry, explicit approval/denial, capability reduction, single-use requests, and revocation. It is not a network daemon and does not provide cryptographic peer authentication, TLS, durable secure storage, or cross-device communication.

## Run the reference tests

From the repository root:

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Security boundary

Do not expose the reference state machine to a network or treat its nonce as authentication. A production implementation requires the authenticated transport and first-pairing identity verification described in [the transport profile](docs/transport-profile.md), platform-backed identity keys, durable revocation, and independent security review.

Discovery is untrusted. Pairing always requires explicit approval on the receiving device. Cloud services are optional; local pairing must work without an account or internet connection.

The shared route and authorization draft lives in [kOS-Core](https://github.com/KaiDevious/kOS-Core/blob/feature/core-foundation/docs/protocols/local-api-surface.md).
