# Security Policy

## Reporting

Do not publish exploitable details in public issues. Use GitHub private vulnerability reporting if enabled, or contact the repository owner through a private channel. Include affected commit/version, reproduction steps, impact, and mitigation ideas. Do not include real credentials, private keys, or personal data.

## Security requirements

- Discovery data is untrusted and does not establish identity.
- Pairing requires explicit approval on the receiving device.
- Sessions use established authenticated encryption protocols and reviewed platform libraries.
- Private keys remain in platform-appropriate secure storage and are never synchronized.
- Every paired device is visible and revocable.
- Sync authorization is scoped by data category.
- File transfers validate paths, size limits, and content integrity.
- Network input is validated and bounded.
- Logs and diagnostics exclude secrets and unnecessary personal data.
- Cloud connectivity is optional and disabled until the user enables it.

## Vulnerability response

Maintainers should assess severity, affected platforms, and whether the issue crosses the shared Core contract. Coordinate fixes with affected OS and Cloud repositories before public disclosure.
