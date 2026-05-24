# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/manifest_list.go

Source group: `group-027891-855de059ffa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/copier.go`
- **Purpose:** Central copy engine for image transfer between transports (pull/push/load/save/import paths), wrapping `containers/image` copy logic with runtime defaults and policy handling.
- **Important symbols/config:** `CopyOptions`, `Copier`, `NewCopier`, `copyInternal`, `copyToStorage`; defaults `defaultMaxRetries=3`, `defaultRetryDelay=1s`; optional systemd timeout extension via `NOTIFY_SOCKET`.
- **Dependencies/integration:** Uses `types.SystemContext`, `signature.PolicyContext`, `copy.Image`, retry helper, platform normalization, auth parsing (`getDockerAuthConfig`), OpenShift `BUILD_REGISTRY_SOURCES` policy checks.
- **Risks/study notes:** Mutates shared `SystemContext` fields per copy attempt; insecure/blocked registry checks can fail pulls unexpectedly; policy override `PolicyAllowStorage` weakens signature policy for storage transport by design (Buildah compat).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/disk_usage.go`
- **Purpose:** Computes per-image and total disk usage from local storage layers.
- **Important symbols/config:** `ImageDiskUsage`, `Runtime.DiskUsage`, `diskUsageForImage`, `walkImageLayers`; tracks shared vs unique layer bytes and per-repo-tag output expansion.
- **Dependencies/integration:** Depends on `storage.Layer.UncompressedSize`, `store.DiffSize` fallback for unknown sizes, `Image.NamedRepoTags`, `Image.Containers`.
- **Risks/study notes:** `DiffSize` fallback can be very slow; assumes `BigDataSizes` is reliable on modern stores; corruption is tolerated in some walks but missing layers are logged as errors.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/events.go`
- **Purpose:** Defines libimage event model and non-blocking event emission.
- **Important symbols/config:** `EventType` enum (pull/push/remove/load/save/tag/untag/mount/unmount/error), `Event`, `Runtime.writeEvent`.
- **Dependencies/integration:** Used broadly by pull/push/load/save/remove/tag/mount code paths; runtime channel buffer configured elsewhere.
- **Risks/study notes:** Events are dropped after 2s send timeout if consumers lag; observability is best-effort, not guaranteed delivery.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/filters.go`
- **Purpose:** Compiles and applies `ListImages` filter expressions.
- **Important symbols/config:** `compiledFilters`, `compileImageFilters`, `filterReferences`, `imageMatchesReferenceFilter`, boolean/time validators (`bool`, `time`, `until`).
- **Dependencies/integration:** Integrates with `Runtime.ListImages`; may require `layerTree` for dangling/intermediate checks; uses glob-style `path.Match` and local image lookup for reference matching.
- **Risks/study notes:** Reference filter has special OR/AND semantics and can mutate in-memory names (`setEphemeralNames`) for query-like behavior; duplicate contradictory filter values are rejected.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/history.go`
- **Purpose:** Produces Docker-like image history including parent chain metadata.
- **Important symbols/config:** `ImageHistory`, `Image.History`; reverse-iterates OCI history and maps entries to storage layers and image IDs/tags.
- **Dependencies/integration:** Uses `toOCI`, fresh `layerTree`, `TopLayer`/parent traversal.
- **Risks/study notes:** Fails if non-empty history entries outnumber available layers; IDs may be `<missing>` and deduplicated via `usedIDs`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/image.go`
- **Purpose:** Core `Image` domain object with metadata, lifecycle, tag/untag/remove, mount, digest/platform checks, and cached inspection state.
- **Important symbols/config:** `Image` struct caches (`imageSource`, inspect data, OCI config, names refs, size), `reload`, `isCorrupted`, `removeRecursive`, `Tag/Untag`, `RepoTags/RepoDigests`, `HasDifferentDigest`.
- **Dependencies/integration:** Heavy integration with `storage.Store`, `storage` transport refs, `manifest` parsing, `platforms` matcher, runtime events.
- **Risks/study notes:** Removal flow is intentionally complex for Docker/Podman compatibility; tolerant to partial corruption; digest/tag behavior has documented edge cases (`errTagDigest`, disabled digest untag path).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/image_config.go`
- **Purpose:** Parses `--change` directives into OCI/Docker-compatible image config updates (used in import/commit-like flows).
- **Important symbols/config:** `ImageConfig`, `ImageConfigFromChanges`; supports `USER`, `EXPOSE`, `ENV`, `ENTRYPOINT`, `CMD`, `VOLUME`, `WORKDIR`, `LABEL`, `STOPSIGNAL`, `ONBUILD`.
- **Dependencies/integration:** Uses package-level `json` variable, OCI config types, signal parser, path joining for `WORKDIR`.
- **Risks/study notes:** Parsing is intentionally partial (e.g., simplified ENV/LABEL semantics); JSON-vs-shell handling for ENTRYPOINT/CMD/VOLUME can surprise users.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/image_tree.go`
- **Purpose:** Renders human-readable layer trees for an image (optionally including children).
- **Important symbols/config:** `Image.Tree`, `imageTreeTraverseChildren`; output includes image header, layer IDs, sizes, and top-layer tag ownership.
- **Dependencies/integration:** Depends on fresh `layerTree`, `gotree`, and `units.HumanSizeWithPrecision`.
- **Risks/study notes:** Output order is intentionally reverse/compat-driven; tree quality depends on layer-tree consistency.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/import.go`
- **Purpose:** Imports tarball/URL payloads into local storage as images, optionally applying config/history/tag.
- **Important symbols/config:** `ImportOptions`, `Runtime.Import`; supports remote download, stdin (`-`), `Changes`, commit message, platform overrides.
- **Dependencies/integration:** Uses `tarball` transport `ConfigUpdater`, `getImageID`, `storage` destination ref, `Copier`.
- **Risks/study notes:** URL import writes temporary files; config changes are constrained by `ImageConfigFromChanges`; final return is digest-like `sha256:<id>` string.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/inspect.go`
- **Purpose:** Builds rich inspect output for images across OCI and Docker manifest formats.
- **Important symbols/config:** `ImageData`, `InspectOptions`, `Image.Inspect`, `inspectInfo`; optional expensive fields (`WithSize`, `WithParent`), cached complete inspect data.
- **Dependencies/integration:** Uses OCI config, raw manifest parsing, Docker schema2 config parsing, driver metadata, repo tags/digests.
- **Risks/study notes:** Cached object is mutated when later options request missing expensive fields; format-specific fields (`Annotations`, `Healthcheck`, `Comment`) vary by manifest type.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/layer_tree.go`
- **Purpose:** Internal graph model linking layers, images, and manifest-list digest usage for parent/child/dangling logic.
- **Important symbols/config:** `layerTree`, `layerNode`, `newFreshLayerTree`, `newLayerTreeFromData`, `children`, `parent`, `ErrorIsImageUnknown`.
- **Dependencies/integration:** Fed by `Runtime.getImagesAndLayers`; used by list filters, remove logic, history, tree display.
- **Risks/study notes:** Corruption/missing layers downgraded to warnings in many paths; manifest-list digest map only built when requested (`generateManifestDigestList`).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/load.go`
- **Purpose:** Loads images from archives/directories into local storage with transport auto-detection.
- **Important symbols/config:** `LoadOptions`, `Load`, `LoadReference`, `doLoadReference`, `loadMultiImageDockerArchive`.
- **Dependencies/integration:** Uses OCI archive/layout, Docker archive, dir transports; reuses copy helpers (`copyFromDefault`, `copyFromDockerArchive...`).
- **Risks/study notes:** Format probing can emit multi-error diagnostics; Docker archives may contain multiple images and are iterated explicitly.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/manifest_list.go`
- **Purpose:** Full lifecycle API for manifest lists/image indexes: create, lookup, convert, inspect, add/remove/annotate instances/artifacts, push.
- **Important symbols/config:** `ManifestList`, `ErrNotAManifestList`, `ConvertToManifestList`, `LookupInstance`, `Add`, `AddArtifact`, `AnnotateInstance`, `Push`.
- **Dependencies/integration:** Relies on `libimage/manifests`, `containers/image` manifest APIs, lock coordination (`LockerForImage`), copier-derived system context for push options.
- **Risks/study notes:** Conversion path writes temporary OCI layout and re-copies into same image record (complex but explicit); extensive locking/reload required to avoid stale digest state.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/normalize.go`
- **Purpose:** Canonicalizes image names/tags/digests with Podman/Buildah/Docker compatibility rules.
- **Important symbols/config:** `NormalizeName`, `toLocalImageName`, `ToNameTagPairs`, `normalizeTaggedDigestedString`, `normalizeTaggedDigestedNamed`.
- **Dependencies/integration:** Used by pull/push/save/lookup/tag flows; heavily relies on Docker reference parser behavior.
- **Risks/study notes:** Tagged+digested references intentionally drop tag (digest authoritative); short names default to `localhost/` plus `latest` tag.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/oci.go`
- **Purpose:** OCI helpers for converting images and determining parent-child relation by diffIDs/history.
- **Important symbols/config:** `toOCI`, `historiesMatch`, `areParentAndChild`.
- **Dependencies/integration:** Used by layer-tree parent/child checks and history-sensitive logic.
- **Risks/study notes:** Parent-child inference is strict (diffID prefix + history length/content); nil/incoherent OCI data treated as non-parent.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/platform.go`
- **Purpose:** Backward-compatible re-exports for platform policy/normalization.
- **Important symbols/config:** type alias `PlatformPolicy`, constants `PlatformPolicyDefault/Warn`, wrapper `NormalizePlatform`.
- **Dependencies/integration:** Bridges to `define` and `libimage/platform` packages.
- **Risks/study notes:** Deprecated shim; new code should call newer package symbols directly.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/pull.go`
- **Purpose:** Pull orchestration across transports, short-name resolution, policy handling, and platform validation.
- **Important symbols/config:** `PullOptions`, `Runtime.Pull`, `copyFromDefault`, `copyFromDockerArchive`, `copyFromRegistry`, `copySingleImageFromRegistry`.
- **Dependencies/integration:** Uses `shortnames` resolution/candidate recording, `config.PullPolicy`, retry defaults from `containers.conf`, copier with optional systemd timeout extension.
- **Risks/study notes:** Pull-policy interactions are nuanced (custom platform can force `newer` semantics); short-name candidate failures aggregate; local-image fallback behavior differs by policy.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/push.go`
- **Purpose:** Pushes local storage images to destination transport with normalized options and compatibility tweaks.
- **Important symbols/config:** `PushOptions`, `Runtime.Push`; default retries from config, compression format guard for unsupported destinations.
- **Dependencies/integration:** Local lookup via `LookupImage`, actual copy via `Copier`; docker-archive path injects additional tag for Buildah compatibility.
- **Risks/study notes:** Compression format may be silently cleared for some transport/manifest combinations unless forced path expects failure semantics.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/runtime.go`
- **Purpose:** Runtime root object managing storage access, system context, lookup/list/remove orchestration, and event channel.
- **Important symbols/config:** `Runtime`, `RuntimeOptions`, `RuntimeFromStore`, `LookupImage`, `ListImages`, `RemoveImages`, `ResolveName`, `EventChannel`.
- **Dependencies/integration:** Central integration point for `storage`, short-name local resolution, platform normalization, filter compiler, layer tree generation.
- **Risks/study notes:** Lookup semantics are intentionally complex (IDs, digests, short names, manifest lists, platform policy); removal aggregates non-fatal errors and can recurse through dangling parents.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/save.go`
- **Purpose:** Exports one or more local images to OCI/Docker archive/dir formats.
- **Important symbols/config:** `SaveOptions`, `Runtime.Save`, `saveSingleImage`, `saveDockerArchive`; format guardrails and additional-tag handling.
- **Dependencies/integration:** Uses local lookup, transport-specific destination refs/writer APIs, copier; sets manifest MIME per format.
- **Risks/study notes:** Multi-image export supported only for `docker-archive`; deduplicates by resolved names/IDs and preserves tag ordering manually.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/search.go`
- **Purpose:** Searches remote registries for images/tags with optional filters and parallel per-registry queries.
- **Important symbols/config:** `SearchOptions`, `SearchResult`, `Runtime.Search`, `searchImageInRegistry`, `searchRepositoryTags`; constants for limits and parallelism.
- **Dependencies/integration:** Uses registry transport search/tag APIs, unqualified-search registries config, auth/TLS settings, weighted semaphore for concurrency.
- **Risks/study notes:** Aggregates registry errors with multierror; success from any registry suppresses aggregate errors; truncation behavior default is 44 chars unless `NoTrunc`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/types.go`
- **Purpose:** Thin type alias exposure for reference lookup customization hook.
- **Important symbols/config:** `type LookupReferenceFunc = manifests.LookupReferenceFunc`.
- **Dependencies/integration:** Used by `CopyOptions` to inject custom source/destination reference wrappers (blob cache/filter/proxy patterns).
- **Risks/study notes:** Alias keeps API surface stable while implementation lives in `libimage/manifests`.

