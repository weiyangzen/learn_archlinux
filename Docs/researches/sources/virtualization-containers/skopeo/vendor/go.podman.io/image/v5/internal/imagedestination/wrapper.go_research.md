# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagedestination/wrapper.go

Source group: `group-037484-f1e6ba4b526a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagedestination/wrapper.go`

### Purpose
Bridges legacy/public `types.ImageDestination` implementations into the richer internal `private.ImageDestination` API by wrapping missing methods and adapting old method signatures to new option-struct-based calls.

### Important symbols and behavior
- `type wrapped struct`:
  - Embeds `types.ImageDestination`.
  - Embeds stubs:
    - `stubs.IgnoresOriginalOCIConfig`
    - `stubs.NoPutBlobPartialInitialize`
  - This composition fills optional/internal behavior gaps for old destinations.
- `FromPublic(dest types.ImageDestination) private.ImageDestination`:
  - Fast path: if `dest` already implements `private.ImageDestination`, return as-is.
  - Else return `*wrapped` with `NoPutBlobPartial` initialized from `dest.Reference()`.
- `PutBlobWithOptions(...)`:
  - Adapts to legacy `PutBlob(...)`.
  - Passes only `options.Cache` and `options.IsConfig`; returns `private.UploadedBlob` from legacy result.
- `TryReusingBlobWithOptions(...)`:
  - Rejects `options.RequiredCompression` (returns non-reused, no error).
  - Otherwise adapts to legacy `TryReusingBlob(...)`.
  - Maps compression fields into `private.ReusedBlob`, intentionally does not propagate annotations.
- `PutSignaturesWithFormat(...)`:
  - Accepts only `signature.SimpleSigning`.
  - Converts to raw `[][]byte` and calls legacy `PutSignatures`.
  - Returns `UnsupportedFormatError` for other signature types.
- `CommitWithOptions(...)`:
  - Adapts to legacy `Commit(ctx, options.UnparsedToplevel)`.

### Dependencies
- Internal API/types:
  - `go.podman.io/image/v5/internal/private`
  - `go.podman.io/image/v5/internal/signature`
  - `go.podman.io/image/v5/internal/imagedestination/stubs`
- Public interface:
  - `go.podman.io/image/v5/types`
- External:
  - `context`, `io`
  - `github.com/opencontainers/go-digest`

### Integration role
Acts as a compatibility layer during API evolution:
- Allows old transports/destinations to participate in newer internal flows without immediate full reimplementation.
- Centralizes translation from “old direct params” to “new options structs,” reducing churn across callers.

### Risks / limitations
- Feature loss in adapter path:
  - `RequiredCompression` unsupported in reuse path.
  - Non-`SimpleSigning` signature formats rejected.
  - Some richer metadata (e.g., annotations) intentionally dropped.
- Semantics depend on old implementation guarantees (`PutBlob`, `TryReusingBlob`, `Commit`), so advanced internal expectations may degrade silently when wrapped.
- Non-transactional commit semantics remain explicitly weak.

### Study notes
- This file is a key “API transition seam”; read alongside `private.ImageDestination` and `types.ImageDestination` definitions to understand capability gaps.
- Stubs indicate which behaviors are intentionally defaulted/no-op for legacy destinations.
- Useful place to inspect when adding new destination capabilities: if a new `private` method is added, wrapper/stub strategy must be updated to preserve backward compatibility.

