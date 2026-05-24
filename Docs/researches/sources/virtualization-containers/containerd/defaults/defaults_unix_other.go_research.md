# Research: sources/virtualization-containers/containerd/defaults/defaults_unix_other.go

Source group: `group-028429-5642f275d92d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/defaults/defaults.go`
- **Purpose:** Cross-platform baseline constants for gRPC limits and namespace-level default-selection labels.
- **Important symbols/configuration:**
  - `DefaultMaxRecvMsgSize`, `DefaultMaxSendMsgSize` = `16 << 20` (16 MiB)
  - Namespace labels: `containerd.io/defaults/runtime`, `.../snapshotter`, `.../sandboxer`
  - `DefaultSandboxer = "shim"`
- **Dependencies:** None (pure constants).
- **Integration role:** Used by client/server code to enforce message size defaults and resolve per-namespace runtime/snapshotter/sandboxer overrides.
- **Risks:** 16 MiB may be too low/high depending on workload; label key changes would break config/metadata conventions; typo in comment (`sandboxcr`) hints minor docs drift.
- **Study notes:** Track where label lookups happen to understand precedence between namespace labels, config file defaults, and CLI flags.

### `sources/virtualization-containers/containerd/defaults/defaults_darwin.go`
- **Purpose:** Darwin-specific runtime and path defaults.
- **Important symbols/configuration:**
  - `DefaultRuntime = "io.containerd.nerdbox.v1"`
  - Socket/debug/FIFO/state under `/var/run/containerd/...`
  - `DefaultSnapshotter = "erofs"`, `DefaultDiffer = "erofs"` (chosen due to mount limitations on Darwin)
- **Dependencies:** None (constants).
- **Integration role:** Selected by Go OS build targeting `darwin`; ensures macOS clients/daemon use compatible runtime/storage pipeline.
- **Risks:** Runtime/plugin ID availability is environment-dependent; `/var/run` expectations can differ in rootless/nonstandard setups.
- **Study notes:** Verify where `erofs` support is implemented and what fallback behavior exists if plugin not present.

### `sources/virtualization-containers/containerd/defaults/defaults_freebsd.go`
- **Purpose:** FreeBSD-specific runtime default only.
- **Important symbols/configuration:** `DefaultRuntime = "wtf.sbk.runj.v1"`.
- **Dependencies:** None.
- **Integration role:** Overrides runtime choice on FreeBSD builds while other defaults come from shared unix/other files.
- **Risks:** Hard dependency on `runj` plugin naming/availability.
- **Study notes:** Check FreeBSD path defaults from `defaults_unix.go` + `defaults_unix_other.go` for full effective config set.

### `sources/virtualization-containers/containerd/defaults/defaults_linux.go`
- **Purpose:** Linux-specific defaults for sockets, runtime, snapshotter, state, and differ.
- **Important symbols/configuration:**
  - Paths under `/run/containerd/...`
  - `DefaultRuntime = "io.containerd.runc.v2"`
  - `DefaultSnapshotter = "overlayfs"`
  - `DefaultDiffer = "walking"`
- **Dependencies:** None.
- **Integration role:** Main default profile for common Linux deployments; likely the dominant production path.
- **Risks:** `overlayfs` and `runc` assumptions may fail on constrained kernels/distros; `/run` path assumptions can clash with custom service layouts.
- **Study notes:** Compare with daemon config schema to see how these defaults are overridden and validated.

### `sources/virtualization-containers/containerd/defaults/defaults_unix.go`
- **Purpose:** Unix-wide shared defaults for config and persistent root directories.
- **Important symbols/configuration:**
  - `DefaultConfigDir = "/etc/containerd"`
  - `DefaultRootDir = "/var/lib/containerd"`
  - `DefaultConfigIncludePattern = "/etc/containerd/conf.d/*.toml"`
- **Dependencies:** Build tag `//go:build unix`.
- **Integration role:** Provides common baseline across Unix targets; combined with OS-specific files for full default set.
- **Risks:** Assumes standard FHS-style filesystem; include-glob behavior depends on loader implementation.
- **Study notes:** Confirm merge/load order for `conf.d/*.toml` to understand override semantics.

### `sources/virtualization-containers/containerd/defaults/defaults_unix_other.go`
- **Purpose:** Unix defaults for non-Linux, non-Darwin targets.
- **Important symbols/configuration:**
  - Build tag `unix && !linux && !darwin`
  - `/var/run/containerd/...` paths
  - `DefaultSnapshotter = "native"`, `DefaultDiffer = "walking"`
- **Dependencies:** Build constraints only.
- **Integration role:** Fills gap platforms (e.g., BSD variants other than explicit Darwin/Linux files) with conservative storage defaults.
- **Risks:** `native` snapshotter may have performance/space tradeoffs vs CoW snapshotters; platform compatibility may vary.
- **Study notes:** Determine which GOOS targets actually compile this file in current CI matrix.

### `sources/virtualization-containers/containerd/defaults/defaults_windows.go`
- **Purpose:** Windows-specific defaults, including env-derived dirs and named pipes.
- **Important symbols/configuration:**
  - `DefaultRootDir`, `DefaultStateDir` from `ProgramData`
  - `DefaultConfigDir`, include pattern from `programfiles`
  - Pipes: `\\.\pipe\containerd-containerd`, `\\.\pipe\containerd-debug`
  - `DefaultRuntime = "io.containerd.runhcs.v1"`, `DefaultSnapshotter = "windows"`, `DefaultDiffer = "windows"`
  - `DefaultFIFODir = ""` (unused)
- **Dependencies:** `os.Getenv`, `filepath.Join`.
- **Integration role:** Only file in package using runtime-evaluated vars (`var` not `const`), providing Windows path and transport conventions.
- **Risks:** Case choice in env vars (`ProgramData` vs `programfiles`) relies on Windows env behavior; missing env vars could produce relative/empty-derived paths.
- **Study notes:** Check startup validation for empty/malformed computed paths; verify whether config dir fallback exists.

### `sources/virtualization-containers/containerd/defaults/doc.go`
- **Purpose:** Package-level documentation for `defaults`.
- **Important symbols/configuration:** Declares intent: defaults usable by both client-side and server-side code.
- **Dependencies:** None.
- **Integration role:** Documentation anchor; clarifies package scope without adding runtime behavior.
- **Risks:** Minimal; potential for docs lag vs actual constants.
- **Study notes:** Keep this description aligned if defaults package broadens beyond “common defaults.”

