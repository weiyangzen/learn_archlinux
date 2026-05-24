# Research: sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/trustedmetadata/trustedmetadata.go

Source group: `group-034032-25f36df2c670`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/trustedmetadata/trustedmetadata.go`

### Purpose
Implements a stateful TUF client trust store (`TrustedMetadata`) that enforces the update workflow for `root -> timestamp -> snapshot -> targets/delegated targets`, with signature, version, hash/length, and expiry checks.

### Important symbols and configuration
- `type TrustedMetadata`
  - Fields: `Root`, `Timestamp`, `Snapshot`, `Targets` (role->targets metadata), `RefTime`.
  - Explicitly **not thread-safe**.
- `New(rootData []byte)`
  - Initializes trust state, sets `RefTime = time.Now().UTC()`, loads initial trusted root.
- `UpdateRoot`
  - Only allowed before timestamp is loaded.
  - Requires root version to increment by exactly 1.
  - Verifies new root by old root and by itself.
- `UpdateTimestamp`
  - Requires final root not expired.
  - Verifies signature via root; enforces anti-rollback on timestamp and snapshot meta versions.
  - Allows loading intermediate timestamp, then calls `checkFinalTimestamp` (may return expiry error after state update).
- `UpdateSnapshot(snapshotData, isTrusted)`
  - Requires timestamp loaded and top-level targets not yet loaded.
  - If `isTrusted == false`, verifies bytes against timestamp hash/length.
  - Verifies signature via root; anti-rollback across snapshot meta entries.
  - Allows intermediate snapshot, then calls `checkFinalSnapshot` (expiry/version mismatch may error after state update).
- `UpdateTargets` / `UpdateDelegatedTargets`
  - Require valid final snapshot and delegator presence.
  - Verify hash/length via snapshot meta, signature via delegator, exact version match, non-expired.
- `loadTrustedRoot`
  - Parses root, checks type, self-signature verification.

### Dependencies
- Standard library: `fmt`, `time`.
- Core dependency: `github.com/theupdateframework/go-tuf/v2/metadata`
  - Metadata parsers (`Root()/Timestamp()/Snapshot()/Targets().FromBytes`)
  - Role constants (`ROOT`, `TIMESTAMP`, `SNAPSHOT`, `TARGETS`)
  - Signature/delegation verification (`VerifyDelegate`)
  - Hash/length verification (`VerifyLengthHashes`)
  - Error types and logger (`ErrRuntime`, `ErrRepository`, etc.; `GetLogger`)

### Integration role
This file is the trust-policy gate for repository metadata ingestion in Moby’s vendored TUF stack. Other code can feed downloaded metadata in sequence and rely on this component to reject rollback/forgery/inconsistent metadata while preserving enough intermediate state for recovery attempts.

### Risks and edge behaviors
- Concurrency risk: mutable shared state and map writes without locking.
- Order-sensitive API: incorrect call order returns runtime errors.
- State-on-error nuance:
  - Timestamp/snapshot may be stored even when returned error indicates expired/final-invalid metadata (intentional for rollback protection).
- Assumes required entries exist in metadata maps (e.g., `snapshot.json` in timestamp meta); malformed-but-parsed metadata could surface as downstream verification/version errors.
- `RefTime` fixed at construction; long-lived instances compare expiry against that reference time, not “now”.

### Study notes
- Read as a direct implementation of TUF client workflow checks (comments reference “client workflow 5.3.10”).
- Pay attention to distinction between:
  - “intermediate acceptance for recovery/rollback protection”
  - “final validity required before next stage.”
- Best mental model: this is a finite-state verifier with monotonic trust progression plus guarded exceptions for fast-forward/rollback resilience.

