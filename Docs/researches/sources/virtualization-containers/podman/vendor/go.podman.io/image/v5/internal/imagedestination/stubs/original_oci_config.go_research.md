# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/original_oci_config.go

Source group: `group-035676-b5de6da08070`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/original_oci_config.go`

- **Purpose**
  - Provides a no-op implementation for `NoteOriginalOCIConfig`, for destinations that do not need early OCI config access.
- **Important symbols / configuration**
  - `type IgnoresOriginalOCIConfig struct{}`
  - `func (IgnoresOriginalOCIConfig) NoteOriginalOCIConfig(*imgspecv1.Image, error) error` always returns `nil`.
- **Dependencies**
  - `github.com/opencontainers/image-spec/specs-go/v1` (`imgspecv1.Image`).
- **Integration role**
  - Embedded into destination implementations to satisfy the interface contract without storing or acting on source OCI config.
- **Risks**
  - Silent discard of source config and associated retrieval errors (`configErr`), which can hide optimization opportunities or validation/reporting signals.
- **Study notes**
  - This stub is intentionally behaviorless; any destination needing blob reuse decisions based on original config must override with real logic.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/put_blob_partial.go`

- **Purpose**
  - Supplies reusable default behavior for transports that either do not support partial blob upload or explicitly mark support.
- **Important symbols / configuration**
  - `NoPutBlobPartialInitialize{transportName string}` constructor path:
    - `NoPutBlobPartial(ref types.ImageReference)`
    - `NoPutBlobPartialRaw(transportName string)`
  - `SupportsPutBlobPartial() bool` on `NoPutBlobPartialInitialize` returns `false`.
  - `PutBlobPartial(...)` on `NoPutBlobPartialInitialize` returns an internal-error `fmt.Errorf(...)`.
  - `ImplementsPutBlobPartial` only provides `SupportsPutBlobPartial() bool` returning `true`.
- **Dependencies**
  - `context`, `fmt`
  - `go.podman.io/image/v5/internal/private` (`BlobChunkAccessor`, `PutBlobPartialOptions`, `UploadedBlob`)
  - `go.podman.io/image/v5/types` (`ImageReference`, `BlobInfo`)
- **Integration role**
  - Standardizes capability signaling and fallback behavior across transports by embedding either:
    - unsupported stub (`NoPutBlobPartialInitialize`), or
    - support marker (`ImplementsPutBlobPartial`) when real `PutBlobPartial` is implemented elsewhere.
- **Risks**
  - If a transport embeds `ImplementsPutBlobPartial` but forgets a real `PutBlobPartial`, callers may attempt capability paths that fail unexpectedly at runtime.
  - Error message says “internal error”, indicating misuse/incorrect wiring rather than recoverable transport failure.
- **Study notes**
  - The comments define strict fallback semantics around `ErrFallbackToOrdinaryLayerDownload`; this file enforces only the “unsupported” branch, not fallback policy itself.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/signatures.go`

- **Purpose**
  - Provides signature-capability stubs for destinations that cannot store signatures, plus a trivial always-supported variant.
- **Important symbols / configuration**
  - `NoSignaturesInitialize{message string}` via `NoSignatures(message string)`.
  - `SupportsSignatures(ctx)` returns `errors.New(message)`.
  - `PutSignaturesWithFormat(...)`:
    - returns error if `len(signatures) != 0`
    - returns `nil` when empty signature list.
  - `AlwaysSupportsSignatures` with `SupportsSignatures(ctx) error` returning `nil`.
- **Dependencies**
  - `context`, `errors`
  - `github.com/opencontainers/go-digest`
  - `go.podman.io/image/v5/internal/signature` (`Signature`)
- **Integration role**
  - Centralizes default signature behavior so transports can embed explicit support/non-support policies without reimplementing boilerplate.
- **Risks**
  - `AlwaysSupportsSignatures` can overstate capability if runtime/storage constraints still fail later in `PutSignaturesWithFormat`.
  - Non-support stub allows empty signature writes silently; callers must not interpret `nil` there as support for real signature persistence.
- **Study notes**
  - Interface expects post-`PutManifest` invocation ordering and optional per-instance digest targeting for manifest lists; stubs preserve API contract but not persistence.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagedestination/stubs/stubs.go`

- **Purpose**
  - Package-level documentation defining the stub pattern for `private.ImageDestination` partial implementations.
- **Important symbols / configuration**
  - Distinguishes two embedding styles:
    - pure stubs (no initialization), e.g. `ImplementsPutBlobPartial`
    - constructor-required stubs (suffix `Initialize`), e.g. `NoPutBlobPartialInitialize`
  - Shows expected struct embedding and constructor assignment pattern.
- **Dependencies**
  - No runtime imports; this file is documentation + package declaration.
- **Integration role**
  - Acts as the design contract for how internal/wrapper and transport implementations should compose these stubs with minimal dependency drag.
- **Risks**
  - Misunderstanding `Initialize` convention can lead to zero-value stubs with missing contextual fields (e.g., empty transport name in errors).
- **Study notes**
  - The stated goal is low-dependency composability; implementation-heavy behavior is intentionally kept outside this package (contrast with `imagedestination/impl`).

