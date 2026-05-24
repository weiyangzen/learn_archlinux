# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/imagedestination/impl/properties.go

Source group: `group-037485-fb6aaf6a4469`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `compat.go`
**Purpose**
- Compatibility shim that lets a `private.ImageDestinationInternalOnly` implementation satisfy obsolete `types.ImageDestination` methods.
- Centralizes old-to-new API translation (`*WithOptions` methods and type conversions).

**Important symbols / configuration**
- `type Compat struct { dest private.ImageDestinationInternalOnly }`: embedded adapter state.
- `AddCompat(dest)`: constructor used via embedding pattern in destination structs.
- `PutBlob(...)`: forwards to `PutBlobWithOptions`, mapping cache via `blobinfocache.FromBlobInfoCache`, returning legacy `types.BlobInfo`.
- `TryReusingBlob(...)`: forwards to `TryReusingBlobWithOptions`; maps compression metadata back; preserves `MediaType` only when digest unchanged.
- `PutSignatures(...)`: converts raw `[][]byte` into `[]signature.Signature` using `signature.SimpleSigningFromBlob`.
- `Commit(...)`: forwards to `CommitWithOptions` with `private.CommitOptions{UnparsedToplevel: ...}`.

**Dependencies**
- Internal: `blobinfocache`, `private`, `signature`.
- Public/semipublic types: `types`, `go-digest`.
- Standard: `context`, `io`.

**Integration role**
- Used by destination implementations that embed `impl.Compat` to avoid re-implementing deprecated interface surface.
- Bridges old callers to newer option-based internal APIs without changing transport-specific logic.

**Risks**
- Behavior drift risk if new internal options evolve but compat mapping is not kept aligned.
- `TryReusingBlob` intentionally conditionally preserves `MediaType`; callers assuming strict media-type propagation may still see variation.
- Signature conversion assumes simple-signing blob format for legacy path.

**Study notes**
- Read this alongside `private.ImageDestinationInternalOnly` and `types.ImageDestination` to see exact contract differences.
- Comments here encode important semantics (non-transactional `Commit`, blob verification/cleanup expectations).

---

### `helpers.go`
**Purpose**
- Small helper to decide whether the original blob candidate is valid for reuse under `TryReusingBlob` option constraints.

**Important symbols / configuration**
- `OriginalCandidateMatchesTryReusingBlobOptions(opts private.TryReusingBlobOptions) bool`.
- Builds `manifest.ReuseConditions` from:
  - `opts.PossibleManifestFormats`
  - `opts.RequiredCompression`
  - compares against `opts.OriginalCompression`.

**Dependencies**
- `internal/manifest` for compression/reuse decision logic.
- `internal/private` for option struct.

**Integration role**
- Shared predicate for destination reuse code paths; keeps compression-format acceptance logic centralized with manifest rules.

**Risks**
- Any semantics changes in `manifest.CandidateCompressionMatchesReuseConditions` affect reuse decisions globally.
- Thin wrapper: easy to overlook when debugging reuse mismatches.

**Study notes**
- Follow into `manifest.CandidateCompressionMatchesReuseConditions` for the authoritative compression compatibility matrix.

---

### `properties.go`
**Purpose**
- Defines immutable-per-instance destination capability/configuration bundle and helper methods implementing corresponding `private.ImageDestination` property methods.

**Important symbols / configuration**
- `type Properties` fields:
  - `SupportedManifestMIMETypes`
  - `DesiredLayerCompression`
  - `AcceptsForeignLayerURLs`
  - `MustMatchRuntimeOS`
  - `IgnoresEmbeddedDockerReference`
  - `HasThreadSafePutBlob`
- `type PropertyMethodsInitialize { vals Properties }`: method provider wrapper.
- `PropertyMethods(vals Properties)`: constructor returning wrapper with accessor methods.

**Dependencies**
- `types.LayerCompression` from `go.podman.io/image/v5/types`.

**Integration role**
- Boilerplate-reduction utility: destination implementations can compose these methods instead of hand-writing each property accessor.
- Encodes destination capabilities that influence copy/push behavior elsewhere (manifest conversion, compression, concurrency assumptions).

**Risks**
- Misconfigured flags can cause subtle behavior issues (e.g., wrong compression policy, unsafe concurrent `PutBlob`, manifest/reference handling mismatches).
- Nil/empty `SupportedManifestMIMETypes` means permissive behavior; incorrect assumptions about strict filtering can occur.

**Study notes**
- Treat `Properties` as part of transport contract; verify each field against backend capabilities when implementing a new destination.
- The wrapper split (`PropertyMethodsInitialize` vs `Properties`) is a Go naming constraint workaround (field/method name collision).

