# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/archive/reference.go

Source group: `group-033143-234d671203b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/archive/exporter.go`

**Purpose**
- Implements OCI/Docker archive export from containerd content, producing a tar with `oci-layout`, `index.json`, blob files, and optionally Docker `manifest.json`.
- Supports exporting explicit manifests/images, platform selection, referrer inclusion, blob filtering, and missing-content tolerance.

**Important symbols/configuration**
- `exportOptions`: core behavior knobs (`platform`, `allPlatforms`, `skipDockerManifest`, `blobRecordOptions`, `referrers`).
- Export options: `WithPlatform`, `WithAllPlatforms`, `WithSkipDockerManifest`, `WithImage(s)`, `WithManifest`, `WithBlobFilter`, `WithSkipNonDistributableBlobs`, `WithReferrersProvider`, `WithSkipMissing`.
- `Export(...)`: main orchestration.
- `getRecords(...)`: graph walk via `images.Walk`, gathers tar records for descriptor trees.
- `filterReferrers(...)`: keeps referrer descriptors not already in normal manifest tree.
- `blobRecord(...)`: emits blob tar entry and verifies digest while copying.
- `writeTar(...)`: sorts entries, de-duplicates by path, writes deterministic tar-like layout.

**Dependencies**
- containerd: `content`, `images`, `labels`, `errdefs`, `platforms`, logging.
- OCI types: `ocispec`/`ocispecs`.
- Go stdlib: `tar`, `json`, `sort`, `slices`, `io`, `path`, `strings`.

**Integration role**
- Outbound path for image transport/backup/distribution.
- Bridges OCI-native archive format with Docker compatibility via optional `manifest.json`.
- Uses `reference.go` helpers (`ociReferenceName`, `familiarizeReference`) indirectly for tag/annotation behavior.

**Risks / edge cases**
- `WithSkipMissing` can export manifests without descendants, yielding partially usable archives by design.
- `writeTar` de-duplicates by filename; conflicting records silently keep first sorted winner.
- Digest verification happens during blob copy; corrupted store content fails late in export.
- Referrer inclusion depends on provider behavior; missing/NotFound referrers are tolerated.
- Sorting uses platform comparator when multiple manifests match; caller comparator quality affects selection.

**Study notes**
- Good entry point: trace `Export` branches for manifest vs index descriptors.
- Pay attention to annotation flow: image name + OCI ref-name + copied distribution source labels.
- Understand archive composition order: collect records first, then deterministic sorted write.


## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/archive/importer.go`

**Purpose**
- Imports image tar bundles into containerd content store.
- Detects and prefers OCI layout when present; otherwise converts Docker `manifest.json` bundles into OCI index + manifests.

**Important symbols/configuration**
- `importOpts` + `WithImportCompression`: optionally gzip-compress uncompressed layers during Docker-format import.
- `ImportIndex(...)`: main untar + ingest + format detection + OCI index production.
- `onUntarJSON`, `onUntarBlob`: bounded JSON decode and blob ingestion.
- `resolveLayers(...)`: maps layer file entries to existing/compressed blobs, sets Docker layer media types.
- `compressBlob(...)`: writes compressed blob with `labels.LabelUncompressed` linkage.
- `writeManifest(...)`: marshals and stores manifest/index blob, returns descriptor.
- `detectLayerMediaType(...)`: header-based compression sniffing with empty-layer handling.

**Dependencies**
- containerd: `content`, `images`, compression pkg, labels, platform helpers, errdefs/logging.
- OCI spec types + digest.
- Tar/JSON/path/io stdlib.

**Integration role**
- Inbound image load path (`docker save`/OCI tar style) into content-addressed store.
- Normalizes Docker refs to canonical names for OCI annotations (`images.AnnotationImageName`, `ocispec.AnnotationRefName`).
- Produces OCI index descriptor that upstream image services can register/use.

**Risks / edge cases**
- JSON read capped at `20 MiB`; oversized metadata fails import.
- OCI layout version mismatch hard-fails.
- Docker path relies on `manifest.json`; missing file yields “unrecognized image format”.
- Symlink layers require target presence in blob map.
- Compression detection is heuristic from header bytes; unusual encodings may map to gzip default bucket.
- Windows fallback sets `OSVersion` from host defaults if absent, which is pragmatic but environment-sensitive.

**Study notes**
- Follow decision split: OCI (`oci-layout` + `index.json`) vs Docker (`manifest.json`).
- `resolveLayers` is key for dedup/reuse: tries existing compressed blobs before recompressing.
- Track how descriptor annotations are attached per `RepoTags` entry (descriptor duplication per tag).


## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/archive/reference.go`

**Purpose**
- Provides reference translation/normalization helpers for archive import/export naming semantics.

**Important symbols/configuration**
- `FilterRefPrefix(image)`: accepts refs only within prefix; tag-only refs are expanded.
- `AddRefPrefix(image)`: expands tag-only refs, leaves full refs unchanged.
- `refTranslator(...)`, `isImagePrefix(...)`: core prefix logic.
- `normalizeReference(...)`: canonical Docker ref normalization via distribution parser.
- `familiarizeReference(...)`: converts to familiar Docker string form with default tag behavior.
- `ociReferenceName(...)`: derives OCI ref-name annotation (tag/object component).
- `DigestTranslator(prefix)`: creates `name@digest` reference string builder.

**Dependencies**
- `github.com/distribution/reference` for Docker-style parsing and familiarity rules.
- containerd `reference` parser for OCI annotation extraction.
- OCI digest package.

**Integration role**
- Shared utility layer used by importer/exporter to attach consistent annotations and repo tag formatting across OCI/Docker compatibility paths.

**Risks / edge cases**
- Prefix checks are syntax-based (`/:@` presence) and may reject/accept unexpected custom strings.
- Normalization/parsing failures are hard errors in import/export flows that call these helpers.
- `ociReferenceName` falls back to raw input when parse fails, potentially preserving non-standard names.

**Study notes**
- Distinguish three name forms: full canonical name, familiar Docker display name, OCI ref-name (object/tag-like component).
- This file is small but behavior-critical for tag correctness and cross-tool compatibility.

