# Research: sources/virtualization-containers/moby/daemon/graphdriver/register/register_fuseoverlayfs.go

Source group: `group-032427-305df7d959a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `register_btrfs.go`
- **Purpose:** Compile-time hook to include/register the `btrfs` graphdriver in Docker/Moby on Linux builds.
- **Important symbols/config:** `//go:build !exclude_graphdriver_btrfs && linux`; blank import `_ "github.com/moby/moby/v2/daemon/graphdriver/btrfs"` relies on package `init()` side effects.
- **Dependencies:** Directly depends on the `btrfs` driver package; no local symbols used.
- **Integration role:** Part of the `register` package fan-in pattern: importing `register` pulls in selected drivers automatically.
- **Risks:** Registration is implicit (side-effect import), so behavior can be missed during refactors; build-tag gating can silently exclude driver in custom builds.
- **Study notes:** Confirm where `register` is imported in daemon startup and how driver priority/selection is resolved at runtime.

## `register_fuseoverlayfs.go`
- **Purpose:** Adds `fuse-overlayfs` graphdriver registration for Linux builds.
- **Important symbols/config:** `//go:build !exclude_graphdriver_fuseoverlayfs && linux`; blank import of `.../graphdriver/fuse-overlayfs`.
- **Dependencies:** `fuse-overlayfs` driver package only.
- **Integration role:** Enables optional userspace overlay driver availability through side-effect registration.
- **Risks:** Build tag exclusion may remove expected fallback driver; side-effect-only import can look unused to unfamiliar readers.
- **Study notes:** Check runtime conditions under which daemon prefers/accepts `fuse-overlayfs` vs `overlay2`.

## `register_overlay2.go`
- **Purpose:** Registers `overlay2`, typically the default Linux graphdriver path.
- **Important symbols/config:** `//go:build !exclude_graphdriver_overlay2 && linux`; blank import of `.../graphdriver/overlay2`.
- **Dependencies:** `overlay2` driver package.
- **Integration role:** Ensures overlay2 is present in the global graphdriver registry when built for Linux.
- **Risks:** If excluded via build tag, many Linux setups lose primary storage backend; failures may appear only at daemon startup.
- **Study notes:** Trace driver probe/selection code to see exact fallback order when `overlay2` is unavailable.

## `register_vfs.go`
- **Purpose:** Always registers `vfs` graphdriver (no build tags in this file).
- **Important symbols/config:** Blank import `_ "github.com/moby/moby/v2/daemon/graphdriver/vfs"`.
- **Dependencies:** `vfs` driver package.
- **Integration role:** Provides a baseline/simple driver registration path (often useful as universal fallback/testing backend).
- **Risks:** Lack of platform build constraints here means portability expectations depend on internals of the imported `vfs` package.
- **Study notes:** Verify whether `vfs` package itself has OS constraints and how often daemon falls back to it in unsupported environments.

## `register_windows.go`
- **Purpose:** Registers Windows graphdrivers through the `windows` graphdriver package.
- **Important symbols/config:** Blank import `_ "github.com/moby/moby/v2/daemon/graphdriver/windows"`; notably no build tag in this file.
- **Dependencies:** `windows` driver package.
- **Integration role:** Keeps registration wiring symmetric with other drivers; actual platform applicability likely handled in imported package/build graph.
- **Risks:** Absence of explicit file-level build tags can be surprising; cross-platform build behavior depends on imported package constraints.
- **Study notes:** Inspect `graphdriver/windows` build tags to confirm non-Windows builds are safely excluded.

## `register_zfs.go`
- **Purpose:** Registers `zfs` graphdriver for Linux and FreeBSD builds.
- **Important symbols/config:** `//go:build (!exclude_graphdriver_zfs && linux) || (!exclude_graphdriver_zfs && freebsd)`; blank import of `.../graphdriver/zfs`.
- **Dependencies:** `zfs` driver package.
- **Integration role:** Adds ZFS backend availability in supported Unix targets through compile-time inclusion.
- **Risks:** Complex build expression increases chance of misconfiguration; exclusion tag removes backend with no runtime warning until driver lookup.
- **Study notes:** Compare with other driver tag patterns to ensure consistent feature-flag behavior across platforms.

