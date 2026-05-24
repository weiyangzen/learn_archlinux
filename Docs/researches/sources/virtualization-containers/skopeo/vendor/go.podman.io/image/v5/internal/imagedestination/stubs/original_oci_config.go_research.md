# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/original_oci_config.go

Source group: `group-037486-a16c37ae5eae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/original_oci_config.go`

**Purpose**
Provides a no-op implementation for `NoteOriginalOCIConfig` in image destinations that do not need early/source OCI config data.

**Important symbols / configuration**
- `type IgnoresOriginalOCIConfig struct{}`
- `func (IgnoresOriginalOCIConfig) NoteOriginalOCIConfig(ociConfig *imgspecv1.Image, configErr error) error`
  - Always returns `nil`.
  - Ignores both successful config (`ociConfig`) and retrieval error (`configErr`).

**Dependencies**
- `github.com/opencontainers/image-spec/specs-go/v1` (`imgspecv1.Image`).

**Integration role**
- Embeddable stub for implementations of `private.ImageDestination`-like interfaces where source OCI config is irrelevant.
- Supports interface conformance without forcing destination-specific logic for source config handling.

**Risks**
- Silent discard of `configErr` can hide source-image/artifact distinctions if caller expects destination-side validation.
- Any optimization path depending on early config availability will not be possible with this stub.

**Study notes**
- This is a capability-declaration-by-behavior: destination explicitly opts out of source OCI config use.
- Useful to compare with destinations that use config in `TryReusingBlob/PutBlob` decisions.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/put_blob_partial.go`

**Purpose**
Supplies default behavior for transports that do not support chunk-based partial blob upload (`PutBlobPartial`), plus a positive capability marker for transports that do.

**Important symbols / configuration**
- `type NoPutBlobPartialInitialize struct { transportName string }`
- Constructors:
  - `NoPutBlobPartial(ref types.ImageReference)`
  - `NoPutBlobPartialRaw(transportName string)`
- Methods:
  - `SupportsPutBlobPartial() bool` → `false`
  - `PutBlobPartial(...) (private.UploadedBlob, error)` → formatted internal-error message naming transport.
- `type ImplementsPutBlobPartial struct{}`
  - `SupportsPutBlobPartial() bool` → `true`

**Dependencies**
- Stdlib: `context`, `fmt`
- Internal: `go.podman.io/image/v5/internal/private`
- API types: `go.podman.io/image/v5/types`

**Integration role**
- `NoPutBlobPartialInitialize` is constructor-backed embedding stub for destinations/transports lacking this feature.
- `ImplementsPutBlobPartial` is a pure marker stub to declare support when real `PutBlobPartial` exists elsewhere in the destination type.

**Risks**
- If a destination embeds `ImplementsPutBlobPartial` but fails to provide correct `PutBlobPartial`, runtime mismatch can occur.
- Error text says “internal error”; callers relying on fallback semantics must only fallback on specific sentinel errors (as comment states), so this path intentionally blocks fallback misuse.

**Study notes**
- Clear split between:
  - capability probe (`SupportsPutBlobPartial`)
  - execution path (`PutBlobPartial`)
- Constructor pattern preserves transport name for better diagnostics without extra coupling.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/signatures.go`

**Purpose**
Implements signature capability stubs for destinations that either cannot store signatures or always report signature support.

**Important symbols / configuration**
- `type NoSignaturesInitialize struct { message string }`
- Constructor: `NoSignatures(message string)`
- Methods:
  - `SupportsSignatures(ctx)` → `errors.New(message)`
  - `PutSignaturesWithFormat(ctx, signatures, instanceDigest)`:
    - returns error if `len(signatures) != 0`
    - returns `nil` for empty signature set.
- `type AlwaysSupportsSignatures struct{}`
  - `SupportsSignatures(ctx)` → `nil`

**Dependencies**
- Stdlib: `context`, `errors`
- External: `github.com/opencontainers/go-digest`
- Internal: `go.podman.io/image/v5/internal/signature`

**Integration role**
- `NoSignaturesInitialize` provides explicit user-facing failure reason while still permitting no-op writes of empty signature collections.
- `AlwaysSupportsSignatures` is a lightweight affirmative stub for transports that can accept signatures (or defer failure to write time).

**Risks**
- Returning `nil` for empty signatures may mask unsupported-signature storage in flows that treat empty writes as success checkpoints.
- `AlwaysSupportsSignatures` can overpromise; actual put may still fail, so callers must not treat support probe as guarantee.

**Study notes**
- API contract is intentionally two-phase: “can support?” check and actual write can diverge.
- `instanceDigest` support indicates manifest-list-aware signature addressing, even in stub path.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/stubs.go`

**Purpose**
Package-level documentation defining the stub strategy for `private.ImageDestination` partial implementations.

**Important symbols / configuration**
- No executable symbols; this file is design guidance.
- Distinguishes:
  - **Pure stubs** (embed directly, e.g. `ImplementsPutBlobPartial`)
  - **Initialize stubs** (require constructor call, e.g. `NoPutBlobPartialInitialize`)

**Dependencies**
- None beyond package declaration; intentionally minimal to avoid dependency drag.

**Integration role**
- Acts as usage contract for embedding patterns in destination implementations and wrappers.
- Explains why `stubs` exists separately from heavier implementation packages.

**Risks**
- Misreading constructor-required stubs as pure stubs can leave zero-value fields (e.g., missing transport name/message), reducing diagnostics quality.
- Since this is comment-driven API guidance, enforcement is compile-time only through type/method presence, not constructor usage correctness.

**Study notes**
- Naming convention (`Initialize`) is a semantic signal for required constructor initialization.
- This package is designed for low-friction composition in transport-specific destination types.

