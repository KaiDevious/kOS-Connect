# Synchronization Client Requirements

**Status:** Draft, pre-alpha

## Contract source

kOS-Core is the canonical source for sync schemas, category identifiers, revision semantics, and conflict requirements. kOS-Connect must not fork or redefine these contracts.

## Client workflow

1. Confirm the peer or cloud endpoint is authenticated.
2. Confirm the device remains trusted and authorized.
3. Check that the user enabled the relevant data category.
4. Exchange versioned manifests.
5. Determine changes using revision and compatibility metadata.
6. Transfer only authorized records or content.
7. Verify integrity before applying received content.
8. Surface conflicts when automatic resolution is not safe.
9. Record minimal sync status without storing secrets or payload contents in logs.

## Reliability

- Use bounded retries with backoff.
- Support cancellation and pause.
- Resume large transfers only from verified checkpoints.
- Handle network changes and process suspension.
- Enforce file size, storage, and resource limits.
- Make operations idempotent where possible.
- Never silently overwrite the only copy when merge safety is unknown.

## Data boundaries

Never sync credentials, private keys, cookies, access tokens, or arbitrary privileged system configuration. File and game-save sync require explicit user selection and platform/application-specific policy.

## Offline behavior

Local sync must not require cloud availability. Queue only operations that are safe to retry and make their pending status visible to the user. Re-check authorization and device trust before resuming queued operations.
