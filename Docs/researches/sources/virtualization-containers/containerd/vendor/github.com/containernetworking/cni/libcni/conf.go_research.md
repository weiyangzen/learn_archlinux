# Research: sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/libcni/conf.go

Source group: `group-028800-8937704bc210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/libcni/api.go`

- **Purpose:** Core runtime-side CNI execution engine. Implements add/check/del/gc/status flows for single plugin and plugin lists, injects runtime data into plugin JSON, executes plugin binaries, and persists/reloads cached results/attachments.
- **Important symbols/configuration:**
- `CNI` interface: public contract for network lifecycle, validation, cache access, GC, status, version probing.
- `CNIConfig`: concrete implementation; key fields are `Path` (plugin search path), `exec` (plugin executor), `cacheDir`.
- `RuntimeConf`: per-invocation runtime inputs (`ContainerID`, `NetNS`, `IfName`, `Args`, `CapabilityArgs`), plus deprecated `CacheDir`.
- `NetworkConfigList` + `PluginConfig`: parsed config model used across operations.
- `CacheDir` default `/var/lib/cni`; cache record version tag `CNICacheV1`.
- `buildOneConfig`/`injectRuntimeConfig`: enforce list name/version, prevResult propagation, and capability-filtered `runtimeConfig`.
- **Dependencies:**
- `pkg/invoke`: plugin process execution (`ExecPluginWithResult`, `ExecPluginWithoutResult`, version info, path lookup).
- `pkg/types`, `pkg/types/create`: typed CNI result handling + parsing cached JSON into `types.Result`.
- `pkg/utils`: validation of container ID, network name, interface name.
- `pkg/version`: spec version gates (`CHECK` >= 0.4.0, `GC/STATUS` >= 1.1.0).
- stdlib: JSON marshal/unmarshal, file IO, path handling, sorting/filtering cache files.
- **Integration role (containerd context):**
- Vendor library boundary between CRI/runtime networking orchestration and concrete CNI plugin binaries.
- Used to chain plugins in-order for `ADD`/`CHECK`, reverse-order for `DEL`, while preserving previous plugin result semantics (`prevResult`).
- Cache acts as runtime state handoff for later `CHECK`/`DEL` and stale-attachment GC.
- **Risks / edge cases:**
- Cache read failures are often treated as soft-miss (`nil,nil`), which can hide corruption or permission problems.
- `DelNetworkList` may proceed with `cachedResult=nil` after cache decode issues; behavior depends on plugin tolerance.
- `GetCachedAttachments` filters partly by filename pattern first, then by parsed content; malformed files are silently skipped.
- `GCNetworkList` currently returns `nil` if `GetCachedAttachments` errors (drops the error), reducing observability.
- Mixing deprecated runtime `CacheDir` and global `cacheDir` can create unexpected state split.
- **Study notes:**
- Follow call graph: `AddNetworkList -> addNetwork -> buildOneConfig -> invoke`.
- Compare version-gated behavior across `CheckNetwork*`, `DelNetwork*`, `GCNetworkList`, `GetStatusNetworkList`.
- Understand cache schema migration path: current `CNICacheV1` vs legacy raw-result files (`getLegacyCachedResult` fallback).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containernetworking/cni/libcni/conf.go`

- **Purpose:** CNI config discovery and parsing layer. Loads `.conflist` plus optional per-network plugin `.conf` files, parses JSON into `NetworkConfigList`/`PluginConfig`, supports deprecated single-conf compatibility, and provides config mutation (`InjectConf`).
- **Important symbols/configuration:**
- `NetworkConfFromBytes` / `NetworkConfFromFile`: primary list parser/loader.
- `NetworkPluginConfFromBytes` / `NetworkPluginConfsFromFiles`: plugin config parser + filesystem loader.
- `LoadNetworkConf`: directory-level lookup by network name; tries `.conflist` first, then deprecated `.conf` upconversion.
- `ConfFiles`: extension-based directory scan helper.
- `InjectConf`: merges top-level keys into plugin config JSON with non-empty/non-nil guards.
- Config flags parsed from JSON: `disableCheck`, `disableGC`, `loadOnlyInlinedPlugins` (supports bool or `"true"/"false"` strings).
- Version selection logic: from `cniVersions` and `cniVersion`, chooses highest version not greater than `version.Current()`.
- **Dependencies:**
- `pkg/types`: `types.PluginConf` binding.
- `pkg/version`: semantic version comparisons and current supported CNI version.
- stdlib JSON/filesystem/sorting/string helpers.
- **Integration role (containerd context):**
- Produces the config objects consumed by `api.go` execution methods.
- Enables “inlined plugins only” vs “append plugin files from `<dir>/<networkName>/*.conf`” behavior.
- Preserves backward compatibility paths so older config layouts can still run.
- **Risks / edge cases:**
- `ConfFiles` returns `nil,nil` when directory is missing; callers must distinguish “missing” vs “empty.”
- `NetworkConfFromFile` fails hard if no plugins ultimately found (`no plugin configs found`), even if list JSON otherwise parses.
- `readBool` accepts string booleans; invalid strings/types cause parse failure.
- Version filtering silently drops versions above current implementation, which may mask operator intent.
- Deprecated paths (`LoadConf`, `ConfFromBytes`, upconversion) remain active and can complicate behavior debugging.
- **Study notes:**
- Track config assembly order in `NetworkConfFromFile`: parse list -> optional load directory plugins -> enforce non-empty plugin set.
- Review `loadOnlyInlinedPlugins` contract carefully; it changes error behavior when `plugins` key is absent.
- `InjectConf` is central for runtime augmentation (name/version/prevResult/runtimeConfig in `api.go`), so its top-level overwrite semantics matter.

