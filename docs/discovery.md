# Local Device Discovery Requirements

**Status:** Draft, pre-alpha

## Purpose

Discovery helps users find potential kOS peers on the same local network. It is a convenience feature, not an authentication mechanism.

## Proposed mechanism

mDNS/DNS-SD is the initial candidate for local discovery. Implementations must also provide a manual fallback such as scanning a short-lived QR code or entering a connection code/address, because multicast may be blocked by guest networks, VLANs, VPNs, access-point isolation, or platform restrictions.

## Requirements

- Advertise only the minimum metadata needed to identify a compatible kOS service.
- Never advertise passwords, tokens, private keys, or sensitive user data.
- Treat all discovery responses as untrusted input.
- Validate advertised service names, addresses, ports, and protocol capabilities.
- Apply network timeouts, response-size limits, and rate limits.
- Do not automatically pair or transfer data with a discovered device.
- Let users disable discovery.
- Avoid exposing device presence on public or untrusted networks without user control.
- Handle duplicate names and changing network addresses safely.

## User experience

Display discovered devices as untrusted candidates until the pairing flow completes. Show enough information for the user to recognize the intended device, but do not treat a display name as a cryptographic identity.

## Open decisions

- Exact DNS-SD service type and TXT record schema.
- Advertisement lifetime and refresh policy.
- Whether discovery is enabled by default on each platform.
- Platform-specific permission requirements.
- QR/manual fallback payload format.

These decisions must align with the kOS-Core pairing specification.
