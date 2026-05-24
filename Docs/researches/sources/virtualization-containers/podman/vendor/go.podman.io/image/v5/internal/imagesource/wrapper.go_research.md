# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagesource/wrapper.go

Source group: `group-035677-43c341d1f611`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagesource/wrapper.go`

**Purpose**
- Adapts a legacy `types.ImageSource` into internal `private.ImageSource`.
- Provides compatibility so internal code can depend on `private.ImageSource` even when only old interface implementations are available.

**Important symbols**
- `type wrapped struct { ... }`
  - Embeds `types.ImageSource` (delegation to legacy methods).
  - Embeds `stubs.NoGetBlobAtInitialize` to supply default/stub behavior for `GetBlobAt`-related initialization.
- `FromPublic(src types.ImageSource) private.ImageSource`
  - Fast path: if `src` already implements `private.ImageSource`, return it unchanged.
  - Otherwise returns `*wrapped` adapter.
- `(*wrapped) GetSignaturesWithFormat(...)`
  - Calls legacy `GetSignatures`.
  - Converts each raw signature blob to `signature.Signature` via `signature.SimpleSigningFromBlob`.

**Dependencies**
- `context` for cancellation/timeout propagation.
- `github.com/opencontainers/go-digest` for optional manifest-instance targeting.
- Internal packages: `stubs`, `private`, `signature`, and public-ish `types`.

**Integration role**
- Core bridge between old and newer image-source APIs in Podman’s vendored image stack.
- Lets internal consumers migrate to `private.ImageSource` without forcing all backends to implement it immediately.

**Risks / caveats**
- Signature conversion path hardwires `SimpleSigningFromBlob`; other signature formats may not be represented here.
- Adapter behavior relies on stubbed `NoGetBlobAt...`; callers must handle “unsupported” paths correctly.
- Minor allocation inefficiency in `GetSignaturesWithFormat` (no preallocation), not functionally risky.

**Study notes**
- Inspect `private.ImageSource` interface to see exactly which methods are satisfied via embedding vs stubs.
- Inspect `stubs.NoGetBlobAt(...)` to understand precise error/behavior contract.
- Track callsites of `FromPublic` to see where the legacy-to-private boundary is crossed.

