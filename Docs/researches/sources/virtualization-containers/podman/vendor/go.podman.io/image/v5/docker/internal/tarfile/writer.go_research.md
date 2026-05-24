# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/internal/tarfile/writer.go

Source group: `group-035667-fe274237a524`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/internal/tarfile/dest.go`

- **Purpose**
  - Implements tar-backed image destination (`private.ImageDestination`) for writing docker-save style archives through `Writer`.
  - Accepts only Docker schema2 manifests and stores config/layers plus legacy metadata.

- **Important symbols / configuration**
  - `Destination` embeds `impl.Compat`, property/stub initializers, and holds `archive`, `repoTags`, `config`, `sysCtx`.
  - `NewDestination(...)` sets capabilities:
    - `SupportedManifestMIMETypes = DockerV2Schema2`
    - `DesiredLayerCompression = types.Decompress`
    - `HasThreadSafePutBlob = false`
    - no partial blob put, no signatures.
  - `PutBlobWithOptions(...)`
    - Computes missing `Size`/`Digest` via `streamdigest.ComputeBlobInfo`.
    - Config blobs are read with `iolimits.MaxConfigBodySize`, saved in-memory (`d.config`), written to config path.
    - Layer blobs are written to physical layer path.
    - Blob reuse handled by `archive.tryReusingBlobLocked`.
  - `PutManifest(...)`
    - Rejects manifest lists (`instanceDigest != nil`).
    - Validates manifest is schema2 + correct media type.
    - Writes legacy metadata (`writeLegacyMetadataLocked`) then ensures manifest item.
  - `CommitWithOptions(...)` delegates to injected `commitWithOptions`.

- **Dependencies**
  - Internal destination framework (`impl`, `stubs`, `private`), manifest/types APIs, `Writer` locking/reuse/write functions.
  - Digest/stream helpers (`streamdigest`, `iolimits`) and docker reference parsing.

- **Integration role**
  - Main write-side adapter between copy/push flows and `tarfile.Writer`.
  - Ensures blob/config persistence occurs before final manifest wiring and outer commit.

- **Risks**
  - Unknown-size/unknown-digest blobs are fully streamed to temp storage first (I/O + latency cost).
  - Config is buffered into memory; bounded by limit, but still memory-sensitive.
  - Long writes are not context-cancellable once copy begins.
  - Manifest support is intentionally narrow (schema2 only).

- **Study notes**
  - Trace how `commitWithOptions` is injected by transport for final archive lifecycle.
  - Compare generated metadata paths with `writer.go` (`configPath`, `physicalLayerPath`) for format assumptions.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/internal/tarfile/reader.go`

- **Purpose**
  - Provides random-access reading abstraction over docker-save tar archives, including compressed input handling.

- **Important symbols / configuration**
  - `Reader` stores archive `path`, `removeOnClose`, eagerly loaded `Manifest []ManifestItem`.
  - `NewReaderFromFile(...)`
    - If uncompressed + seekable file: uses original file path directly.
    - Else falls back to stream path with temp-file materialization.
  - `NewReaderFromStream(...)`
    - Auto-decompresses input, copies uncompressed tar into temp file.
  - `newReader(...)`
    - Eagerly reads `manifest.json` with `iolimits.MaxTarFileManifestSize`.
  - `ChooseManifestItem(ref, sourceIndex)` resolves selection by tag, index, or implicit single-image mode.
  - `openTarComponent(...)`
    - Re-opens tar file, linear scan for component, follows one symlink hop, requires regular file.
  - `findTarComponent(...)` and `readTarComponent(...)` are core helpers.

- **Dependencies**
  - `compression.AutoDecompress`, `tmpdir.CreateBigFileTemp`, `reference` parsing, `iolimits`.

- **Integration role**
  - Shared read primitive used by `Source` to fetch config/layers and derive image metadata.
  - Abstracts compressed/uncompressed input differences away from higher layers.

- **Risks**
  - Repeated linear scans can be expensive on large archives (no index/cache).
  - TODO indicates non-cancellable long copy from stream to temp file.
  - `Close()`/concurrent reads note a potential race if caller closes while reading.
  - Single-hop symlink handling is limited.

