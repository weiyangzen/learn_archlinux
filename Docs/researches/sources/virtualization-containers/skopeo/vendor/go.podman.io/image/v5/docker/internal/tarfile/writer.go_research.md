# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/internal/tarfile/writer.go

Source group: `group-037477-9e52b6546961`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `dest.go`
**Purpose**
- Implements tarfile image destination (`private.ImageDestination`) that writes config/layers/manifest entries into a Docker `save`-style tar via `Writer`.

**Important symbols / config**
- `Destination` embeds compat/property/stub helpers (`impl.Compat`, `PropertyMethods`, `NoPutBlobPartial`, `NoSignatures`).
- `NewDestination(...)` restricts supported manifest to `manifest.DockerV2Schema2MediaType`, sets `DesiredLayerCompression=types.Decompress`, disables foreign URLs, and marks `HasThreadSafePutBlob=false`.
- `PutBlobWithOptions(...)`:
  - Computes missing digest/size via `streamdigest.ComputeBlobInfo` (temporary stream copy).
  - Deduplicates via `archive.tryReusingBlobLocked`.
  - Config blobs are bounded by `iolimits.MaxConfigBodySize`, cached in `d.config`, and written as config path.
  - Layer blobs written via `physicalLayerPath`.
- `PutManifest(...)` only accepts schema2 single-image manifests and rejects manifest lists (`instanceDigest != nil`).
- `CommitWithOptions(...)` delegates to injected `commitWithOptions`.

**Dependencies**
- Internal image plumbing: `internal/imagedestination/*`, `internal/private`, `streamdigest`, `iolimits`.
- Manifest/reference/digest libs: `manifest`, `docker/reference`, `go-digest`.
- Tar writing backend: local `Writer`.

**Integration role**
- Producer-side bridge from generic copy/push flows to tar archive layout/state tracked by `Writer` (blob reuse, legacy metadata, manifest item registration).

**Risks**
- Unknown-size/unknown-digest blobs force disk buffering.
- Copy/write paths are not context-cancellable.
- Must receive config blob before `PutManifest` for complete legacy metadata (`d.config` usage).
- No signatures/manifest list support.

**Study notes**
- Thread-safety is effectively serialized by `Writer.lock`; property advertises non-thread-safe put for performance tradeoff.
- Blob identity in this path assumes already-decompressed/expected digest semantics from caller-side conversion pipeline.

---

### `reader.go`
**Purpose**
- Random-access reader for Docker `save` tar archives, including compressed input normalization and manifest loading.

**Important symbols / config**
- `Reader{path, removeOnClose, Manifest}`; `Manifest` loaded eagerly in `newReader`.
- `NewReaderFromFile(...)`:
  - Uses direct file path when seekable and uncompressed.
  - Falls back to stream path otherwise.
- `NewReaderFromStream(...)`:
  - Auto-decompresses input, copies plain tar to temp file (`tmpdir.CreateBigFileTemp`), then opens via `newReader`.
- `ChooseManifestItem(ref, sourceIndex)` selects image by tag or index with validation.
- `openTarComponent(...)` scans tar linearly, supports one-level symlink resolution, returns `ReadCloser` that owns backing file.
- `readTarComponent(...)` uses `iolimits.ReadAtMost` bounds.

**Dependencies**
- Tar/OS/path stdlib; `compression.AutoDecompress`; `tmpdir`; `iolimits`; `docker/reference`.

**Integration role**
- Shared archive access layer for `Source`; enables concurrent component reads by reopening/scanning file per request.

**Risks**
- Linear scan per component can be costly for large archives.
- `Close()` vs `openTarComponent()` has acknowledged race on `r.path` check.
- Stream import copies full archive to disk (space/time heavy).
- TODO: long copies are not context-cancellable.

**Study notes**
- Eager manifest parse simplifies later concurrent use.
- Symlink handling intentionally limited to one hop to avoid loops.

---

### `src.go`
**Purpose**
- Implements tarfile image source (`types.ImageSource`) over `Reader`, reconstructing schema2 manifest/blob access for one selected image.

