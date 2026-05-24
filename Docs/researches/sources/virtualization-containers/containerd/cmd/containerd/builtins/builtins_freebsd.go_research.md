# Research: sources/virtualization-containers/containerd/cmd/containerd/builtins/builtins_freebsd.go

Source group: `group-028320-c463a3b5ce16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/btrfs_linux.go`
- **Purpose**: Conditionally registers the Btrfs snapshotter plugin via side-effect import.
- **Important symbols/config**: Build tag `//go:build !no_btrfs && cgo` gates inclusion to builds that enable Btrfs and CGO.
- **Dependencies**: `github.com/containerd/containerd/v2/plugins/snapshots/btrfs/plugin`.
- **Integration role**: Extends containerd’s available snapshot backends on Linux-capable builds.
- **Risks**: Silent feature absence if built with `no_btrfs` or without CGO; operational mismatch if runtime expects Btrfs support.
- **Study notes**: Blank import means `init()`-time registration only; no direct references in this file.

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/builtins.go`
- **Purpose**: Central baseline registry of core built-in containerd plugins/services.
- **Important symbols/config**: Entire file is blank imports; acts as a curated plugin set.
- **Dependencies**: Core runtime, metadata, content, gc, events, transfer, streaming, gRPC/ttrpc/debug/metrics servers, and many service plugins.
- **Integration role**: Ensures default daemon build has required subsystems pre-registered before startup config resolves plugins.
- **Risks**: Registration is implicit; removing/reordering imports can disable capabilities without compile errors.
- **Study notes**: This file is the primary “always-on” plugin surface; platform/feature variants are layered by sibling files.

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/builtins_freebsd.go`
- **Purpose**: FreeBSD-specific plugin additions.
- **Important symbols/config**: No explicit build tag shown, but `_freebsd.go` file suffix scopes compilation to FreeBSD.
- **Dependencies**: Walking diff plugin and ZFS plugin (`containerd/zfs/v2`).
- **Integration role**: Provides FreeBSD-appropriate diff/snapshot ecosystem.
- **Risks**: Runtime dependency on host ZFS availability/configuration; feature expectations differ from Linux snapshotter set.
- **Study notes**: Platform specialization happens through filename constraints plus side-effect imports.

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/builtins_linux.go`
- **Purpose**: Linux-specific built-in plugin registrations.
- **Important symbols/config**: `_linux.go` file suffix; includes cgroup metrics, Linux diff and snapshotter plugins, runc options type import.
- **Dependencies**: cgroups v1/v2 metrics, erofs/walking diff, blockfile/erofs/native/overlay snapshotters.
- **Integration role**: Adds Linux runtime/storage capabilities expected by most containerd Linux deployments.
- **Risks**: Kernel/filesystem capability mismatches (e.g., overlay/erofs availability) can lead to runtime plugin init failures.
- **Study notes**: This is where major Linux storage backends become discoverable by plugin name.

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/builtins_unix.go`
- **Purpose**: Shared Unix (darwin/freebsd/solaris) plugin registrations outside Linux.
- **Important symbols/config**: Build tag `darwin || freebsd || solaris`.
- **Dependencies**: erofs/walking diff, blockfile/erofs/native snapshotters.
- **Integration role**: Supplies a common non-Linux Unix baseline; complements per-OS files like `builtins_freebsd.go`.
- **Risks**: Overlap/duplication with other OS-specific files can be easy to miss when changing plugin sets.
- **Study notes**: Build constraints are explicit here (unlike suffix-only files), making targeting clearer.

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/builtins_windows.go`
- **Purpose**: Windows-specific plugin registrations.
- **Important symbols/config**: `_windows.go` suffix; blank imports for Windows/LCOW diff and snapshot plugins.
- **Dependencies**: `plugins/diff/lcow`, `plugins/diff/windows`, `plugins/snapshots/lcow`, `plugins/snapshots/windows`.
- **Integration role**: Enables Windows container and LCOW image layer/snapshot handling.
- **Risks**: Behavior differs between native Windows and LCOW paths; unsupported host setup can break expected plugin availability.
- **Study notes**: Mirrors Linux pattern but with Windows storage/diff implementations.

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/cri.go`
- **Purpose**: Conditionally includes CRI support plugins.
- **Important symbols/config**: Build tag `//go:build !no_cri`; imports CRI main plugin plus images/runtime components.
- **Dependencies**: `plugins/cri`, `plugins/cri/images`, `plugins/cri/runtime`.
- **Integration role**: Makes containerd usable as a Kubernetes CRI backend in default builds.
- **Risks**: Building with `no_cri` produces a daemon lacking CRI endpoints, which is a major behavioral change.
- **Study notes**: Split imports suggest CRI is modularized internally, but bundled here for default registration.

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/devmapper_linux.go`
- **Purpose**: Optional devmapper snapshotter registration.
- **Important symbols/config**: Build tag `//go:build !no_devmapper`.
- **Dependencies**: `plugins/snapshots/devmapper/plugin`.
- **Integration role**: Adds devmapper backend when not explicitly disabled.
- **Risks**: Host/device-mapper prerequisites are external; compile-time inclusion does not guarantee runtime usability.
- **Study notes**: Pattern matches other optional feature toggles (`no_*` tags).

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/tracing.go`
- **Purpose**: Optional tracing plugin registration.
- **Important symbols/config**: Build tag `//go:build !no_tracing`.
- **Dependencies**: `pkg/tracing/plugin`.
- **Integration role**: Enables tracing hooks/export pipeline when included.
- **Risks**: Observability expectations can diverge across builds if `no_tracing` is used.
- **Study notes**: Tracing is treated as build-time optional, not always-on core behavior.

### `sources/virtualization-containers/containerd/cmd/containerd/builtins/zfs_linux.go`
- **Purpose**: Optional ZFS plugin registration for Linux builds.
- **Important symbols/config**: Build tag `//go:build !no_zfs`.
- **Dependencies**: `github.com/containerd/zfs/v2/plugin`.
- **Integration role**: Adds ZFS-backed snapshot capability when enabled.
- **Risks**: Runtime dependency on ZFS kernel/userspace environment; can be compiled in but unusable on non-ZFS hosts.
- **Study notes**: Uses external module (`containerd/zfs`) similar to FreeBSD file, indicating shared ZFS plugin packaging across OS targets.

