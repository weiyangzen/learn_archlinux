# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/manifest_list.go

Source group: `group-035597-94ab8299badf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/copier.go`
- **Purpose:** Core copy pipeline (`Copier`) used by pull/push/load/save/import paths; wraps `containers/image` copy with runtime/system-context, policy, auth, retry, signing, encryption, and progress handling.
- **Important symbols/config:** `CopyOptions`, `NewCopier`, `copyInternal`, `copyToStorage`, `getDockerAuthConfig`, `checkRegistrySourcesAllows`; defaults `defaultMaxRetries=3`, `defaultRetryDelay=1s`.
- **Dependencies:** `go.podman.io/image/v5/copy`, `signature` policy APIs, `types.SystemContext`, compression/signer/ocicrypt packages, `retry`, `config.Default()`.
- **Integration role:** Shared abstraction for all transport copy operations across runtime methods; enforces policy context and option mapping once.
- **Risks:** source/destination TLS overrides are applied through contexts that are both set to the same `systemContext` pointer; subtle source/destination override interactions are possible. Systemd timeout extension is finite (`10 * 30s`) and may still expire on very long copies.
- **Study notes:** Check call sites that set `PolicyAllowStorage`, `ManifestMIMEType`, and per-call credentials; these materially change trust and transport behavior.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/disk_usage.go`
- **Purpose:** Computes per-image shared/unique/total disk usage and aggregate storage usage.
- **Important symbols/config:** `ImageDiskUsage`, `Runtime.DiskUsage`, `diskUsageForImage`, `walkImageLayers`.
- **Dependencies:** storage layer metadata (`storage.Layer`), `Image.Containers`, `Image.NamedRepoTags`, `ToNameTagPairs`.
- **Integration role:** Backend for “image disk usage” style reporting; depends on consistent snapshot from `getImagesAndLayers`.
- **Risks:** if `UncompressedSize==-1`, it falls back to `DiffSize` which can be very slow; corruption paths can abort calculation.
- **Study notes:** Unique/shared accounting is layer-reference-count based, then image `BigDataSizes` are added as unique bytes.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/events.go`
- **Purpose:** Defines libimage event types/payload and runtime event emission behavior.
- **Important symbols/config:** `EventType`, `Event`, `Runtime.writeEvent`.
- **Dependencies:** `Runtime.eventChannel`, `logrus`.
- **Integration role:** Pull/push/load/save/tag/untag/mount/unmount/remove operations emit these events.
- **Risks:** events are dropped if channel isn’t consumed within 2s; this favors operation progress over strict event durability.
- **Study notes:** Channel buffer size is managed in `Runtime.EventChannel()` (100), but overflow still drops via timeout path.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/filters.go`
- **Purpose:** Compiles and applies image-list filters (`key=value` / `key!=value`) for `ListImages`/prune/remove flows.
- **Important symbols/config:** `compileImageFilters`, `filterReferences`, `imageMatchesReferenceFilter`, `negateFilter`, per-filter constructors (`filterDangling`, `filterIntermediate`, etc.).
- **Dependencies:** `LookupImage`, `timetype`, `filtersPkg.MatchLabelFilters`, Docker reference parsing/matching.
- **Integration role:** Central filter engine with optional `layerTree` requirement for structural filters.
- **Risks:** reference filter intentionally mutates in-memory names (`setEphemeralNames`) for display/query behavior; callers must not assume persisted rename.
- **Study notes:** Reference matching is broad (FQN, path-only, leaf name, tagged/digested variants + glob matching), so ambiguous matches are possible by design.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/history.go`
- **Purpose:** Builds user-facing image history entries by combining OCI history with local layer tree/image associations.
- **Important symbols/config:** `ImageHistory`, `Image.History`.
- **Dependencies:** `toOCI`, `newFreshLayerTree`, storage top-layer lookup.
- **Integration role:** Maps logical OCI history entries to local image IDs/tags/sizes.
- **Risks:** assumes non-empty OCI history/layer relation consistency; returns error when non-empty history has no remaining layer node.
- **Study notes:** Iterates OCI history in reverse and advances storage-layer parent chain only for non-empty history entries.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/image.go`
- **Purpose:** Primary image domain object and operations: metadata access, tag/untag, mount/unmount, parent/child relations, removal logic, digest/platform checks.
- **Important symbols/config:** `Image` struct (cached fields), `reload`, `isCorrupted`, `removeRecursive`, `Tag`, `Untag`, `HasDifferentDigest`, `matchesPlatform`, `StorageReference`, `Manifest`.
- **Dependencies:** `storage`, `containers/image` APIs, manifest/digest/platform libs, `layerTree`, runtime store/context.
- **Integration role:** Core object used by almost every runtime API; encapsulates policy-heavy semantics (Docker/Buildah compatibility behaviors).
- **Risks:** removal flow is complex and recursive (tags, containers, parents, external containers, no-prune), so edge-case regressions are likely if modified casually.
- **Study notes:** Cached fields are intentionally pessimistically cleared on reload; many call paths rely on tolerant behavior for partially corrupted storage.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/image_config.go`
- **Purpose:** Parses `--change` style Dockerfile-like directives into image config used during import/commit-like operations.
- **Important symbols/config:** `ImageConfig`, `ImageConfigFromChanges`.
- **Dependencies:** OCI image-spec config structs, signal parser.
- **Integration role:** Configuration translation layer feeding import image metadata.
- **Risks:** intentionally limited parser; some Dockerfile forms are not fully supported (notably ENV/LABEL parsing nuances).
- **Study notes:** ENTRYPOINT/CMD/VOLUME accept JSON-array form or fall back to shell/space-split semantics.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/image_tree.go`
- **Purpose:** Produces printable tree view of image layers (optionally traversing child branches).
- **Important symbols/config:** `Image.Tree`, `imageTreeTraverseChildren`.
- **Dependencies:** `layerTree`, `gotree`, `docker/go-units`.
- **Integration role:** Human-readable introspection command support.
- **Risks:** output depends on layer-tree integrity; missing/corrupt layer data can degrade tree completeness.
- **Study notes:** Non-`traverseChildren` mode keeps legacy reverse-order formatting compatibility.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/import.go`
- **Purpose:** Imports tarball/URL/stdin image payload into local storage, optionally applying config changes and tagging.
- **Important symbols/config:** `ImportOptions`, `Runtime.Import`.
- **Dependencies:** tarball transport config updater, downloader, `ImageConfigFromChanges`, copier.
- **Integration role:** Entry point for “import image” workflows.
- **Risks:** URL import writes temp file and uses runtime TLS base config; malformed/hostile tarballs rely on lower-layer validation.
- **Study notes:** Final return is digest-like string (`sha256:<id>`), and optional `Tag` is applied after copy by local lookup.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/inspect.go`
- **Purpose:** Builds detailed inspect payload (`ImageData`) with optional expensive fields (size/parent).
- **Important symbols/config:** `ImageData`, `InspectOptions`, `Image.Inspect`, `inspectInfo`.
- **Dependencies:** OCI config + manifest parsing (`image`, `manifest` packages), driver metadata, repo tags/digests helpers.
- **Integration role:** Backing data model for `image inspect`-style APIs.
- **Risks:** cached inspect object is mutable across calls (size/parent backfilled later); callers should treat returned pointer as shared cache data.
- **Study notes:** Manifest-type switch enriches Docker-specific fields (e.g., healthcheck/comment) and OCI annotations.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/layer_tree.go`
- **Purpose:** Internal graph model of layers/images used for parent-child/dangling/intermediate computations.
- **Important symbols/config:** `layerTree`, `layerNode`, `newFreshLayerTree`, `newLayerTreeFromData`, `children`, `parent`, `ErrorIsImageUnknown`.
- **Dependencies:** storage snapshots, OCI conversion (`toOCI`), manifest list helpers.
- **Integration role:** Shared structural engine for list filters, remove pruning, history, and tree output.
- **Risks:** many corruption cases are downgraded to warnings/non-fatal behavior; this is resilient but can hide underlying storage damage.
- **Study notes:** Parent/child relation is history+DiffID based (`areParentAndChild`), not only layer-parent pointer.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/load.go`
- **Purpose:** Loads images from archive/layout/directory transports into local storage.
- **Important symbols/config:** `LoadOptions`, `Load`, `LoadReference`, `doLoadReference`, `loadMultiImageDockerArchive`.
- **Dependencies:** transport-specific constructors/readers for OCI/Docker formats, copy helpers, event writing.
- **Integration role:** Unified “load image” entrypoint with transport probing.
- **Risks:** `Load(path)` tries formats sequentially and can mask root cause behind aggregate errors; archive probing may be expensive.
- **Study notes:** Docker archives may contain multiple images; code iterates all listed refs when path-only archive is supplied.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/manifest_list.go`
- **Purpose:** Full manifest-list/image-index lifecycle: create, lookup, convert, inspect, add/remove instances/artifacts, annotate, push.
- **Important symbols/config:** `ManifestList`, `ErrNotAManifestList`, `ConvertToManifestList`, `LookupInstance`, `Add`, `AddArtifact`, `AnnotateInstance`, `Push`.
- **Dependencies:** `libimage/manifests`, `containers/image` manifest/list/copy/signature APIs, lock helpers, OCI layout file writing.
- **Integration role:** Multi-arch and artifact orchestration layer over local storage images.
- **Risks:** conversion path manually constructs OCI layout on disk and rewrites image records; high complexity and many failure points (I/O, policy, manifest typing).
- **Study notes:** Mutating operations lock list image record and reload before writeback to reduce stale-update races.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/normalize.go`
- **Purpose:** Canonicalizes image names/tags/digests with Podman/Buildah/Docker-compatible rules.
- **Important symbols/config:** `NormalizeName`, `normalizeTaggedDigested*`, `ToNameTagPairs`.
- **Dependencies:** Docker reference parser/normalizer.
- **Integration role:** Shared normalization for pull/push/tag/lookup/save flows.
- **Risks:** implicit `localhost/` and `:latest` defaults may surprise callers expecting strict input preservation.
- **Study notes:** Tagged+digested references drop the tag and keep digest as source-of-truth (Docker compatibility).

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/oci.go`
- **Purpose:** OCI conversion/cache helper and parent-child comparison utilities based on rootfs/history.
- **Important symbols/config:** `toOCI`, `historiesMatch`, `areParentAndChild`.
- **Dependencies:** OCI v1 image spec.
- **Integration role:** Used by layer-tree parent/child logic and other metadata paths.
- **Risks:** `toOCI` reads from storage each call unless cached elsewhere; any cache expectation here should be reviewed.
- **Study notes:** Parent-child check is strict: parent diffIDs prefix + exactly one extra history entry in child.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/platform.go`
- **Purpose:** Deprecated compatibility aliases/wrappers for platform policy and normalization.
- **Important symbols/config:** `PlatformPolicy` alias, `PlatformPolicyDefault/Warn`, `NormalizePlatform`.
- **Dependencies:** `define` and `platform` subpackages.
- **Integration role:** Backward-compatible API surface while migrating callers to newer packages.
- **Risks:** deprecated facade can delay cleanup and produce split usage patterns.
- **Study notes:** No business logic; mostly forwarding types/constants/functions.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/pull.go`
- **Purpose:** Pull pipeline across transports with policy semantics, short-name resolution, retries, platform checks, and events.
- **Important symbols/config:** `PullOptions`, `Runtime.Pull`, `copyFromDefault`, `copyFromDockerArchive*`, `copyFromRegistry`, `copySingleImageFromRegistry`.
- **Dependencies:** transport parsers, shortnames resolver, store lookup, copier, registry tag listing, config defaults.
- **Integration role:** Main ingest path from remote/local transports into storage.
- **Risks:** policy/platform logic is intentionally opinionated (custom platform can force `newer` behavior); behavior can differ from user expectation.
- **Study notes:** Short-name resolution candidates are tried iteratively; failures are aggregated and formatted via resolver.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/push.go`
- **Purpose:** Pushes local storage image to destination transport (default registry), with retry/sign/compression options.
- **Important symbols/config:** `PushOptions`, `Runtime.Push`.
- **Dependencies:** lookup + storage reference, transport parser, manifest/compression constraints, copier.
- **Integration role:** Egress counterpart to pull; reuses copy infrastructure.
- **Risks:** compression format is conditionally nulled for incompatible destinations; CLI-vs-config provenance is not fully distinguished here.
- **Study notes:** Docker-archive path preserves source tag via `dockerArchiveAdditionalTags` compatibility behavior.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/runtime.go`
- **Purpose:** Runtime bootstrap and orchestration: system context, store wiring, image lookup/list/remove, event channel.
- **Important symbols/config:** `Runtime`, `RuntimeFromStore*`, `LookupImage`, `ListImages`, `RemoveImages`, `ResolveName`, `getImagesAndLayers`.
- **Dependencies:** storage store APIs (`MultiList`, image/layer ops), shortnames, platform normalization, define policies.
- **Integration role:** Central façade that all higher-level operations route through.
- **Risks:** lookup/remove semantics are complex and compatibility-driven; subtle changes can break Docker/Buildah parity.
- **Study notes:** `LookupImage` has many resolution modes (transport refs, full IDs, digests, short names, manifest instance selection).

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/save.go`
- **Purpose:** Saves local images to OCI/Docker archive/dir formats, including multi-image docker-archive handling.
- **Important symbols/config:** `SaveOptions`, `Save`, `saveSingleImage`, `saveDockerArchive`.
- **Dependencies:** transport constructors/writer, name normalization, copier, manifest MIME forcing.
- **Integration role:** Export path from local storage to filesystem artifacts.
- **Risks:** only docker-archive supports multi-image; tag aggregation/dedup logic is subtle when multiple names resolve to same image.
- **Study notes:** `saveDockerArchive` groups by image ID and injects collected tags as additional archive tags.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/search.go`
- **Purpose:** Registry search across one/many registries with optional tag listing and filtering.
- **Important symbols/config:** `SearchResult`, `SearchOptions`, `Runtime.Search`, `searchImageInRegistry`, `searchRepositoryTags`.
- **Dependencies:** registry search/tag APIs, sysregistries config, semaphore parallelism, multierror aggregation.
- **Integration role:** Discovery/query API for remote registries.
- **Risks:** partial failure behavior is optimistic (returns successful registry results even if others fail), which can hide some registry errors.
- **Study notes:** Registry selection precedence: explicit `<registry>/<term>` > `options.Registries` > unqualified-search registries config.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/types.go`
- **Purpose:** Type alias exposure for customizable reference lookup hook.
- **Important symbols/config:** `LookupReferenceFunc` (alias to `manifests.LookupReferenceFunc`).
- **Dependencies:** `libimage/manifests`.
- **Integration role:** Enables callers to inject custom source/destination reference wrappers (e.g., caching/filtering blobs/signatures) via copy options.
- **Risks:** behavior depends entirely on external hook implementation quality and safety.
- **Study notes:** Used in `CopyOptions.{SourceLookupReferenceFunc,DestinationLookupReferenceFunc}` in copier flow.