**Important symbols / config**
- `Source` caches selected manifest/config/layer map via `ensureCachedDataIsPresent()` guarded by `sync.Once`.
- `prepareLayerData(...)`:
  - Validates manifest layer count vs config `RootFS.DiffIDs`.
  - Maps DiffID -> tar path and determines uncompressed layer sizes by scanning tar and auto-decompressing candidate entries.
- `GetManifest(...)` synthesizes schema2 manifest:
  - Config descriptor digest from `configBytes`.
  - Layer descriptors use DiffIDs as `Digest` and uncompressed sizes.
- `GetBlob(...)`:
  - Returns config bytes directly if digest matches config digest.
  - For layers, opens tar component and auto-decompresses before returning stream; size from precomputed uncompressed size.

**Dependencies**
- `Reader`; manifest structs; `compression.AutoDecompress`; `iolimits`; image-source impl/stubs; digest/reference/types.

**Integration role**
- Consumer-side adapter allowing generic copy logic to pull config/layers/manifest from docker-save tar images.

**Risks**
- Digest semantics are unusual: manifest layer digests are DiffIDs (uncompressed digest), not original compressed blob digests.
- Full tar scan for layer size discovery per source image can be expensive.
- No manifest list support.
- Missing layer entries cause hard failure.

**Study notes**
- Code comments explicitly document DiffID-vs-digest compromise and why on-the-fly decompression is required for correctness with verification paths.
- Cache is all-or-nothing; first load error is sticky (`cacheDataResult`).

---

### `types.go`
**Purpose**
- Defines shared tarfile format constants and manifest item structure.

**Important symbols / config**
- Constants: `manifest.json`, legacy filenames (`layer.tar`, `json`, `VERSION`, `repositories`).
- `ManifestItem` fields:
  - `Config`, `RepoTags`, `Layers` (primary modern fields).
  - Optional legacy/compat fields: `Parent`, `LayerSources`.
- `imageID` local alias type.

**Dependencies**
- `go-digest`, `manifest.Schema2Descriptor`.

**Integration role**
- Shared contract between reader/writer/source for archive metadata shape.

**Risks**
- Public/stable API note on `ManifestItem` means compatibility constraints for field changes.

**Study notes**
- Legacy constants are actively used by writer for docker-load compatibility metadata.

---

### `writer.go`
**Purpose**
- Core tar archive writer for Docker `save` format; stores blobs, emits modern `manifest.json`, and legacy per-layer metadata/repositories.

**Important symbols / config**
- `Writer` mutable state under `mutex`: tar stream, blob map, legacy layer set, manifest slice, config->manifest index.
- `lock/unlock` enforce closed-state checks (`w.tar == nil`).
- Blob handling:
  - `tryReusingBlobLocked`, `recordBlobLocked`.
- Legacy compatibility:
  - `writeLegacyMetadataLocked(...)` computes chain IDs, generates per-layer legacy config/`VERSION`, symlinked `layer.tar`, and updates `repositories`.
  - `ensureSingleLegacyLayerLocked(...)` deduplicates legacy layer entries.
- Manifest handling:
  - `ensureManifestItemLocked(...)` creates/reuses `ManifestItem` keyed by config digest.
  - `checkManifestItemsMatch(...)` guards inconsistent reuse.
- Path policies:
  - `configPath(digest) => <encoded>.json`
  - `physicalLayerPath(digest) => <encoded>.tar` (root-level, avoids docker-load directory misinterpretation).
- Finalization:
  - `Close()` writes `manifest.json` and `repositories`, closes tar writer.

**Dependencies**
- Stdlib tar/json/io/path/filepath/sync/time.
- `go-digest`, `docker/reference`, internal `set`, `private`, `manifest`, `types`, `logrus`.

**Integration role**
- Shared backend used by destination (`dest.go`) to serialize image data and metadata safely across multi-image writes.

**Risks**
- Long `io.Copy` operations not cancellable.
- Size mismatch on write is fatal.
- Assumes caller-held lock discipline for all `*Locked` methods.
- Manifest reuse keyed by config digest can fail if same config digest is paired with different layer paths (treated as internal error).

**Study notes**
- Code deliberately balances modern schema2 output with legacy docker-load expectations.
- Tag formatting intentionally includes host-qualified names for compatibility nuances documented in comments.

