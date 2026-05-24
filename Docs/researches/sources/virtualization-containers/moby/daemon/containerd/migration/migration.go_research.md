# Research: sources/virtualization-containers/moby/daemon/containerd/migration/migration.go

Source group: `group-032417-3842f54c8c1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/containerd/migration/migration.go`

### Purpose
Implements Docker-to-containerd image/layer migration logic (`LayerMigrator`) for specific graph drivers. It converts existing Docker layer store data into containerd content blobs + snapshots + image records, preserving tags where possible.

### Important symbols and configuration
- `type LayerMigrator`: Aggregates required stores/managers:
  - Docker layer store (`layer.Store`)
  - Docker ref store (`refstore.Store`)
  - Docker image store (`image.Store`)
  - containerd leases/content/images stores
- `type Config` + `NewLayerMigrator`: DI wiring for the above dependencies.
- `MigrateTocontainerd(ctx, snKey, sn)`:
  - Guardrails:
    - Requires non-nil snapshotter.
    - Supports only graph drivers `overlay2` and `vfs`.
  - Uses fixed compression strategy:
    - `MediaTypeImageLayerZstd`
    - `compression.Zstd`
  - Creates 24h containerd lease to pin migration content.
  - For each Docker image head:
    - Builds OCI manifest (`schemaVersion: 2`).
    - For each DiffID chain:
      - Reads layer tar (`TarStream`), compresses, ingests to containerd content store, fills `manifest.Layers[i]`.
      - Copies filesystem from Docker layer source dir (`UpperDir` or `SourceDir`) into prepared snapshot, then commits snapshot keyed by chainID.
    - Writes config blob with GC snapshot label:
      - `containerd.io/gc.ref.snapshot.<snKey> = <parent>`
    - Waits for concurrent layer content conversion (`errgroup`), writes manifest with GC content refs.
    - Runs `images.Walk` + mapped labels to ensure child refs are tracked.
    - Creates containerd image tags from Docker refs; if none, creates dangling name `moby-dangling@<digest>`.
- `extractSource(mounts)`:
  - Supports exactly one mount.
  - Supported mount types:
    - `bind` -> `Source`
    - `overlay` -> parses `upperdir=...`
  - Rejects others as not implemented.

### Dependencies
- containerd APIs: `content`, `images`, `leases`, `mount`, `snapshots`, compression helpers.
- Docker internals: image store, layer store, ref store.
- OCI types/digests: `ocispec`, `identity.ChainID`, `go-digest`.
- Filesystem copy: `continuity/fs.CopyDir`.
- Concurrency/logging: `errgroup`, `sync.Mutex`, containerd log.

### Integration role
Acts as bridge code during runtime/storage migration from legacy Docker graphdriver layout to containerd-native image/snapshot model. It is a one-way population step that materializes:
1. compressed layer blobs in content store,
2. snapshot chain in target snapshotter,
3. OCI manifest/config,
4. named containerd image records.

### Risks and edge cases
- Driver/snapshotter compatibility is narrow (`overlay2`/`vfs`, single-mount assumptions).
- Per-layer tar stream close is not explicit in this function (depends on underlying implementation behavior).
- Compression stream close error is ignored (`cs.Close()` return not checked).
- Snapshot copy is sequential and potentially expensive (`fs.CopyDir`), with limited resumability.
- Labeling/TODO gaps (`// TODO: Any labels?`) may reduce metadata fidelity after migration.
- `AlreadyExists` handling skips/continues; can hide partial prior migration state complexity.
- Assumes availability of layer metadata keys (`UpperDir`/`SourceDir`) tied to graphdriver conventions.

### Study notes
- This code migrates both data planes:
  - content blobs (registry-style OCI layers/config/manifest),
  - unpacked snapshot filesystem chain.
- The `parent` chainID progression is crucial: it anchors snapshot lineage and config GC snapshot label.
- Parallelism is used only for tar->content conversion; snapshot filesystem copy remains ordered by chain.
- GC labels (`containerd.io/gc.ref.*`) are central to retaining reachable objects post-migration.

