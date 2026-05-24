# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/internal/tarfile/reader.go

Source group: `group-027946-3399c44500b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `dest.go`
- **Purpose:** Implements tarfile-backed image destination (`private.ImageDestination`) for writing Docker `save`-style archives.
- **Important symbols/configuration:**
  - `Destination`: wraps `Writer`, repo tags, config bytes, and commit callback.
  - `NewDestination(...)`: declares capabilities/properties (only Docker schema2 manifests, decompressed layers, no foreign URLs, no signatures, no partial blob upload).
  - `PutBlobWithOptions(...)`: computes missing digest/size via `streamdigest.ComputeBlobInfo`, writes config/layer blobs, deduplicates via `tryReusingBlobLocked`.
  - `PutManifest(...)`: accepts only schema2 manifest, writes legacy metadata + manifest entry.
  - `CommitWithOptions(...)`: delegates to injected finalizer.
- **Dependencies:** `impl`/`stubs` destination scaffolding, `Writer` lock/write APIs, `manifest` schema types, `iolimits` for config size cap, `streamdigest` for blob probing.
- **Integration role:** Main write path used by copy/push flows targeting docker tar output; bridges generic image-copy pipeline to tar archive layout.
- **Risks:** disk/temp overhead for unknown blob metadata; serialized lock limits concurrency; strict schema2-only acceptance; non-transactional semantics (partial artifacts may exist before commit).
- **Study notes:** Pay attention to config handling (`options.IsConfig`) and reuse behavior; those affect correctness/perf in large multi-image exports.

## `reader.go`
- **Purpose:** Provides random-access reader over docker tar archives, including compressed input normalization.
- **Important symbols/configuration:**
  - `Reader{path, removeOnClose, Manifest}`: immutable-after-init archive descriptor.
  - `NewReaderFromFile`/`NewReaderFromStream`: auto-decompress and materialize to plain tar file (temp if needed).
  - `newReader(...)`: eagerly loads/parses `manifest.json`.
  - `ChooseManifestItem(...)`: image selection by tag, index, or single-item default.
  - `openTarComponent` + `findTarComponent`: linear scan for entries, one-level symlink follow.
- **Dependencies:** `compression.AutoDecompress`, `tmpdir.CreateBigFileTemp`, `iolimits.ReadAtMost`, `reference` parser for tag matching.
- **Integration role:** Shared archive access layer for `Source` and potentially other tarfile consumers requiring concurrent reads.
- **Risks:** full stream copy to temp file can be expensive and non-cancellable; close/read race acknowledged in comment; linear scans can become costly with many entries; limited symlink handling.
- **Study notes:** Manifest is parsed once up front to avoid synchronization later; this is intentional for multi-goroutine read patterns.

## `src.go`
- **Purpose:** Implements tarfile-backed image source (`types.ImageSource`) from docker tar archives.
- **Important symbols/configuration:**
  - `Source`: stores selection (`ref`/`sourceIndex`) and lazily initialized caches.
  - `ensureCachedDataIsPresent` (`sync.Once`): loads manifest item, config, layer map, diffIDs.
  - `prepareLayerData(...)`: validates layer count, maps diffIDs to tar paths, computes *uncompressed* layer sizes (auto-decompress when needed).
  - `GetManifest(...)`: synthesizes Docker schema2 manifest from cached config/layers.
  - `GetBlob(...)`: returns config directly or layer stream auto-decompressed so diffID-addressed reads verify correctly.
- **Dependencies:** `Reader` APIs, `manifest.Schema2Image`, `compression.AutoDecompress`, `iolimits`, `digest`.
- **Integration role:** Read side for docker tar transport in generic copy/pull logic, exposing manifest/blob interfaces expected by containers/image.
- **Risks:** generated schema2 uses diffIDs as layer digests (non-standard nuance acknowledged in comments); full tar scan for layer sizes per source; errors if archive missing referenced layers.
- **Study notes:** Core design tradeoff is “address blobs by diffID, not compressed blob digest”; many unusual decompression steps are consequences of this.

## `types.go`
- **Purpose:** Defines tarfile format constants and manifest item structure used across reader/writer/source/destination.
- **Important symbols/configuration:**
  - File constants: `manifest.json`, legacy `layer.tar`, `json`, `VERSION`, `repositories`.
  - `ManifestItem`: stable API struct with `Config`, `RepoTags`, `Layers`, optional legacy-ish `Parent`/`LayerSources`.
- **Dependencies:** OCI digest type + schema descriptor type.
- **Integration role:** Shared schema contract for in-archive metadata handling and compatibility with docker save/load expectations.
- **Risks:** `ManifestItem` is marked stable API, so field/behavior changes are compatibility-sensitive.
- **Study notes:** `Parent`/`LayerSources` are largely not meaningfully populated in current writer flow.

## `writer.go`
- **Purpose:** Builds docker `save`-formatted tar archives, including modern manifest and legacy compatibility metadata.
- **Important symbols/configuration:**
  - `Writer`: mutex-protected tar writer plus blob index, repositories map, manifest accumulation.
  - `lock/unlock`: enforce lifecycle safety (`tar == nil` means closed).
  - Blob dedupe: `tryReusingBlobLocked`, `recordBlobLocked`.
  - Legacy metadata: `writeLegacyMetadataLocked`, `ensureSingleLegacyLayerLocked` (symlinked `layer.tar`, per-layer `VERSION`/`json`, repositories map).
  - Manifest composition: `ensureManifestItemLocked`, dedup by config digest via `manifestByConfig`.
  - Finalization: `Close()` writes `manifest.json` and `repositories`, closes tar.
- **Dependencies:** tar stdlib, digest validation, `reference.NamedTagged`, internal `set`, schema2 descriptor types.
- **Integration role:** Low-level archive emission backend called by `Destination` during blob/manifest ingestion.
- **Risks:** operations are serialized under one mutex; large copies non-cancellable; strict expected-size enforcement may fail on inconsistent callers; manifest reuse keyed by config digest can surface internal mismatch errors.
- **Study notes:** `physicalLayerPath` intentionally keeps layers at tar root (not per-layer dirs) to avoid docker-load misinterpreting subdirs as incomplete images.

