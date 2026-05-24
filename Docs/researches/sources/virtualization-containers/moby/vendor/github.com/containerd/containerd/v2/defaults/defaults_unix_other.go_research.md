# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/defaults/defaults_unix_other.go

Source group: `group-033169-8a40c3cf72cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/defaults/defaults.go`
- Purpose: Defines cross-platform baseline constants for containerd gRPC message limits and namespace label keys used to resolve default runtime/snapshotter/sandboxer.
- Important symbols/configuration: `DefaultMaxRecvMsgSize`, `DefaultMaxSendMsgSize` (both `16 << 20` = 16 MiB), `DefaultRuntimeNSLabel`, `DefaultSnapshotterNSLabel`, `DefaultSandboxerNSLabel`, `DefaultSandboxer` (`"shim"`).
- Dependencies: No imports; pure constant definitions.
- Integration role: Shared by client/server code paths that need consistent default labels and API message size bounds independent of OS.
- Risks: Hardcoded 16 MiB limits can reject large payloads if callers expect larger transfers; label key mismatches across components would break default resolution behavior.
- Study notes: This file sets “global” defaults; OS-specific defaults are split into sibling files with build tags.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/defaults/defaults_darwin.go`
- Purpose: Supplies Darwin-specific defaults for runtime, paths, snapshotter, and differ.
- Important symbols/configuration: `DefaultRuntime="io.containerd.nerdbox.v1"`, socket/debug/fifo paths under `/var/run/containerd`, `DefaultSnapshotter="erofs"`, `DefaultStateDir="/var/run/containerd"`, `DefaultDiffer="erofs"`.
- Dependencies: No imports; compile-time constants only.
- Integration role: Selected when building for macOS; overrides generic Unix path/runtime assumptions with Darwin-compatible values.
- Risks: Strong dependency on `erofs` and `nerdbox` plugin availability; absent plugins would cause runtime/snapshot operations to fail.
- Study notes: Comments explicitly justify `erofs` due to Darwin mount limitations.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/defaults/defaults_freebsd.go`
- Purpose: FreeBSD-specific runtime default.
- Important symbols/configuration: `DefaultRuntime="wtf.sbk.runj.v1"`.
- Dependencies: No imports.
- Integration role: Minimal OS override, likely combined with Unix/non-Linux defaults from other files for paths and snapshotter.
- Risks: Runtime name is very specific; missing `runj` runtime plugin would block container start.
- Study notes: Only runtime is specialized here, indicating FreeBSD reuses most other Unix defaults.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/defaults/defaults_linux.go`
- Purpose: Linux-specific defaults for endpoints, runtime, snapshotter, state, and differ.
- Important symbols/configuration: `/run/containerd/*` for address/debug/fifo/state, `DefaultRuntime="io.containerd.runc.v2"`, `DefaultSnapshotter="overlayfs"`, `DefaultDiffer="walking"`.
- Dependencies: No imports.
- Integration role: Primary defaults for Linux containerd deployments, aligning with common `runc` + `overlayfs` stack.
- Risks: `overlayfs` may be unavailable in some kernel/filesystem setups; build-target-based defaults can be wrong for atypical runtime environments.
- Study notes: Uses `/run` (not `/var/run`) and expects modern Linux runtime plugins.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/defaults/defaults_unix.go`
- Purpose: Unix-wide defaults for config and persistent root paths.
- Important symbols/configuration: `DefaultConfigDir="/etc/containerd"`, `DefaultRootDir="/var/lib/containerd"`, `DefaultConfigIncludePattern="/etc/containerd/conf.d/*.toml"`.
- Dependencies: Build-tag constrained (`//go:build unix`), no imports.
- Integration role: Shared baseline for all Unix targets; OS-specific files layer additional runtime/address/state values.
- Risks: Fixed absolute paths may conflict with custom packaging or rootless layouts if not overridden.
- Study notes: This is the main source of persistent-data and config-directory defaults on Unix.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/defaults/defaults_unix_other.go`
- Purpose: Fallback Unix defaults for non-Linux, non-Darwin targets.
- Important symbols/configuration: Build tag `unix && !linux && !darwin`; `/var/run/containerd/*` address/debug/fifo/state, `DefaultSnapshotter="native"`, `DefaultDiffer="walking"`.
- Dependencies: No imports.
- Integration role: Supplies generic Unix runtime environment defaults when no dedicated OS file exists.
- Risks: `native` snapshotter is typically slower/lower-featured than `overlayfs`; assumptions about `/var/run` and plugin availability may not fit every Unix variant.
- Study notes: Works as catch-all OS profile; complements `defaults_unix.go`.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/defaults/defaults_windows.go`
- Purpose: Windows-specific defaults including dynamic directory paths via environment variables and named-pipe endpoints.
- Important symbols/configuration: `DefaultRootDir`, `DefaultStateDir` from `ProgramData`; `DefaultConfigDir` and include pattern from `programfiles`; pipes `\\.\pipe\containerd-containerd` and `\\.\pipe\containerd-debug`; `DefaultDiffer="windows"`, `DefaultRuntime="io.containerd.runhcs.v1"`, `DefaultSnapshotter="windows"`, `DefaultFIFODir=""`.
- Dependencies: Imports `os`, `path/filepath`; uses runtime env lookup (`os.Getenv`) and path joining.
- Integration role: Non-const `var` defaults allow environment-sensitive location resolution on Windows at init time.
- Risks: Environment variable casing/availability (`ProgramData` vs `programfiles`) can produce empty or unexpected paths; mixed separator use in include pattern may be brittle.
- Study notes: This is the only file using variables (not pure consts), due to host-environment path derivation needs.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/defaults/doc.go`
- Purpose: Package documentation entrypoint describing `defaults` as common client/server defaults for containerd interactions.
- Important symbols/configuration: Package-level doc comment only.
- Dependencies: None.
- Integration role: Provides Go doc context; no runtime behavior.
- Risks: None operational.
- Study notes: Confirms intended scope: shared defaults, not policy enforcement by itself.

