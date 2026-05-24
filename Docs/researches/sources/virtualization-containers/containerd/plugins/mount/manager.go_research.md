# Research: sources/virtualization-containers/containerd/plugins/mount/manager.go

Source group: `group-028574-4c104155e118`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/plugins/mount/manager.go`

### Purpose
Registers containerd’s `"bolt"` mount manager plugin and wires it at startup: loads dependencies, prepares state directories, opens BoltDB metadata storage, builds a mount manager instance, optionally runs startup sync, and registers GC collection support.

### Important symbols / configuration
- `init()` + `registry.Register(...)`: plugin registration entrypoint.
- `Type: plugins.MountManagerPlugin`, `ID: "bolt"`: identifies this implementation.
- `Requires`: `MetadataPlugin`, `MountHandlerPlugin`.
- `InitFn(ic *plugin.InitContext)`: full plugin bootstrap logic.
- Mount handler options:
  - `ic.GetByType(plugins.MountHandlerPlugin)` and `manager.WithMountHandler(...)`.
- Filesystem layout:
  - `root := ic.Properties[plugins.PropertyStateDir]`
  - `targets := filepath.Join(root, "t")` (created `0700`)
  - `metadb := filepath.Join(root, "mounts.db")` (opened `0600`)
- Allowed roots:
  - `manager.WithAllowedRoot(filepath.Dir(ic.Properties[plugins.PropertyRootDir]))`
- Optional sync path:
  - Type assertion `interface{ Sync(context.Context) error }`
  - Starts writable Bolt tx, injects into context via `boltutil.WithTransaction`, runs `sync.Sync` in goroutine, commit/rollback, and gates startup with `ic.RegisterReadiness()`.
- Optional GC integration:
  - If `mm` satisfies `metadata.Collector`, register via `md.(*metadata.DB).RegisterCollectibleResource(metadata.ResourceMount, collector)`.

### Dependencies
- External: `go.etcd.io/bbolt` for persistence/transactions.
- containerd internals:
  - plugin framework: `plugin`, `registry`, `plugins`
  - metadata + transaction helpers: `metadata`, `boltutil`
  - mount subsystem: `mount`, `manager`
  - logging: `github.com/containerd/log`
- OS/path packages: `os`, `filepath`.

### Integration role
Acts as the bridge between containerd plugin runtime and mount state management:
- Converts discovered mount-handler plugins into manager options.
- Persists mount metadata in state dir DB.
- Coordinates startup readiness with mount-state reconciliation.
- Hooks mount resources into metadata collection/GC flow when supported.

### Risks / caveats
- Startup sync is async in a goroutine; readiness is managed, but failures only log and rollback (no hard init failure once manager is created).
- Hard type assertions (`v.(mount.Handler)`, `md.(*metadata.DB)`) can panic if plugin contracts are violated.
- Config flexibility is limited; code has TODOs for overriding root/targets and adding extra allowed roots.
- Allowed root derived from `filepath.Dir(PropertyRootDir)` may be broader/narrower than desired in some deployments.

### Study notes
- Follow-up files to inspect for behavior details: `core/mount/manager` (DB schema, `Sync`, handler execution), mount handler plugins, and metadata collector implementations.
- Important startup ordering concept: plugin readiness is delayed until sync goroutine completes (`RegisterReadiness`), not until `InitFn` return.


