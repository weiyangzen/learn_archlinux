# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/imagedestination/wrapper.go

Source group: `group-027953-3e79852723c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/imagedestination/wrapper.go`

### Purpose
Bridges legacy/public `types.ImageDestination` implementations into the richer internal `private.ImageDestination` API. It provides adapter methods so callers can use new option-bearing internal methods even when the backend only supports older method signatures.

### Important Symbols / Configuration
- `type wrapped struct`  
  Embeds:
  - `stubs.IgnoresOriginalOCIConfig`
  - `stubs.NoPutBlobPartialInitialize`
  - `types.ImageDestination` (the wrapped public destination)
- `FromPublic(dest types.ImageDestination) private.ImageDestination`  
  Core adapter entrypoint:
  - Pass-through if `dest` already implements `private.ImageDestination`
  - Otherwise returns `*wrapped` with `NoPutBlobPartial` initialized from `dest.Reference()`
- `PutBlobWithOptions(...)`  
  Down-converts `private.PutBlobOptions` into legacy `PutBlob(...)` args (`Cache`, `IsConfig`) and up-converts result into `private.UploadedBlob`.
- `TryReusingBlobWithOptions(...)`  
  Rejects `RequiredCompression` (returns reusable=false, no error), otherwise delegates to legacy `TryReusingBlob(...)` and maps fields into `private.ReusedBlob`.
- `PutSignaturesWithFormat(...)`  
  Accepts typed `signature.Signature`, only supports `signature.SimpleSigning`; otherwise returns `signature.UnsupportedFormatError`.
- `CommitWithOptions(...)`  
  Delegates to legacy `Commit(ctx, options.UnparsedToplevel)`.

### Dependencies
- Internal packages:
  - `go.podman.io/image/v5/internal/private`
  - `go.podman.io/image/v5/internal/signature`
  - `go.podman.io/image/v5/internal/imagedestination/stubs`
- Public/shared types:
  - `go.podman.io/image/v5/types`
  - `github.com/opencontainers/go-digest`
  - stdlib `context`, `io`

### Integration Role
Sits at the compatibility boundary between evolving internal image-copy/storage flows and transport backends that still implement the older `types.ImageDestination` contract. This reduces forced immediate backend upgrades while allowing internal code to standardize on `private.ImageDestination`.

### Risks / Limitations
- Feature loss by design:
  - `RequiredCompression` in reuse options is ignored as unsupported (silent fallback to “not reusable”).
  - Non-simple-signing signature formats are rejected.
- Annotation handling gap:
  - `CompressionAnnotations` intentionally not populated from legacy blob annotations to avoid mixing unrelated metadata.
- Transaction semantics unchanged:
  - `CommitWithOptions` preserves non-transactional behavior inherited from legacy destination.
- Adapter relies on legacy methods’ correctness for integrity/error semantics (especially blob upload behavior).

### Study Notes
- This file is a transitional shim pattern: capability detection (`type assertion`) + method translation.
- The comment on `FromPublic` emphasizes API evolution strategy: avoid exposing a public interface that third parties implement, preserving freedom to add methods later.
- Useful to compare with other wrapper adapters in the same module to identify which new private capabilities are fully represented vs intentionally degraded.

