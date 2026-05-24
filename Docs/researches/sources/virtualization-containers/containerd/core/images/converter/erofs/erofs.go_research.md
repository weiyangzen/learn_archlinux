# Research: sources/virtualization-containers/containerd/core/images/converter/erofs/erofs.go

Source group: `group-028378-d9162e1fd9c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/core/images/converter/erofs/erofs.go`

**Purpose**
- Implements containerd image-layer conversion into EROFS blobs and manifest/config metadata updates needed to advertise EROFS support.
- Exposes a layer-level converter (`LayerConvertFunc`) and a manifest-level post-processor (`UpdateManifestPlatform`).

**Important symbols / configuration**
- `ConvertOpt`, `convertOptions`: option pattern for conversion behavior.
- `WithCompressors(string)`: sets mkfs compressor string (translated to `-z...` args).
- `WithMkfsOptions([]string)`: passes extra mkfs arguments.
- `WithBlobCompression(string)`: currently special-cases `"zstd"` for outer blob compression.
- `LayerConvertFunc(opts...) converter.ConvertFunc`:
  - Skips non-layer, non-distributable, and already-EROFS layers.
  - Ensures input is uncompressed tar (`uncompress.LayerConvertFunc` when needed).
  - Builds mkfs args (`AddDefaultMkfsOpts`, optional `-z...` and `-C 65536`).
  - Converts tar stream to temp EROFS file via `erofsutils.ConvertTarErofs`.
  - Writes converted blob to content store, optionally zstd-compressed.
  - Sets `containerd.io/uncompressed` label and returns updated layer descriptor.
- `UpdateManifestPlatform(...)`:
  - Only acts on manifests.
  - Resolves platform from original descriptor or config.
  - Ensures `"erofs"` appears in `os.features` (platform and config JSON).
  - Rewrites config descriptor + manifest descriptor and updates GC reference labels.

**Dependencies**
- containerd core: `content`, `images`, `converter`, `uncompress`, `labels`.
- EROFS internals: `internal/erofsutils`.
- Compression: `pkg/archive/compression` (zstd stream path).
- OCI/types: `ocispec`, `go-digest`, `platforms`.
- Utility: `uuid` for deterministic conversion ID; `errdefs` for idempotent commit handling.

**Integration role**
- Fits into image-conversion pipelines where each layer may be transformed, then manifest/config are rewritten to keep OCI metadata coherent.
- Descriptor/label handling aligns with containerd content-store GC semantics (`containerd.io/gc.ref.content.config` update).

**Risks / edge cases**
- Temp-file workflow can be heavy for large layers (disk pressure, slower than pure streaming).
- `blobCompression` accepts arbitrary strings but only `"zstd"` changes behavior; other values silently fall back.
- Copies labels from original blob info; may propagate labels not intended for converted content.
- `errdefs.IsAlreadyExists` commit path tolerates races, but label updates may not apply if blob already exists.
- Deterministic UUID seed uses original digest, so repeated conversions are stable but tied to source digest identity.

**Study notes**
- Verify `erofsutils.AddDefaultMkfsOpts` and `ConvertTarErofs` for exact mkfs command line and reproducibility guarantees.
- Check downstream consumers for media type expectations: `images.MediaTypeErofsLayer` vs `...+zstd`.
- Confirm how `converter.DualConfig["os.features"]` is consumed across Docker/OCI config schemas.

