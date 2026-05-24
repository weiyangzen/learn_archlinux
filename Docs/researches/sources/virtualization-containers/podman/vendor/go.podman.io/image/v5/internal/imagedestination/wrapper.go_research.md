# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagedestination/wrapper.go

Source group: `group-035674-a2a87a97dfe4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagedestination/wrapper.go`

**Purpose**
- Adapter layer that upgrades a legacy/public `types.ImageDestination` implementation into the richer internal `private.ImageDestination` API.
- Preserves backward compatibility while letting internal callers use newer option-based methods.

**Important symbols / behavior**
- `type wrapped struct`: embeds `types.ImageDestination` and stub mixins:
  - `stubs.IgnoresOriginalOCIConfig`
  - `stubs.NoPutBlobPartialInitialize`
- `FromPublic(dest types.ImageDestination) private.ImageDestination`:
  - Fast-path: if `dest` already implements `private.ImageDestination`, return as-is.
  - Otherwise wrap with `wrapped` and initialize `NoPutBlobPartial` via `dest.Reference()`.
- Method shims:
  - `PutBlobWithOptions(...)` -> calls old `PutBlob(...)`, maps result into `private.UploadedBlob`.
  - `TryReusingBlobWithOptions(...)` -> rejects `RequiredCompression` (returns reusable=false), otherwise maps old `TryReusingBlob(...)` output to `private.ReusedBlob`.
  - `PutSignaturesWithFormat(...)` -> accepts only `signature.SimpleSigning`; errors on other signature formats.
  - `CommitWithOptions(...)` -> forwards to old `Commit(...)`.

**Dependencies**
- Internal/private contracts: `go.podman.io/image/v5/internal/private`, `.../signature`, `.../stubs`.
- Public-ish transport API: `go.podman.io/image/v5/types`.
- OCI digest type: `github.com/opencontainers/go-digest`.
- Standard libs: `context`, `io`.

**Integration role**
- Core compatibility bridge inside image copy/push pipeline code: internal code can standardize on `private.ImageDestination` without forcing all transports to immediately implement new methods.
- Centralizes option downgrading and feature loss handling at one boundary.

**Risks / limitations**
- Feature drop on downgrade:
  - `TryReusingBlobWithOptions` cannot satisfy `RequiredCompression`; silently reports “not reusable” instead of error.
  - Signature handling only supports simple-signing; newer formats fail.
- Annotation handling intentionally omitted when mapping reused blob compression annotations (possible metadata loss).
- Commit semantics are explicitly non-transactional; callers may over-assume rollback guarantees.
- Wrapper may mask capability gaps until runtime (behavioral differences vs native `private.ImageDestination` impls).

**Study notes**
- This file is a migration seam: useful for understanding API evolution from `types.*` to `internal/private.*`.
- To trace real behavior, inspect:
  - transport-specific `types.ImageDestination` implementations (actual storage/reuse logic),
  - `stubs` package defaults (what capabilities are declared unsupported by default),
  - callers that depend on `RequiredCompression`/signature formats to see fallback impact.

