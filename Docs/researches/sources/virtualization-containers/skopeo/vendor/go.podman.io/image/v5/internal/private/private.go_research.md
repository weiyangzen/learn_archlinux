# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/private/private.go

Source group: `group-037494-b2a8db0ba43b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/internal/private/private.go`

**Purpose**
Defines Podman image-library internal extension contracts around source/destination image operations that go beyond public `types.*` interfaces: partial blob transfer, richer blob reuse semantics, signature formats, commit metadata, and internal error signaling.

**Important symbols / configuration**
- `ImageSourceInternalOnly`, `ImageDestinationInternalOnly`: core internal-only method sets layered on `types.ImageSource` / `types.ImageDestination`.
- `BlobChunkAccessor` + `ImageSourceChunk`: experimental chunked/discontiguous blob reads (`GetBlobAt`) with strict ordering/non-overlap rules.
- `PutBlobWithOptions`, `PutBlobPartial`, `TryReusingBlobWithOptions`, `CommitWithOptions`: richer write/reuse/commit APIs carrying cache, layer identity, compression, source-ref, and timestamp metadata.
- `PutBlobOptions`, `PutBlobPartialOptions`, `TryReusingBlobOptions`, `CommitOptions`: option structs that encode internal behavior knobs; comments explicitly require internal callers to populate newer fields while preserving compatibility for older/public transports.
- `UploadedBlob`, `ReusedBlob`: transport-returned blob metadata; `ReusedBlob` additionally captures compression transforms/annotations and TOC-match info.
- `UnparsedImage` extension adds cached signature retrieval (`UntrustedSignatures`).
- `ErrFallbackToOrdinaryLayerDownload` + constructor: typed fallback signal for `PutBlobPartial` failure paths.
- `BadPartialRequestError`: explicit invalid partial-request error type for `GetBlobAt`.

**Dependencies**
- Standard: `context`, `io`, `time`.
- OCI/OpenContainers: `github.com/opencontainers/go-digest`, `image-spec/specs-go/v1`.
- Podman internal/public packages: `types`, `signature`, `blobinfocache`, `docker/reference`, compression algorithm types.

**Integration role**
Acts as a compatibility and capability boundary between generic image-copy logic and transport implementations. It lets higher-level copy/reuse pipelines negotiate advanced features (partial fetch/upload, signature handling, compression-aware reuse, manifest/top-level provenance at commit) while still interoperating with transports that only satisfy public `types` contracts.

**Risks / pitfalls**
- Contract-heavy behavior: many correctness rules are comment-enforced (stream verification semantics, fallback-only-on-specific-error, chunk ordering/consumption), so implementation drift is possible.
- Compatibility complexity: internal callers “must fill” newer option fields, but transports may ignore/zero them under compat wrappers; easy source of subtle behavior mismatches.
- Partial-transfer APIs are marked experimental and may change without major-version bump.
- `PutBlobWithOptions` requires cleanup on any stream error; failing this can leak/corrupt destination state.
- `CommitWithOptions` explicitly lacks transaction guarantees; callers must not assume atomic visibility/rollback.

**Study notes**
- Treat this file as the authoritative semantic contract document for advanced transport behavior in `go.podman.io/image`.
- Cross-read transport implementations and compat helpers (notably `internal/imagedestination/impl.*`) to see which option fields are actually honored.
- For debugging reuse/copy issues, inspect where `ErrFallbackToOrdinaryLayerDownload` is produced/checked and how compression/TOC fields in `TryReusingBlobOptions` map to reuse decisions.

