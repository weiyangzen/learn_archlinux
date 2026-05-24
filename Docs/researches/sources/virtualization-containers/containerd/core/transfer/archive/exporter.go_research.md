# Research: sources/virtualization-containers/containerd/core/transfer/archive/exporter.go

Source group: `group-028421-13a905c49341`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/core/transfer/archive/exporter.go`

**Purpose**
- Implements archive-based image export as a transfer stream endpoint.
- Bridges in-process archive export (`core/images/archive.Export`) with transfer RPC stream plumbing (`core/transfer/streaming` + protobuf/typeurl payloads).

**Important symbols / configuration**
- `init()`: registers transfer type mappings:
  - `transfertypes.ImageExportStream` -> `ImageExportStream`
  - `transfertypes.ImageImportStream` -> `ImageImportStream` (registration colocated here).
- Option API:
  - `ExportOpt`, `WithPlatform`, `WithAllPlatforms`, `WithSkipCompatibilityManifest`, `WithSkipNonDistributableBlobs`.
- Core type: `ImageExportStream` fields:
  - transport: `stream io.WriteCloser`, `mediaType string`
  - behavior flags: `platforms`, `allPlatforms`, `skipCompatibilityManifest`, `skipNonDistributable`.
- `Export(...)` builds `archive.ExportOpt`:
  - always `WithImages(imgs)`
  - platform selection defaults to `platforms.DefaultStrict()` unless explicit platforms provided
  - optional all-platform, Docker manifest skip, nondistributable-blob skip.
- Serialization boundary:
  - `MarshalAny`: creates stream ID, opens stream, goroutine copies received bytes into local writer, marshals transfer config.
  - `UnmarshalAny`: resolves remote stream and maps protobuf config back into local fields.

**Dependencies**
- Containerd internals: `content.Store`, `images.Image`, `core/images/archive`, `core/streaming`, transfer plugin registry.
- Platform/types conversion: OCI `v1.Platform`, `platforms.Ordered`, `types.OCIPlatformFromProto`.
- Transport encoding: `typeurl`, transfer API protobuf structs, `tstreaming` helpers.
- Logging: `containerd/log`.

**Integration role**
- Acts as the export-side adapter used by transfer framework to move image archives across process/service boundaries while preserving export options.
- Provides both direct-stream usage (`ExportStream`) and store-backed export (`Export`), enabling flexible caller paths.

**Risks / edge cases**
- `MarshalAny` copy goroutine logs errors but cannot propagate them to caller; failures may be partially silent to control plane.
- Always closes `iis.stream` at goroutine end; callers must expect ownership transfer and close semantics.
- Context cancellation during `io.Copy`/stream receive can truncate output.
- Defaulting to `platforms.DefaultStrict()` may surprise callers expecting multi-platform export unless `WithAllPlatforms` is set.
- Registration of import/export in one file can hide coupling and make refactors brittle.

**Study notes**
- Trace `archive.Export` and `archive.ExportOpt` implementations for exact manifest/blob filtering behavior.
- Verify transfer runtime lifecycle for stream IDs (`GenerateID`, `Create`, `Get`) to understand retry/failure semantics.
- Compare behavior with `ctr images export` flags for parity.

---

## `sources/virtualization-containers/containerd/core/transfer/archive/importer.go`

**Purpose**
- Implements archive-based image import as a transfer stream endpoint.
- Accepts tar(-like) stream input, optional decompression/compression behavior, and imports index into content store.

**Important symbols / configuration**
- Option API:
  - `ImportOpt`, `WithForceCompression`.
- Core type: `ImageImportStream` fields:
  - `stream io.Reader`, `mediaType string`, `forceCompress bool`.
- `Import(...)` behavior:
  - enables `archive.WithImportCompression()` when `forceCompress` is true.
  - if `mediaType == ""`, auto-detect/decompress via `compression.DecompressStream`.
  - imports via `archive.ImportIndex`.
- Serialization boundary:
  - `MarshalAny`: creates stream, sends reader bytes with `tstreaming.SendStream`, marshals transfer config.
  - `UnmarshalAny`: fetches stream by ID and restores fields from protobuf payload.

**Dependencies**
- Containerd internals: `content.Store`, `core/images/archive`, `core/streaming`, transfer streaming helpers.
- OCI descriptor return type: `ocispec.Descriptor`.
- Compression autodetect: `pkg/archive/compression`.
- Transport encoding/logging: `typeurl`, transfer API protobufs, `containerd/log`.

**Integration role**
- Import-side adapter in transfer subsystem for receiving image tar streams and materializing OCI index/content into a store.
- Complements exporter by using the same stream-ID + typeurl transport contract.

**Risks / edge cases**
- `tstreaming.SendStream` call result is not checked here; error propagation depends on helper internals.
- `mediaType == ""` controls decompression path; incorrect/non-empty media type may bypass needed decompression.
- `forceCompress` can change content handling and may affect digest/layout expectations downstream.
- `UnmarshalAny` stream lookup failure only debug-logs before returning error; observability may be limited in some log levels.

**Study notes**
- Inspect `archive.ImportIndex` and `WithImportCompression` to understand recompression semantics and digest impact.
- Confirm `SendStream` blocking/error behavior to assess backpressure and cancellation handling.
- Map accepted media types and caller conventions for when `mediaType` should be empty vs explicit.

