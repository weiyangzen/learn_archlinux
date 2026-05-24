# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/private/private.go

Source group: `group-027963-3967f465bc64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/internal/private/private.go`

### Purpose
Defines Podman image-library internal contracts that extend public `types.*` interfaces for image copy/push/pull internals.  
This file is primarily an API boundary: richer source/destination capabilities, blob reuse/partial transfer semantics, signature handling, and commit metadata.

### Important symbols and configuration
- `ImageSourceInternalOnly` / `ImageDestinationInternalOnly`: internal-only methods layered on top of public transport interfaces.
- `ImageSource`, `ImageDestination`: composed interfaces (`types.*` + internal extensions).
- Partial blob I/O:
  - `BlobChunkAccessor.GetBlobAt(...)`
  - `ImageSourceChunk` (offset/length; supports `math.MaxUint64` “to EOF” behavior)
  - `SupportsGetBlobAt`, `SupportsPutBlobPartial`, `PutBlobPartial`
- Blob upload/reuse option structs:
  - `PutBlobOptions`, `PutBlobPartialOptions`, `TryReusingBlobOptions`
  - Internal fields carry layer semantics (`EmptyLayer`, `LayerIndex`), compression constraints, source reference, manifest-format hints, TOC digest lookup.
- Result structs:
  - `UploadedBlob` (digest, size)
  - `ReusedBlob` (digest/size + compression operation/algorithm/annotations + TOC match flag)
- Signatures:
  - `GetSignaturesWithFormat`, `PutSignaturesWithFormat`
  - `UnparsedImage.UntrustedSignatures(...)` cached accessor
- Commit metadata:
  - `CommitOptions` (`UnparsedToplevel`, `ReportResolvedReference`, optional fixed `Timestamp`)
- Error types:
  - `BadPartialRequestError` for invalid chunk requests
  - `ErrFallbackToOrdinaryLayerDownload` explicit/typed signal that fallback is allowed

### Dependencies
- Core Go: `context`, `io`, `time`
- OCI/image ecosystem:
  - `github.com/opencontainers/go-digest`
  - `github.com/opencontainers/image-spec/specs-go/v1`
- Podman internals/public types:
  - `go.podman.io/image/v5/types`
  - `internal/blobinfocache`
  - `internal/signature`
  - `docker/reference`
  - `pkg/compression/types`

### Integration role
- Used by internal copy pipelines and transport implementations to negotiate advanced capabilities not exposed in stable public interfaces.
- Provides compatibility guidance: internal callers must populate new option fields, while transports must tolerate zero-values when called through compatibility shims.
- Encodes behavioral contracts (ordering/consumption of chunk readers, cleanup on upload failure, when fallback is legal, signature timing relative to manifest write).

### Risks and edge cases
- Contract strictness:
  - `PutBlobWithOptions` requires full-stream verification and cleanup on any read error; noncompliant transports risk corrupted/incomplete visible blobs.
- Fallback safety:
  - Caller must only fall back on `ErrFallbackToOrdinaryLayerDownload`; broader fallback can mask real failures.
- Chunk API misuse:
  - Requires sorted, non-overlapping ranges and sequential reader consumption; violations can deadlock or return invalid data.
- Compression metadata drift:
  - `ReusedBlob` compression fields/annotations must match actual reused variant; mismatch can break downstream manifest correctness.
- Internal/public semantic mismatch:
  - New internal fields may be ignored by legacy/public paths, so behavior depends on transport/shim correctness.

### Study notes
- Read alongside transport implementations and compatibility helpers (notably `internal/imagedestination/impl` and `impl.helpers.go`) to see how options are enforced.
- Trace call flow where `PutBlobPartial` is attempted and fallback decision is made.
- Verify how `CommitOptions.Timestamp` is honored per transport (explicitly documented as unsupported by many).
- Pay attention to signature lifecycle: signatures must be written after manifest because they can reference manifest contents.

