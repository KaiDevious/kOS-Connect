# Local Transport Profile

**Status:** Design recommendation, not an implemented or security-reviewed transport.

## Requirements

- Use the platform TLS implementation with TLS 1.3 only for new sessions.
- Disable plaintext fallback. If TLS 1.3 is unavailable, fail closed and explain the incompatibility.
- Use platform-managed device identity keys and X.509 certificates where available; prefer non-exportable private keys.
- Pin the peer's SHA-256 SubjectPublicKeyInfo fingerprint after a user-verified first-pairing step. Never accept a changed fingerprint silently.
- Require explicit approval on the receiving device before enrolling a new identity.
- Bind each authorization decision to the request ID, peer identity, expiry, and granted capability set.
- Enforce per-request expiry, replay protection, rate limits, and bounded message sizes.
- Re-check device revocation and capability grants before every privileged sync operation.
- Keep TLS private keys and any pairing material out of logs, crash reports, and diagnostics.

## Bootstrap design gate

A first-contact trust bootstrap must prevent an active network attacker from substituting a peer identity. The UX must provide a two-way user-verifiable QR or short authentication string bound to the actual TLS handshake and both device identities. A display name, IP address, mDNS record, request nonce, or certificate received over an unauthenticated channel is not sufficient.

Do not implement a custom key exchange or derive a short code from an unbound value. Select a maintained TLS library with the required channel-binding/exporter support on every target platform, specify the exact transcript binding, and publish test vectors before implementation.

## Session behavior

- Negotiate a versioned application protocol only after transport authentication.
- Reject unknown mandatory capabilities and unsupported major protocol versions.
- Set finite connection, handshake, idle, and request timeouts.
- Limit concurrent pairing attempts and per-peer request rates.
- Close sessions immediately when a device is revoked or the user disables Connect.
- Never use discovery advertisements as authorization.

## Discovery

mDNS/DNS-SD is a discovery hint only. A manual address/QR fallback is required. Discovery can be disabled and must not publish private user data.

## Implementation status

The repository currently contains architecture and state-machine references only. This profile is not a claim that TLS, certificate enrollment, QR verification, or secure device pairing has shipped.
