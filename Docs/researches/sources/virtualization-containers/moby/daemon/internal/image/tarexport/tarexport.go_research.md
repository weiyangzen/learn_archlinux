# Research: sources/virtualization-containers/moby/daemon/internal/image/tarexport/tarexport.go

Source group: `group-032458-ae7f209ffacf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/image/tarexport/load.go`

- **Purpose**: Implements `docker load`-side tar ingestion for image archives: unpack tar, read `manifest.json`, restore layers/configs, recreate image records/tags, and re-link parent relationships.
- **Important symbols/config**:
  - `(*tarexporter).Load(...)`: main orchestration flow.
  - `untar(...)`: context-aware extraction via `chrootarchive.Untar`.
  - `loadLayer(...)`: opens/decompresses layer blob and registers into layer store, optionally preserving foreign layer descriptor metadata.
  - `setLoadedTag(...)`: tag conflict handling + refstore update.
  - `safePath(...)`: `FollowSymlinkInScope` path confinement.
  - `validatedParentLinks(...)` / `setParentID(...)` / `checkValidParent(...)`: parent-chain restoration with history validation.
- **Dependencies**:
  - Image/layer stores (`image.Store`, `layer.Store`), refstore, distribution descriptors, OCI digest/reference parsing, progress/stream formatter, tracing/logging.
- **Integration role**:
  - Complements `save.go`: consumes `manifestItem` layout, including `LayerSources` for foreign layers.
  - Emits image load events (`events.ActionLoad`) and user-facing load output.
- **Risks / edge cases**:
  - `imageRefCount` is reset per-image, but checked once after loop; final output behavior depends on the **last** manifest item’s tags.
  - Tag-collision message in `setLoadedTag` is explicitly marked inaccurate for multi-tag cases.
  - Strict layer count and diffID checks hard-fail malformed archives (good for safety, can break non-conformant exports).
- **Study notes**:
  - Trace how `layer.DescribableStore.RegisterWithDescriptor` preserves remote/foreign layer provenance across save/load cycles.
  - Verify intended UX for mixed tagged/untagged images due to `imageRefCount` scope.

## `sources/virtualization-containers/moby/daemon/internal/image/tarexport/os_path.go`

- **Purpose**: Local fork of `os.MkdirAll` behavior that additionally applies deterministic/access-preserving timestamps to newly created directories.
- **Important symbols/config**:
  - `mkdirAllWithChtimes(path, perm, atime, mtime)`: recursive parent creation + `system.Chtimes`.
- **Dependencies**:
  - Go `os/filepath/syscall/time`, plus daemon-internal `system.Chtimes`.
- **Integration role**:
  - Used by save path builders to create OCI blob/config directories while normalizing filesystem times (reproducibility/stable archives).
- **Risks / edge cases**:
  - Recursive behavior mirrors stdlib; correctness depends on `system.Chtimes` portability/perms on target FS.
- **Study notes**:
  - Compare with upstream Go version to keep local divergence minimal during future upgrades.

## `sources/virtualization-containers/moby/daemon/internal/image/tarexport/save.go`

- **Purpose**: Implements `docker save` archive generation: resolve names->images, collect layers/configs, emit Docker legacy files plus OCI layout/index/manifests, then tar stream output.
- **Important symbols/config**:
  - `(*tarexporter).Save(...)`: entry point.
  - `parseNames(...)`: resolves tags/digests/name-only refs into `imageDescriptor` map.
  - `takeLayerReference(...)` / `releaseLayerReferences(...)`: layer ref lifetime management.
  - `saveSession.save(...)`: builds temp export tree (`manifest.json`, `repositories`, OCI blobs/index/layout).
  - `saveImage(...)`: per-image config/layer walk, v1 compatibility IDs, foreign source collection.
  - `saveConfigAndLayer(...)`: writes layer tar/blob + descriptor bookkeeping.
  - `saveConfig(...)`: writes legacy v1 config blobs.
  - `writeTar(...)`: final tar streaming.
- **Dependencies**:
  - OCI specs (`index.json`, descriptors, media types), reference parsing, distribution descriptor model, layer store APIs, archive/compression, tracing, timestamp utilities.
- **Integration role**:
  - Producer counterpart to `load.go`; exports both modern OCI metadata and Docker-compatible legacy metadata for broad importer compatibility.
- **Risks / edge cases**:
  - In-loop condition `if len(manifestDescriptors) == 0` appears global, not per-image; untagged images after first tagged image may be omitted from OCI `index.json`.
  - Empty-rootfs export is explicitly unsupported (`"empty export - not implemented"`).
  - Layer digest mismatch is tolerated with warning and digest rewrite; useful recovery but indicates potential store/archive inconsistency.
- **Study notes**:
  - Validate multi-image mixed tagged/untagged OCI index behavior with tests.
  - Confirm timestamp normalization goals (reproducible tar output) across all written paths/files.

## `sources/virtualization-containers/moby/daemon/internal/image/tarexport/tarexport.go`

- **Purpose**: Core type/contract definitions for tar export/import subsystem and constructor wiring.
- **Important symbols/config**:
  - Constants: `manifestFileName`, `legacyRepositoriesFileName`.
  - `manifestItem`: archive schema bridge (config path, repo tags, layers, optional parent, optional `LayerSources`).
  - `tarexporter`: dependency container (`image.Store`, `layer.Store`, `refstore.Store`, event logger, optional platform constraint).
  - `NewTarExporter(...)`: constructs exporter and installs strict platform matcher when platform is provided.
- **Dependencies**:
  - Internal image/layer/ref/event interfaces, containerd platform matcher, OCI platform type.
- **Integration role**:
  - Shared schema and dependency injection point used by both save/load implementations.
- **Risks / edge cases**:
  - Platform filtering is strict (`platforms.OnlyStrict`); cross-platform archives may silently skip images on load or fail export selection.
- **Study notes**:
  - `manifestItem.LayerSources` is the key extension enabling foreign layer URL metadata round-trip; follow this field through API/CLI behavior.

