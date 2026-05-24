# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/csi/plugin/manager_deprecated.go

Source group: `group-033770-4215efaadd16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/csi/plugin/manager.go`

- **Purpose**
  - Provides a thread-safe CSI plugin registry/loader for a swarm node.
  - Lazily initializes `NodePlugin` instances and aggregates per-plugin `NodeCSIInfo`.

- **Important symbols/config**
  - `DockerCSIPluginCap = "csinode"`: filters Docker-managed plugins to CSI node-capable ones.
  - `Manager` interface: `Get(name)` and `NodeInfo(ctx)`.
  - `pluginManager` fields: `plugins` cache, `pluginsMu` mutex, `newNodePluginFunc` (test seam), `secrets`, `pg plugin.Getter`.
  - `getPlugin(name)`: core lazy-load path; requires lock held.

- **Dependencies**
  - Swarm API: `api.NodeCSIInfo`.
  - Docker/swarm plugin system: `node/plugin.Getter`, `plugin.AddrPlugin`.

- **Integration role**
  - Bridges plugin discovery (`Getter`) to runtime CSI operations (`NodePlugin`).
  - Ensures CSI node plugins are instantiated once and reused.
  - `NodeInfo` preloads all currently discovered CSI plugins, then calls `NodeGetInfo` on cached plugins.

- **Risks / caveats**
  - `NodeInfo` holds `pluginsMu` across plugin discovery + RPC calls (`NodeGetInfo`), creating lock contention/blocking risk (explicit TODO present).
  - `NodeInfo` ignores errors from `pm.getPlugin(plugin.Name())`; failed initializations are silently skipped later.
  - No cache eviction for removed plugins (explicit TODO), so stale entries can accumulate.

- **Study notes**
  - Good place to refactor toward lock minimization (copy plugin refs under lock, then call RPC unlocked).
  - Behavior relies on plugin names being stable cache keys.


## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/csi/plugin/manager_deprecated.go`

- **Purpose**
  - Backward-compatibility shim for older symbol names.

- **Important symbols/config**
  - `type PluginManager = Manager` (type alias).
  - `var NewPluginManager = NewManager` (constructor alias).
  - Both marked deprecated.

- **Dependencies**
  - Internal only; depends on current `Manager`/`NewManager` definitions.

- **Integration role**
  - Prevents breakage in downstream packages importing legacy identifiers.

- **Risks / caveats**
  - Minimal runtime risk; main concern is long-tail API surface maintenance.

- **Study notes**
  - Confirms migration path: replace `PluginManager`/`NewPluginManager` with `Manager`/`NewManager`.


## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/csi/plugin/plugin.go`

- **Purpose**
  - Implements CSI node-side operations for one plugin instance: connect/probe, discover capabilities, stage/publish/unpublish/unstage volumes, and expose node info.

- **Important symbols/config**
  - Interfaces:
    - `SecretGetter`: fetches swarm secrets by ID.
    - `NodePlugin`: runtime contract used by manager.
  - Core struct: `nodePlugin` with plugin identity/socket, `volumeMap`, staging capability flag, gRPC clients.
  - Paths:
    - `TargetStagePath = "/data/staged"`
    - `TargetPublishPath = "/data/published"`
    - Helpers `stagePath(v)` / `publishPath(v)` join with `VolumeAssignment.ID`.
  - Connection/init:
    - `connect()` uses `grpc.DialContext(..., grpc.WithInsecure())`, creates CSI identity/node clients, then `init()`.
    - `init()` does `Probe()` readiness check and `NodeGetCapabilities()`, sets `np.staging` when `STAGE_UNSTAGE_VOLUME` is advertised.
  - Volume state tracking:
    - `volumeMap map[string]*volumePublishStatus`, guarded by `mu`.
    - Tracks staged path, published flag/path per `req.ID`.

- **Dependencies**
  - CSI proto client: `github.com/container-storage-interface/spec/lib/go/csi`.
  - gRPC/status: `grpc`, `codes`, `status`.
  - SwarmKit types/utilities: `api.VolumeAssignment`, `api.NodeCSIInfo`, `internal/csi/capability`, `log`, `node/plugin`.

- **Integration role**
  - Acts as adapter from swarm volume assignments to CSI Node RPCs.
  - Injected into `pluginManager` cache and called by higher-level agent workflows.
  - Secret material is transformed from swarm secrets into CSI request secret map.

- **Risks / caveats**
  - Secret retrieval errors in `makeSecrets()` are ignored (`value, _ := ...`), which can cause silent auth/mount failures.
  - `volumeMap` is in-memory only (explicit TODO about persistence), so node restart loses stage/publish state.
  - Potential logic issue in `NodeUnstageVolume`: if map entry exists and not published, function returns early and may skip `NodeUnstageVolume` RPC.
  - Uses `grpc.WithInsecure()` (common for local Unix sockets but still security-sensitive if transport assumptions change).
  - `NodeInfo` conversion helper `makeNodeInfo()` assumes non-nil CSI response input.

- **Study notes**
  - Distinguish `req.ID` (assignment key for local tracking paths) vs `req.VolumeID` (CSI volume identifier sent over RPC).
  - Capability gating (`np.staging`) materially changes workflow correctness: stage required only for plugins advertising stage/unstage.
  - `GetPublishedPath()` returns host-visible path via `scopePath(...)`, important for mount propagation semantics.

