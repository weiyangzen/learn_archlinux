# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagesource/impl/layer_infos.go

Source group: `group-035678-038bc2f3b97c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagesource/impl/compat.go`

- **Purpose**: Backward-compatibility adapter for obsolete `types.ImageSource` behavior, layered on top of newer `private.ImageSourceInternalOnly`.
- **Important symbols/configuration**:
  - `type Compat struct { src private.ImageSourceInternalOnly }`
  - `AddCompat(src)` constructor-like helper for embedding initialization.
  - `(*Compat).GetSignatures(...)` implements old signature API by down-converting from `GetSignaturesWithFormat`.
- **Dependencies**:
  - `context`
  - `github.com/opencontainers/go-digest` for optional manifest-instance targeting.
  - Internal packages: `private`, `signature`.
- **Integration role**:
  - Intended to be embedded in concrete source implementations (`impl.Compat` field).
  - Bridges old callers expecting `[][]byte` signatures while underlying source may return multiple signature formats.
- **Risks/edge cases**:
  - Non-`SimpleSigning` signatures are silently dropped; compatibility-preserving, but can hide available signature data.
  - Potential semantic mismatch for tools expecting complete signature sync.
- **Study notes**:
  - This file documents an intentional tradeoff: avoid breaking old callers at cost of format loss.
  - Useful pattern: compatibility shim with explicit downgrade policy.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagesource/impl/layer_infos.go`

- **Purpose**: Stub implementation for sources where copy-time layer info does not need adjustment.
- **Important symbols/configuration**:
  - `type DoesNotAffectLayerInfosForCopy struct{}`
  - `LayerInfosForCopy(...) ([]types.BlobInfo, error)` returns `nil, nil` (manifest values unchanged).
- **Dependencies**:
  - `context`
  - `opencontainers/go-digest`
  - `go.podman.io/image/v5/types` (`types.BlobInfo`)
- **Integration role**:
  - Mixin-like default for `ImageSource` implementations that do not rewrite or remap layer blob references during copy.
- **Risks/edge cases**:
  - Returning `nil` delegates fully to manifest-declared layer descriptors; incorrect for sources needing transformed digest/size mapping.
  - Caller contract warns duplicates are semantically relevant; this stub bypasses list generation entirely.
- **Study notes**:
  - `nil` here is meaningful (“no override”), not an error path.
  - Good baseline implementation to embed when custom layer mapping is unnecessary.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagesource/impl/properties.go`

- **Purpose**: Encapsulates immutable-per-instance source properties and exposes method-based accessors expected by internal interfaces.
- **Important symbols/configuration**:
  - `type Properties { HasThreadSafeGetBlob bool }`
  - `type PropertyMethodsInitialize { vals Properties }`
  - `PropertyMethods(vals)` factory and `HasThreadSafeGetBlob()` method.
- **Dependencies**:
  - No external imports in this file.
- **Integration role**:
  - Provides method implementation via composition/embedding instead of duplicating boilerplate in each source.
  - Separation between data struct (`Properties`) and method carrier (`PropertyMethodsInitialize`) avoids Go field/method naming conflict.
- **Risks/edge cases**:
  - Misstating `HasThreadSafeGetBlob` could introduce concurrency bugs or underutilized parallelism.
- **Study notes**:
  - This is a small interface-adapter idiom for Go: store config in value struct, expose interface methods via wrapper type.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/imagesource/impl/signatures.go`

- **Purpose**: Null-object implementation for sources with no signatures.
- **Important symbols/configuration**:
  - `type NoSignatures struct{}`
  - `GetSignaturesWithFormat(...)` returns `nil, nil`.
- **Dependencies**:
  - `context`
  - `opencontainers/go-digest`
  - internal `signature` package type `[]signature.Signature`.
- **Integration role**:
  - Embeddable default to satisfy signature-related interface methods without custom logic.
  - Works with `compat.go` path: old `GetSignatures` shim will naturally produce no signatures.
- **Risks/edge cases**:
  - Indistinguishes “no signatures exist” from “not implemented but silently ignored” at this layer; higher layers must decide policy.
- **Study notes**:
  - Canonical stub pattern in this package: explicit no-op methods returning successful empty state.

