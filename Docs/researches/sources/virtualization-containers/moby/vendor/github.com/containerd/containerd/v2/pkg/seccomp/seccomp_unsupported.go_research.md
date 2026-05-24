# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/seccomp/seccomp_unsupported.go

Source group: `group-033196-4968f06f3442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/seccomp/seccomp.go`
- **Purpose:** Exposes package-level public API `IsEnabled()` for seccomp capability detection, hiding OS-specific implementation behind `isEnabled()`.
- **Important symbols/configuration:** `IsEnabled() bool` is the stable entrypoint; behavior depends on build-selected implementation of `isEnabled`.
- **Dependencies:** No direct imports; compile-time linkage to sibling files in same package.
- **Integration role:** Thin abstraction layer so callers use one function regardless of platform; platform split is handled via Go file selection/build tags.
- **Risks:** None in this wrapper itself; correctness entirely inherits from platform-specific `isEnabled`.
- **Study notes:** This file defines API surface and documentation contract: Linux does runtime kernel capability probing; non-Linux always false.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/seccomp/seccomp_linux.go`
- **Purpose:** Linux implementation of seccomp support detection, including `CONFIG_SECCOMP` and `CONFIG_SECCOMP_FILTER` inference.
- **Important symbols/configuration:**
  - `enabled bool`, `enabledOnce sync.Once`: memoized one-time probe result.
  - `isEnabled() bool`: executes `unix.Prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, 0, 0, 0)` and treats `EINVAL` as “unsupported”.
  - Error semantics are documented inline from `prctl(2)` to justify detection logic.
- **Dependencies:** `sync` (thread-safe once-only init), `golang.org/x/sys/unix` (constants and `Prctl` syscall wrapper).
- **Integration role:** Core runtime probe used by exported `IsEnabled()`, enabling higher container runtime layers to gate seccomp features safely at startup/use time.
- **Risks:**
  - Detection relies on errno contract; kernel behavior changes or unusual errno mapping could affect accuracy.
  - Probe intentionally triggers a failing `prctl`; relies on side-effect-free failure path.
  - Cached result means no re-probe if runtime environment changes (normally acceptable for kernel capability checks).
- **Study notes:** Key design choice: classify only `EINVAL` as “no support”; all other errors imply seccomp/filter support exists but call context (privileges/args) is invalid.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/seccomp/seccomp_unsupported.go`
- **Purpose:** Non-Linux fallback implementation for seccomp detection.
- **Important symbols/configuration:** Build tag `//go:build !linux`; `isEnabled() bool { return false }`.
- **Dependencies:** None.
- **Integration role:** Ensures package compiles cross-platform and preserves API contract (`IsEnabled` available everywhere, false where unsupported).
- **Risks:** Conservative false result may hide hypothetical non-Linux seccomp-like mechanisms, but matches documented intent and avoids false positives.
- **Study notes:** This file is the portability guardrail; Linux-specific probing is cleanly isolated from other targets.

