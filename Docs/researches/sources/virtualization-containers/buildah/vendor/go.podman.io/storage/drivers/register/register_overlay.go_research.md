# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/register/register_overlay.go

Source group: `group-028015-0a5c3077660c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `register_btrfs.go`
- **Purpose:** Conditionally registers the Btrfs storage driver via side-effect import.
- **Important symbols/configuration:**  
  - Build tag: `!exclude_graphdriver_btrfs && linux`  
  - Package: `register`  
  - Blank import: `_ "go.podman.io/storage/drivers/btrfs"`
- **Dependencies:** Relies on `drivers/btrfs` package `init()` logic to self-register in the storage driver registry.
- **Integration role:** Part of the driver-registration bundle used by containers/storage (vendored in Buildah) so Btrfs is available when compiled for Linux and not explicitly excluded.
- **Risks:** Silent dependence on `init()` side effects; mis-set build tags can unexpectedly drop Btrfs support; runtime/kernel/filesystem support is external to this file.
- **Study notes:** Confirm where `register` package is imported and inspect `drivers/btrfs` `init()` for exact registry hooks and error behavior.

## `register_overlay.go`
- **Purpose:** Conditionally registers the Overlay storage driver via side-effect import.
- **Important symbols/configuration:**  
  - Build tag: `!exclude_graphdriver_overlay && linux`  
  - Package: `register`  
  - Blank import: `_ "go.podman.io/storage/drivers/overlay"`
- **Dependencies:** Depends on `drivers/overlay` package initialization to add itself to the driver registry.
- **Integration role:** Ensures overlay driver availability in Linux builds unless disabled at compile time.
- **Risks:** Overlay support can disappear due to build tags alone; behavior is opaque unless tracing `init()` side effects; runtime overlayfs prerequisites are outside compile-time checks.
- **Study notes:** Check overlay driver init registration path and capability checks done at runtime versus compile-time.

## `register_vfs.go`
- **Purpose:** Always registers the VFS storage driver.
- **Important symbols/configuration:**  
  - No build tag (compiled wherever this package is built)  
  - Package: `register`  
  - Blank import: `_ "go.podman.io/storage/drivers/vfs"`
- **Dependencies:** Uses `drivers/vfs` package `init()` side effects for registry insertion.
- **Integration role:** Provides a broadly available fallback driver in the registration set.
- **Risks:** Same side-effect import opacity; if VFS registration fails or changes upstream, this file gives no direct signal.
- **Study notes:** Treat VFS as baseline/fallback during driver selection analysis; inspect selection order in higher-level storage configuration code.

## `register_zfs.go`
- **Purpose:** Conditionally registers the ZFS storage driver on supported OS targets.
- **Important symbols/configuration:**  
  - Build tag: `(!exclude_graphdriver_zfs && linux) || (!exclude_graphdriver_zfs && freebsd) || solaris`  
  - Package: `register`  
  - Blank import: `_ "go.podman.io/storage/drivers/zfs"`
- **Dependencies:** Depends on `drivers/zfs` `init()` for registration side effects.
- **Integration role:** Expands available graphdrivers to ZFS on Linux/FreeBSD (when not excluded) and Solaris.
- **Risks:** Complex build expression can be misread; Solaris branch is unconditional with respect to `exclude_graphdriver_zfs` in this expression, which may be intentional but is worth verifying.
- **Study notes:** Validate tag semantics against project intent and compare with other driver tag patterns for consistency.

