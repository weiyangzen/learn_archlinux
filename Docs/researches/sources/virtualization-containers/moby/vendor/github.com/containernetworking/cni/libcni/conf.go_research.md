# Research: sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/libcni/conf.go

Source group: `group-033247-98802e0f3916`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/libcni/api.go`

**Purpose**
- Core runtime-facing CNI execution layer: validates inputs, builds plugin stdin config, invokes plugin commands (`ADD`/`CHECK`/`DEL`/`GC`/`STATUS`), and manages on-disk result/config cache.

**Important symbols / configuration**
- `CNI` interface: high-level contract for network add/check/del, validation, cache access, GC/status, version info.
- `CNIConfig`: concrete implementation with plugin search `Path`, executor `invoke.Exec`, and `cacheDir`.
- `RuntimeConf`: per-invocation runtime data (`ContainerID`, `NetNS`, `IfName`, args, capability args; deprecated `CacheDir`).
- `NetworkConfigList`, `PluginConfig`, `NetworkAttachment`, `GCArgs`: config and cache/GC payload types.
- Cache constants and schema: `CacheDir` default `/var/lib/cni`, `CNICacheV1`, `cachedInfo`.
- Version gates: `CHECK` and cached `DEL` behavior require `>=0.4.0`; `GC` and `STATUS` command support checks `>=1.1.0`.

**Dependencies**
- `pkg/invoke`: plugin execution and version probing.
- `pkg/types`, `pkg/types/create`: typed result handling and result decoding.
- `pkg/version`: semantic version comparisons.
- `pkg/utils`: validation for container/network/interface names.
- Stdlib JSON/filesystem/path/sort/string utilities.

**Integration role**
- Sits between container runtime orchestration and CNI binaries.
- Normal flow: parse/load config elsewhere, then `AddNetworkList` executes plugin chain and caches result; later `Check`/`Del` consume cached result for `prevResult` compatibility.
- Supports reconciliation/cleanup via `GetCachedAttachments` + `GCNetworkList` for stale attachments.

**Risks / edge cases**
- Cache reads are intentionally tolerant (missing/corrupt file often becomes nil result), which can hide state drift.
- `cacheDel` ignores some path-construction errors in delete paths.
- `GetCachedAttachments` filters partly by filename pattern and then by parsed JSON; malformed files are silently skipped.
- Mixed legacy/new cache formats require fallback parse path (`getLegacyCachedResult`), adding compatibility complexity.
- Runtime capability injection depends on plugin-advertised capabilities; missing capability flags can silently drop runtime data.

**Study notes**
- Trace `buildOneConfig` + `InjectConf` + `injectRuntimeConfig` to understand exact stdin JSON mutation per command.
- Trace cache lifecycle (`cacheAdd` -> `getCachedResult/getCachedConfig` -> `cacheDel`) to reason about DEL/CHECK behavior.
- For debugging plugin failures, `pluginDescription` and wrapped errors are key breadcrumbs.

---

### `sources/virtualization-containers/moby/vendor/github.com/containernetworking/cni/libcni/conf.go`

**Purpose**
- Config ingestion/parsing layer for CNI network lists and plugin configs, including file discovery, backward-compat loading, and config injection/upconversion helpers.

**Important symbols / configuration**
- Error types: `NotFoundError`, `NoConfigsFoundError` for directory/name lookup outcomes.
- Parse entry points:
- `NetworkPluginConfFromBytes`: parses single plugin JSON (`type` required).
- `NetworkConfFromBytes`: parses network list JSON (`name`, `cniVersion`/`cniVersions`, flags, `plugins`).
- `NetworkConfFromFile`: loads conflist and optional external plugin `.conf` files under `<dir>/<networkName>/` unless `loadOnlyInlinedPlugins`.
- Discovery helpers: `ConfFiles`, `LoadNetworkConf` (`.conflist` first, deprecated fallback to single `.conf/.json`).
- Mutation/conversion helpers: `InjectConf` (adds/overwrites keys, validates non-empty key/non-nil value), `ConfListFromConf` (single-config upconvert).

**Dependencies**
- `pkg/types` for `PluginConf`.
- `pkg/version` for version comparison and choosing highest supported version from `cniVersions`.
- Stdlib JSON/filesystem/path/sort/slices/strings/errors.

**Integration role**
- Produces `PluginConfig` / `NetworkConfigList` objects consumed by `api.go` execution logic.
- Handles multi-source plugin composition: inlined `plugins` plus optional per-network plugin directory files.
- Preserves raw bytes (`Bytes`) alongside parsed structs to enable later JSON reinjection (`InjectConf`).

**Risks / edge cases**
- Boolean fields (`disableCheck`, `disableGC`, `loadOnlyInlinedPlugins`) accept bool or string `"true"/"false"`; other forms error.
- If `loadOnlyInlinedPlugins=true` but no `plugins` key, parse fails explicitly.
- External plugin loading relies on directory naming convention and `.conf` extension only.
- Deprecated fallback paths (`LoadConf`, upconversion) keep legacy behavior alive, increasing ambiguity and maintenance burden.
- `ConfFiles` returns nil,nil when directory missing, which can mask misconfiguration until later lookup steps.

**Study notes**
- Follow `NetworkConfFromBytes` carefully for version selection logic (`cniVersions` + `cniVersion`, capped by `version.Current()`).
- Understand when plugin list can be empty at parse time vs load time (allowed intermediate state, rejected on final file load).
- `InjectConf` is central to later runtime mutation; it reserializes from `Bytes`, so input byte fidelity matters.

