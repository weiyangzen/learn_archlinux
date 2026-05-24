# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/private/private.go

Source group: `group-035684-ce68755290ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/internal/private/private.go`

### Purpose
Defines **internal extension contracts** around `types.ImageSource`, `types.ImageDestination`, and `types.UnparsedImage` for Podman image copy/storage flows. It centralizes richer behaviors not exposed in public `types` interfaces: partial blob transfer, signature format handling, blob reuse metadata, commit options, and chunked blob reads.

### Important symbols / configuration
- `ImageSourceInternalOnly` / `ImageDestinationInternalOnly`: core internal API surface.
- `SupportsGetBlobAt` + `BlobChunkAccessor.GetBlobAt`: capability-gated random/chunked blob retrieval.
- `SupportsPutBlobPartial` + `PutBlobPartial`: capability-gated partial upload/reconstruction path.
- `PutBlobWithOptions`, `TryReusingBlobWithOptions`, `PutSignaturesWithFormat`, `CommitWithOptions`: richer variants with explicit options and lifecycle semantics.
- `PutBlobOptions`, `PutBlobPartialOptions`, `TryReusingBlobOptions`, `CommitOptions`: option structs carrying cache, layer identity, compression constraints, manifest format hints, TOC digest matching, timestamp, resolved reference reporting.
- `UploadedBlob` / `ReusedBlob`: transport-returned blob metadata; `ReusedBlob` includes compression transformation and annotations.
- `ImageSourceChunk`: offset/length chunk descriptor (`math.MaxUint64` sentinel for “to EOF” on final chunk).
- `BadPartialRequestError`: invalid chunk request signal.
- `ErrFallbackToOrdinaryLayerDownload` + constructor: typed/semantic fallback signal for `PutBlobPartial` callers.

### Dependencies
- OCI/image primitives: `github.com/opencontainers/go-digest`, `imgspecv1.Image`.
- Podman image internals: `reference`, `blobinfocache`, `signature`, `compression/types`, public `types`.
- Standard libs: `context`, `io`, `time`.

### Integration role
Acts as the **internal compatibility and behavior contract** between generic copy logic and transport implementations.  
Notable integration rules:
- Internal callers must populate newer option fields but tolerate transports that ignore them (compat bridge with older/public transports).
- Capability checks (`Supports*`) gate optional advanced paths.
- Signature APIs support per-instance digest for manifest-list cases.
- Commit path allows transport-specific “resolved reference” reporting and optional timestamp normalization.

### Risks / sharp edges
- `CommitWithOptions` explicitly has **no transactional guarantee** (visibility/removal of uploaded data can vary).
- `PutBlobWithOptions` requires strict stream-integrity behavior: failures during read must fail and clean partial data.
- `PutBlobPartial` fallback is allowed **only** when error is `ErrFallbackToOrdinaryLayerDownload`; other errors are hard failures.
- `GetBlobAt` has strict chunk preconditions (sorted, non-overlapping, sequential read consumption), easy to misuse.
- Compression/reuse metadata in `ReusedBlob` must be accurate; wrong values can corrupt manifest/layer semantics.
- Option fields like `EmptyLayer`, `LayerIndex`, `RequiredCompression`, `TOCDigest` are subtle and transport-dependent.

### Study notes
- Treat this file as a **specification doc encoded as interfaces/comments**; many critical semantics are in comments, not implementations.
- For deeper understanding, trace implementers of:
  - `PutBlobPartial` and handling of `ErrFallbackToOrdinaryLayerDownload`
  - `TryReusingBlobWithOptions` compression/TOC matching behavior
  - compat layer mentioned in comments (`internal/imagedestination/impl.Compat`, helpers) to see zero-value field handling.

