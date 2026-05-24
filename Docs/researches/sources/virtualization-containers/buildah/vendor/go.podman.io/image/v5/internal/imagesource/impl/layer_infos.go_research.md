# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/imagesource/impl/layer_infos.go

Source group: `group-027957-e25c508964c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/imagesource/impl/compat.go`

- **Purpose**
  - Backward-compatibility adapter: implements obsolete `types.ImageSource` behavior on top of newer `private.ImageSourceInternalOnly`.
  - Bridges old `GetSignatures` API (`[][]byte`) to newer multi-format signature API.

- **Important symbols / configuration**
  - `type Compat struct { src private.ImageSourceInternalOnly }`: wrapper holding the real source.
  - `AddCompat(src) Compat`: helper for embedding/initialization in concrete source structs.
  - `(*Compat).GetSignatures(...) ([][]byte, error)`: fetches from `GetSignaturesWithFormat`, filters to `signature.SimpleSigning`, discards other signature formats.

- **Dependencies**
  - `context.Context`
  - `github.com/opencontainers/go-digest` (`*digest.Digest` for manifest-instance targeting)
  - Internal packages: `private`, `signature`

- **Integration role**
  - Used by image source implementations embedding `impl.Compat` to satisfy legacy method surface without duplicating code.
  - Keeps callers expecting old simple-signing byte blobs working while internals move to typed signature formats.

- **Risks / caveats**
  - Non-`SimpleSigning` signatures are silently dropped; potential metadata loss for sync/mirroring workflows.
  - Behavior intentionally favors compatibility over strict completeness; callers may incorrectly assume “no signatures”.
  - `instanceDigest` semantics matter for manifest lists; wrong digest selection can yield mismatched signatures.

- **Study notes**
  - Track call sites that still consume `GetSignatures` vs `GetSignaturesWithFormat`.
  - Verify whether any consumers now require non-simple signature formats and should bypass this compatibility layer.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/imagesource/impl/layer_infos.go`

- **Purpose**
  - Stub mixin for sources where copy-time layer metadata does not need rewriting.

- **Important symbols / configuration**
  - `type DoesNotAffectLayerInfosForCopy struct{}`
  - `LayerInfosForCopy(...) ([]types.BlobInfo, error)` returns `nil, nil` to signal manifest layer infos are acceptable as-is.

- **Dependencies**
  - `context.Context`
  - `*digest.Digest`
  - `go.podman.io/image/v5/types` (`types.BlobInfo`)

- **Integration role**
  - Embeddable default implementation for `ImageSource` variants that don’t transform/compress/encrypt layer blobs during copy preparation.

- **Risks / caveats**
  - Returning `nil` assumes manifest-provided blob descriptors remain valid for `GetBlob`; wrong for sources that remap digests/sizes.
  - API contract warns duplicates in returned list are semantically relevant; custom implementations must preserve ordering/duplication if overriding.

- **Study notes**
  - Confirm which transports/sources override this method (e.g., format-converting or layer-mutating sources).

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/imagesource/impl/properties.go`

- **Purpose**
  - Encapsulates immutable per-source capability flags and exposes them through methods expected by internal interfaces.

- **Important symbols / configuration**
  - `type Properties { HasThreadSafeGetBlob bool }`
  - `type PropertyMethodsInitialize { vals Properties }`
  - `PropertyMethods(vals)`: constructor returning method-bearing wrapper.
  - `(PropertyMethodsInitialize).HasThreadSafeGetBlob() bool`: accessor method.

- **Dependencies**
  - No external imports.

- **Integration role**
  - Mixin-style helper for implementing property methods without manual boilerplate.
  - Explicit split between `Properties` data and method wrapper avoids Go field/method name conflicts.

- **Risks / caveats**
  - Incorrect `HasThreadSafeGetBlob` value can cause either unsafe concurrency (if set true wrongly) or missed parallelism (if set false conservatively).
  - Property is treated as lifetime-constant; dynamic runtime changes are not represented.

- **Study notes**
  - Check where this flag influences copy/pull parallelization logic and whether transports set it consistently with actual blob reader behavior.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/imagesource/impl/signatures.go`

- **Purpose**
  - Null-object implementation for sources that provide no signatures.

- **Important symbols / configuration**
  - `type NoSignatures struct{}`
  - `GetSignaturesWithFormat(...) ([]signature.Signature, error)` returns `nil, nil`.

- **Dependencies**
  - `context.Context`
  - `*digest.Digest`
  - `go.podman.io/image/v5/internal/signature`

- **Integration role**
  - Embeddable default to satisfy signature-related interface methods without transport-specific logic.
  - Works with `compat.go`: legacy `GetSignatures` will also surface as empty.

- **Risks / caveats**
  - “No signatures” may be indistinguishable from “signature retrieval intentionally unsupported” at this layer.
  - If a source later gains signature support but keeps embedding this stub, signatures will be silently omitted.

- **Study notes**
  - Audit which image sources embed `NoSignatures` and whether that matches transport/security expectations.

