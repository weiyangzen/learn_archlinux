# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/imagesource/wrapper.go

Source group: `group-027956-2e891e08d87c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/imagesource/wrapper.go`

### Purpose
Bridges legacy/public `types.ImageSource` implementations into the richer internal `private.ImageSource` API. It acts as an adapter so internal callers can rely on `private.ImageSource` behavior even when given only `types.ImageSource`.

### Important Symbols / Configuration
- `type wrapped struct`
  - Embeds `types.ImageSource`.
  - Embeds `stubs.NoGetBlobAtInitialize` to provide default/stub behavior for `GetBlobAt`-related initialization path.
- `FromPublic(src types.ImageSource) private.ImageSource`
  - Fast-path: if `src` already implements `private.ImageSource`, return it unchanged.
  - Otherwise returns `*wrapped` with:
    - `NoGetBlobAtInitialize: stubs.NoGetBlobAt(src.Reference())`
    - `ImageSource: src`
- `(*wrapped) GetSignaturesWithFormat(...)`
  - Calls legacy `GetSignatures`.
  - Converts returned raw signature blobs to `[]signature.Signature` via `signature.SimpleSigningFromBlob`.

### Dependencies
- `context` for request scoping/cancellation.
- `github.com/opencontainers/go-digest` for optional manifest-instance digest selection.
- Internal packages:
  - `stubs` (default behavior for not-implemented features),
  - `private` (target internal interface),
  - `signature` (typed signature wrappers).
- `go.podman.io/image/v5/types` (legacy/public source interface).

### Integration Role
- Central compatibility shim between old API (`types.ImageSource`) and internal API evolution (`private.ImageSource`).
- Lets internals add methods to private API without forcing all external/legacy source implementations to update immediately.
- Signature path ensures callers can consume normalized signature objects even from older sources that only return blobs.

### Risks / Caveats
- Signature conversion assumes simple-signing blob format (`SimpleSigningFromBlob`); non-conforming blobs may fail or be semantically reduced.
- Adapter only supplies what `wrapped` and embedded stubs cover; capabilities absent in `types.ImageSource` remain unavailable or stubbed.
- Potential performance overhead from per-signature allocation/conversion in `GetSignaturesWithFormat`.

### Study Notes
- The comment on `FromPublic` is key architecture intent: avoid exposing a public interface that would freeze method set and hinder API growth.
- This file exemplifies an “internal adapter + capability detection” pattern: type-assert for full implementation first, wrap only when necessary.


