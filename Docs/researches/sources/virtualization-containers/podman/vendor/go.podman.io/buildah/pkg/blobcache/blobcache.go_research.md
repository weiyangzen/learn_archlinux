# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/blobcache/blobcache.go

Source group: `group-035582-f1795533759e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/blobcache/blobcache.go`

### Purpose
Defines the `blobcache` package surface for Buildah’s vendored blob caching: an interface (`BlobCache`) plus a constructor (`NewBlobCache`) that delegates implementation to `go.podman.io/image/v5/pkg/blobcache`.

### Important symbols / configuration
- `type BlobCache interface`
  - Embeds `types.ImageReference` (so cache wrapper behaves like an image reference).
  - `HasBlob(types.BlobInfo) (bool, int64, error)`: existence/size check by digest (+ optional size match if size != -1).
  - `Directory() string`: returns cache directory path.
  - `ClearCache() error`: clears cache directory contents, including non-cache-owned files (explicitly warned in comment).
- `NewBlobCache(ref, directory, compress)`
  - `directory`: target cache dir, or temp dir behavior handled by backend.
  - `compress types.LayerCompression`: controls substitution behavior for compressed/alternate blob variants during layer selection.

### Dependencies
- `go.podman.io/image/v5/pkg/blobcache` (actual implementation; imported as `imageBlobCache`).
- `go.podman.io/image/v5/types` (`ImageReference`, `BlobInfo`, `LayerCompression`).

### Integration role
Thin compatibility/forwarding layer in vendored Buildah code:
- Exposes a stable interface in this package namespace.
- Routes constructor calls directly to containers/image blobcache implementation.
- Lets callers in Buildah code depend on `buildah/pkg/blobcache` while sharing core behavior with `containers/image`.

### Risks / gotchas
- `ClearCache()` is destructive beyond cache-owned artifacts; misuse can delete unrelated files in the cache dir.
- Interface/comment mismatch: comment says “Directories returns the list of cache directories,” but method is `Directory() string` (single path). This can confuse maintainers.
- Functional behavior is mostly externalized; debugging requires tracing into `go.podman.io/image/v5/pkg/blobcache`.

### Study notes
- Treat this file as API shim, not behavior source.
- For actual caching logic, blob path layout, and compression substitution rules, inspect upstream `image/v5/pkg/blobcache`.
- When reviewing call sites, focus on who chooses `directory` and `compress`, since those parameters drive runtime behavior and safety.