- **Study notes**
  - If performance work is needed, adding a tar-entry index in `Reader` is the obvious hotspot.
  - Validate how often `openTarComponent` is called in copy paths to estimate scan overhead impact.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/internal/tarfile/src.go`

- **Purpose**
  - Implements tar-backed image source (`types.ImageSource`) to expose image manifest/config/layers from docker-save archives.

- **Important symbols / configuration**
  - `Source` embeds compatibility/property helpers and references `Reader`.
  - Cache state initialized once via `ensureCachedDataIsPresent()` guarded by `sync.Once`.
  - `ensureCachedDataIsPresentPrivate()`
    - Chooses target manifest item.
    - Reads/parses config (`manifest.Schema2Image`), requires `RootFS`.
    - Builds `knownLayers` + sizes via `prepareLayerData`.
  - `prepareLayerData(...)`
    - Validates layer count equality (`manifest.Layers` vs `RootFS.DiffIDs`).
    - Maps `DiffID -> layerInfo{path,size}`.
    - Scans archive to resolve layer sizes; decompresses per layer when compressed to get uncompressed size.
  - `GetManifest(...)`
    - Generates schema2 manifest on demand from config digest and diffID-based layer descriptors.
    - Caches result in `generatedManifest`.
  - `GetBlob(...)`
    - Returns config bytes directly when digest matches config digest.
    - For layers, opens tar component and auto-decompresses stream before returning.
    - Uses DiffID addressing semantics (not compressed blob digest).

- **Dependencies**
  - `Reader` component access, `manifest` structs, `compression.AutoDecompress`, digest/types helpers.

- **Integration role**
  - Read-side counterpart to `Destination`; feeds generic copy pipeline from docker-save archive source.
  - Bridges docker-save manifest/config layout into schema2-compatible source behavior.

- **Risks**
  - Digest semantics are subtle: layer descriptors use DiffIDs; caller verification expectations can mismatch compressed digests.
  - `prepareLayerData` scans entire tar for sizes and may decompress contents for sizing, which is costly.
  - Manifest lists are unsupported.
  - Some FIXME markers indicate assumptions (e.g., config digest matching comment, blob addressing strategy).

- **Study notes**
  - Audit callers expecting canonical layer digest vs DiffID to avoid integrity-check confusion.
  - Consider caching layer-size/path index in `Reader` for multi-image archives.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/internal/tarfile/types.go`

- **Purpose**
  - Defines shared constants and archive manifest structures for docker tarfile format handling.

- **Important symbols / configuration**
  - File constants:
    - `manifest.json`, legacy `layer.tar`, `json`, `VERSION`, `repositories`.
  - `ManifestItem` (stable API type) fields:
    - `Config`, `RepoTags`, `Layers`
    - optional legacy-related `Parent`, `LayerSources`.
  - `imageID` internal alias type.

- **Dependencies**
  - Uses `digest.Digest` and `manifest.Schema2Descriptor` in `LayerSources`.

- **Integration role**
  - Schema contract consumed by `Reader`, `Source`, and `Writer` for manifest serialization/deserialization.

- **Risks**
  - Marked stable API visibility means field changes can be compatibility-sensitive.
  - Legacy fields may be underused but still must remain coherent for external consumers.

- **Study notes**
  - Track which fields are actually produced by `Writer` (`Parent`/`LayerSources` mostly not meaningful) vs merely tolerated on read paths.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/internal/tarfile/writer.go`

- **Purpose**
  - Core tar archive builder for docker-save format, including modern manifest metadata and legacy docker-load compatibility files.

- **Important symbols / configuration**
  - `Writer` state under mutex:
    - tar stream handle, known blobs, repositories map, legacy layer set, manifest entries, config->manifest index.
  - Lifecycle:
    - `NewWriter(...)` initializes tar writer/state.
    - `Close()` writes `manifest.json`, `repositories`, closes tar, marks writer closed.
  - Blob handling:
    - `tryReusingBlobLocked`, `recordBlobLocked`.
  - Legacy metadata path:
    - `writeLegacyMetadataLocked(...)` computes chain IDs/layer IDs, writes per-layer legacy files/symlink, updates `repositories`.
    - `ensureSingleLegacyLayerLocked(...)` emits symlink + `VERSION` + legacy config json once per legacy layer ID.
  - Manifest wiring:
    - `ensureManifestItemLocked(...)` builds/reuses `ManifestItem` by config digest; dedupes repo tags.
    - `checkManifestItemsMatch(...)` guards against config digest collision with differing layer graph.
  - Path helpers:
    - `configPath(digest) => <encoded>.json`
    - `physicalLayerPath(digest) => <encoded>.tar` (root-level, avoids docker-load directory pitfalls).
  - Tar emission:
    - `sendSymlinkLocked`, `sendBytesLocked`, `sendFileLocked` with explicit size verification.

- **Dependencies**
  - Uses `manifest`, `reference`, internal `set`, `private.ReusedBlob`, digest/logrus/tar primitives.

- **Integration role**
  - Serialization backend used by `Destination`; enforces archive consistency, dedup, and compatibility metadata generation.

- **Risks**
  - Entire mutable state serialized by one mutex; safe but can throttle throughput.
  - `sendFileLocked` copies full streams without context cancellation support.
  - Size mismatch is fatal at write time; upstream size estimation must be correct.
  - Legacy metadata generation is complex; subtle differences vs Docker internals are acknowledged in comments.

- **Study notes**
  - Validate assumptions around config-digest uniqueness and `manifestByConfig` reuse behavior.
  - Legacy path is compatibility-critical; regression tests should cover docker-load consumers and duplicate layer/diffID cases.

