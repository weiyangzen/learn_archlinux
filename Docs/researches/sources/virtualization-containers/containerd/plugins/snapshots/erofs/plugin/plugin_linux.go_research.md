# Research: sources/virtualization-containers/containerd/plugins/snapshots/erofs/plugin/plugin_linux.go

Source group: `group-028614-ab974fde60a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/snapshots/erofs/plugin/plugin.go`

- **Purpose**
  - Registers the `erofs` snapshotter plugin with containerd’s plugin registry and wires runtime config into snapshotter construction.
  - Defines plugin capabilities/metadata and translates TOML config into `erofs` option functions.

- **Important symbols and configuration**
  - `Config`:
    - `RootPath`: overrides default plugin root directory.
    - `OvlOptions`: overlay mount options for EROFS overlay behavior.
    - `EnableFsverity`: enables fs-verity handling (Linux-oriented).
    - `SetImmutable`: enables immutable flag behavior on layer blobs.
    - `DefaultSize`: parsed via `units.RAMInBytes`; used for writable layer default size.
    - `DmverityMode`: dm-verity mode string (`auto`/`on`/`off` per comment).
  - Capability constants:
    - `capaOnlyRemapIDs = "only-remap-ids"` always advertised.
    - `capaRemapIDs = "remap-ids"` advertised only when kernel/runtime support check passes.
  - `init()` registration:
    - Plugin type `plugins.SnapshotPlugin`, id `"erofs"`.
    - Adds `platforms.DefaultSpec()` to metadata platforms.
    - Exports `plugins.SnapshotterRootDir`.
    - Adds `"rebase"` capability.
    - Returns `erofs.NewSnapshotter(root, opts...)`.

- **Dependencies**
  - Containerd/plugin framework: `github.com/containerd/plugin`, `registry`, `plugins`.
  - EROFS implementation package: `.../plugins/snapshots/erofs`.
  - Platform metadata: `github.com/containerd/platforms`.
  - Size parsing: `github.com/docker/go-units`.
  - Build-split helper `supportsIDMappedMounts()` from sibling files.

- **Integration role**
  - Acts as adapter layer between containerd plugin lifecycle and EROFS snapshotter internals.
  - Encodes host capability probing into advertised plugin capabilities and option selection.
  - Ensures plugin metadata (`Platforms`, `Exports`, `Capabilities`) is consistent with chosen options.

- **Risks / edge cases**
  - Mis-typed config object causes hard init failure (`invalid erofs configuration`).
  - Invalid `default_size` string aborts plugin startup.
  - `DmverityMode` is passed through without local validation; invalid values likely fail deeper or cause unexpected behavior depending on `erofs.WithDmverityMode`.
  - ID-mapped mount probe failures are silently ignored for feature enablement (`err != nil` just means no `WithRemapIDs`), which may hide diagnostics.

- **Study notes**
  - Compare this option wiring with other snapshotter plugins for consistency in capability semantics.
  - Trace `erofs.With*` and `erofs.NewSnapshotter` to understand actual behavior of fs-verity/immutable/dm-verity toggles.
  - Check how containerd consumes `only-remap-ids` vs `remap-ids` capability labels.

### `sources/virtualization-containers/containerd/plugins/snapshots/erofs/plugin/plugin_linux.go`

- **Purpose**
  - Linux-specific implementation of `supportsIDMappedMounts()`.

- **Important symbols**
  - `supportsIDMappedMounts() (bool, error)` delegates directly to `overlayutils.SupportsIDMappedMounts()`.

- **Dependencies**
  - `overlayutils` from containerd overlay snapshotter code.

- **Integration role**
  - Provides OS-conditional capability probing used by `plugin.go` during plugin init.
  - Keeps Linux probing logic isolated behind a shared function signature.

- **Risks / edge cases**
  - Any probing behavior/regressions in overlay utils directly affect EROFS capability advertisement.
  - Error propagation is returned to caller, but caller currently treats errors as “feature unavailable” rather than fatal.

- **Study notes**
  - Review `overlayutils.SupportsIDMappedMounts()` implementation for kernel/fs requirements and caching behavior.

### `sources/virtualization-containers/containerd/plugins/snapshots/erofs/plugin/plugin_other.go`

- **Purpose**
  - Non-Linux fallback implementation of `supportsIDMappedMounts()`.

- **Important symbols**
  - `supportsIDMappedMounts() (bool, error)` always returns `(false, nil)`.

- **Dependencies**
  - None beyond standard build-tag selection.

- **Integration role**
  - Ensures cross-platform compilation while preventing Linux-only remap capability from being advertised on unsupported OSes.

- **Risks / edge cases**
  - No diagnostics on non-Linux: behavior is intentionally silent and always disabled.
  - If future non-Linux platforms gain support, this stub must be revisited.

- **Study notes**
  - Confirms plugin’s portability strategy: compile everywhere, enable advanced mount features only where explicitly probed/supported.

