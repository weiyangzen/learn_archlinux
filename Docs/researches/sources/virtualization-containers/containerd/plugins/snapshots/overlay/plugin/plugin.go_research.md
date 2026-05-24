# Research: sources/virtualization-containers/containerd/plugins/snapshots/overlay/plugin/plugin.go

Source group: `group-028620-e4bf7d75ac37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/snapshots/overlay/plugin/plugin.go`

### Purpose
Registers the `overlayfs` snapshotter plugin (Linux-only) with containerd’s plugin registry, translates TOML config into overlay snapshotter options, advertises runtime capabilities, and constructs the snapshotter instance.

### Important symbols / configuration
- `Config` (plugin TOML schema):
  - `root_path`: overrides default plugin root directory.
  - `upperdir_label`: enables `overlay.WithUpperdirLabel`.
  - `sync_remove`: when `false`, enables async cleanup via `overlay.AsynchronousRemove`.
  - `slow_chown`: allows recursive chown fallback if idmapped mounts are unavailable.
  - `mount_options`: passed to overlay mount via `overlay.WithMountOptions(...)`.
- Capability constants:
  - `remap-ids` (`capaRemapIDs`): advertised when ID-mapped mounts are supported.
  - `only-remap-ids` (`capaOnlyRemapIDs`): advertised when `slow_chown` is disabled (strict remap-only behavior).
  - `rebase` (`capaRebase`): advertised only outside user namespaces.
- `init()`:
  - Registers `plugins.SnapshotPlugin` with ID `overlayfs`.
  - `InitFn` sets platform metadata, validates config type, resolves root dir, builds `overlay.Opt` list, sets capabilities/exports, and returns `overlay.NewSnapshotter(...)`.

### Dependencies
- containerd plugin stack:
  - `github.com/containerd/plugin`, `github.com/containerd/plugin/registry`
  - `github.com/containerd/containerd/v2/plugins`
- overlay snapshotter internals:
  - `.../plugins/snapshots/overlay`
  - `.../plugins/snapshots/overlay/overlayutils` (ID-mapped mount support probing)
- environment/runtime:
  - `github.com/moby/sys/userns` (detect user namespace)
  - `github.com/containerd/platforms` (default platform spec)
- stdlib: `errors` for config type mismatch.

### Integration role
Acts as the wiring layer between containerd plugin initialization and the overlay snapshotter implementation:
- Converts static/dynamic environment checks (ID-mapped mount support, userns state) into declared capabilities.
- Exposes snapshotter root path via `ic.Meta.Exports[plugins.SnapshotterRootDir]`.
- Ensures runtime behavior is controlled by config + host feature detection without modifying core snapshotter code.

### Risks / edge cases
- Silent feature downgrade: if `SupportsIDMappedMounts()` errors or returns false, remap capability is not enabled; behavior depends on `slow_chown`.
- Performance risk: enabling `slow_chown` can cause expensive recursive chown operations.
- Semantic mismatch risk: `sync_remove=false` defaults to async remove, which can surprise operators expecting synchronous deletion semantics.
- User namespace constraint: `rebase` capability intentionally absent in userns; consumers must not assume it is always available.

### Study notes
- Key pattern: plugin metadata (`Platforms`, `Capabilities`, `Exports`) is used as a contract for higher layers.
- Capability signaling is conditional and security/runtime-sensitive (kernel features + namespace mode).
- To understand behavior end-to-end, next files to inspect are overlay option handlers (`WithRemapIDs`, `WithSlowChown`, async remove path) and capability consumers.

