# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagesource/wrapper.go

Source group: `group-037487-b0a9ffbc494a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagesource/wrapper.go`

**Purpose**
- Adapts a legacy/public `types.ImageSource` into the richer internal `private.ImageSource` contract.
- Provides compatibility glue so callers can uniformly depend on internal APIs without requiring every source implementation to be upgraded immediately.

**Important symbols / behavior**
- `type wrapped struct`:
  - Embeds `types.ImageSource` (delegates existing public methods).
  - Embeds `stubs.NoGetBlobAtInitialize` to provide default behavior for `GetBlobAt`-related initialization in the private API.
- `FromPublic(src types.ImageSource) private.ImageSource`:
  - Fast path: if `src` already implements `private.ImageSource`, return it unchanged.
  - Fallback: return `*wrapped` with `NoGetBlobAt` stub initialized from `src.Reference()`.
  - Includes explicit API-evolution note: returned type should not be a public interface to allow adding methods without external breakage.
- `(*wrapped).GetSignaturesWithFormat(...)`:
  - Bridges old signature API (`GetSignatures`) to new typed signature API (`[]signature.Signature`).
  - Converts raw signature blobs using `signature.SimpleSigningFromBlob`.

**Dependencies**
- `github.com/opencontainers/go-digest`: instance manifest digest typing.
- Internal packages:
  - `internal/private` for target interface.
  - `internal/signature` for typed signature conversion.
  - `internal/imagesource/stubs` for default/no-op `GetBlobAt` initialization support.
- `go.podman.io/image/v5/types`: legacy/public source interface.

**Integration role**
- Sits at the boundary between old public image-source implementations and newer internal consumers.
- Enables internal code paths to call newer methods (`GetSignaturesWithFormat`, `GetBlobAt`-related expectations) even when the underlying source only supports older API surfaces.

**Risks / caveats**
- Signature conversion is hardcoded to `SimpleSigningFromBlob`; if non-simple-signing formats appear upstream, this wrapper may misrepresent or discard format detail.
- Wrapper relies on stubbed behavior for missing capabilities (`NoGetBlobAt...`), which can defer failures to runtime if callers assume full support.
- Empty-slice initialization then append (`res := []signature.Signature{}`) is minor inefficiency but not functional risk.

**Study notes**
- Track where `private.ImageSource` adds methods beyond `types.ImageSource`; this file is the compatibility shim for those deltas.
- Review `stubs.NoGetBlobAt` implementation to understand exact failure mode/capability signaling.
- For signature pipeline analysis, follow `GetSignatures` implementations in concrete sources and `signature.SimpleSigningFromBlob` parsing assumptions.

