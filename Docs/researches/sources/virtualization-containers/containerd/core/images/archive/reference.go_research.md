# Research: sources/virtualization-containers/containerd/core/images/archive/reference.go

Source group: `group-028376-d323d22939be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/images/archive/exporter.go`

- Purpose: Builds OCI-layout tar exports from image descriptors, with optional Docker `manifest.json` compatibility output.
- Important symbols/configuration:
  - `Export(...)`: main pipeline; applies `ExportOpt`s, resolves manifests/indexes, emits tar records.
  - `exportOptions`: controls platform filtering, all-platform export, Docker manifest generation, blob filtering, referrers inclusion, skip-missing behavior.
  - Option funcs: `WithPlatform`, `WithAllPlatforms`, `WithSkipDockerManifest`, `WithImage(s)`, `WithManifest`, `WithSkipNonDistributableBlobs`, `WithSkipMissing`, `WithReferrersProvider`.
  - `getRecords(...)`: DAG walk via `images.Walk`; emits `blobRecord`s and optionally appends referrers.
  - `writeTar(...)`: sorts by path and deduplicates duplicate headers by filename.
- Dependencies:
  - containerd content/images APIs (`content.*`, `images.*`) for descriptor walking and blob IO.
  - OCI image spec types for layout/index/manifest shape.
  - `platforms.MatchComparer` for index manifest selection/sorting.
- Integration role:
  - Produces portable image archives for transfer/backup/import.
  - Bridges OCI-native and Docker-compatible consumers by optionally writing `manifest.json`.
  - Preserves source-distribution labels and can attach subject-linked referrers.
- Risks:
  - `copySourceLabels` failure logs warning and skips that manifest descriptor from output path (possible silent partial export).
  - `WithSkipMissing` can intentionally produce partial trees (manifest kept, descendants dropped), which may surprise downstream tools.
  - `manifestsRecord` iterates a map; `manifest.json` entry order may be non-deterministic across runs.
  - Dedup-by-path in `writeTar` keeps first sorted path occurrence only; conflicting duplicate records are silently ignored.
- Study notes:
  - Core correctness checks are strong: digest validation before use and during blob copy.
  - Export is deterministic at tar entry level (sorted names), except JSON array ordering sourced from map iteration.
  - Referrers are filtered into OCI index only when not already present in main tree (`filterReferrers`).

---

### `sources/virtualization-containers/containerd/core/images/archive/importer.go`

- Purpose: Imports Docker v1.1/v1.2 or OCI v1 tar archives into the content store and returns an OCI index descriptor.
- Important symbols/configuration:
  - `ImportIndex(...)`: untars, ingests blobs, detects OCI vs Docker layout, synthesizes/returns index.
  - `ImportOpt` + `WithImportCompression()`: optionally gzip-compresses uncompressed layers for Docker-style inputs.
  - `onUntarJSON` (`jsonLimit = 20 MiB`) and `onUntarBlob`: bounded JSON decode and blob ingestion with digest computation.
  - `resolveLayers(...)`: maps layer files to descriptors, reuses existing compressed blobs via `labels.LabelUncompressed`, detects/assigns layer media type.
  - `compressBlob(...)`: creates compressed blob and commits with labels.
  - `writeManifest(...)`: serializes and persists manifest/index blobs.
- Dependencies:
  - containerd content store interfaces (`Store`, `Ingester`, `OpenWriter`, `Walk`).
  - archive compression helpers for detect/decompress/compress.
  - OCI and Docker media-type constants from containerd images package.
- Integration role:
  - Normalizes Docker archive inputs into OCI index representation.
  - Adds reference annotations per tag (`images.AnnotationImageName`, `ocispec.AnnotationRefName`) after normalization.
  - Supports Windows platform metadata fallback (`OSVersion`) to keep GC labeling behavior safe.
- Risks:
  - Any regular tar file not recognized as layout/manifest is ingested as a blob; malformed archives can add unrelated content.
  - Symlink layer resolution fails hard if target missing, which is correct but brittle for imperfect archives.
  - Compression path changes descriptor digest/size; dedupe behavior relies on label matching and store walk correctness.
  - Format detection depends on `oci-layout` presence; ambiguous/broken archives become “unrecognized image format”.
- Study notes:
  - OCI layout path is straightforward: validate layout version, return `index.json` descriptor already ingested.
  - Docker path is reconstructive: rebuild manifests from `manifest.json`, layer files, config blobs, then write fresh OCI index.
  - Layer media type detection uses header bytes and decompression probing, with explicit empty-layer handling.

---

### `sources/virtualization-containers/containerd/core/images/archive/reference.go`

- Purpose: Centralizes image-reference translation/normalization between Docker-style references and OCI annotation expectations.
- Important symbols/configuration:
  - `FilterRefPrefix(image)` / `AddRefPrefix(image)`: closures for prefix enforcement or prefix addition on tag-only refs.
  - `refTranslator(...)` + `isImagePrefix(...)`: core prefix logic.
  - `normalizeReference(...)`: canonical Docker ref normalization.
  - `familiarizeReference(...)`: converts normalized refs to familiar form with default tag behavior.
  - `ociReferenceName(...)`: chooses OCI `ref.name` value (tag/object when possible; fallback full name).
  - `DigestTranslator(prefix)`: emits `name@sha256:...` strings.
- Dependencies:
  - `github.com/distribution/reference` for Docker parsing/normalization.
  - containerd `pkg/reference` for parsing object component used in OCI ref-name shaping.
- Integration role:
  - Used by importer/exporter to set and interpret naming annotations consistently across archive formats.
  - Helps preserve human-usable tags while keeping OCI-compatible annotations.
- Risks:
  - Full-ref detection in `refTranslator` is heuristic (`ContainsAny("/:@")`), so unusual strings may be classified unexpectedly.
  - Empty `image` prefix returns empty mapping result in translator closures, potentially dropping refs if caller misconfigures.
- Study notes:
  - `ociReferenceName` intentionally diverges from strict “tag only” suggestion to keep by-digest references representable.
  - This file is small but high-impact because annotation naming controls discoverability after import/export.

