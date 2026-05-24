# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/systemd/systemd_unsupported.go

Source group: `group-035653-1d95749a86d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/systemd/systemd_linux.go`

### Purpose
Linux-specific systemd integration for Podman common code:
- Detect whether host booted with systemd.
- Move selected processes (pause/slirp rootless helpers) into dedicated systemd scopes.
- Create/start transient systemd scope units and fall back to direct cgroup move in some failure paths.

### Important Symbols / Configuration
- `RunsOnSystemd()`:
  - One-time cached check via `sync.Once`.
  - Uses `/run/systemd/system` directory existence (`sd_booted`-style heuristic).
- `MoveRootlessNetnsSlirpProcessToUserSlice(pid int) error`:
  - Generates random scope name `rootless-netns-<hex>.scope`.
  - Moves process into `user.slice`.
- `MovePauseProcessToScope(pausePidPath string)`:
  - Reads pause PID from file and retries up to 10 times with random `podman-pause-<hex>.scope`.
  - Logs warnings (does not return error), including systemd/cgroup2 context checks.
- `RunUnderSystemdScope(pid, slice, unitName)`:
  - Rootless: connects through `cgroups.UserConnection(uid)`.
  - Rootful: connects with `go-systemd` dbus connection.
  - Starts transient unit with properties:
    - `Slice`
    - `PIDs` (target pid)
    - `Delegate=true`
    - `DefaultDependencies=false`
  - If `StartTransientUnit` fails, tries `GetUnitTypeProperties(..., "Scope")` and `cgroups.MoveUnderCgroup(...)` fallback.
- `moveProcessToScope(...)`:
  - Suppresses DBus error `org.freedesktop.DBus.Error.UnixProcessIdUnknown` (PID already gone).

### Dependencies
- DBus/systemd:
  - `github.com/coreos/go-systemd/v22/dbus`
  - `github.com/godbus/dbus/v5`
- Podman/common internals:
  - `go.podman.io/common/pkg/cgroups`
  - `go.podman.io/storage/pkg/unshare`
- Logging: `github.com/sirupsen/logrus`
- Stdlib: context, rand, os, strconv, sync, fmt.

### Integration Role
Bridges Podman process lifecycle and systemd cgroup management, especially for rootless operation where helper/pause processes must survive container teardown by residing in separate scopes under `user.slice`.

### Risks / Edge Cases
- PID file parsing is strict; trailing newline/spaces would fail `ParseUint` (input must be clean numeric text).
- `MovePauseProcessToScope` is best-effort only (logs instead of surfacing errors), so failures may be silent to callers.
- Random scope naming avoids collisions but can leave many transient scopes if churn is high.
- Blocking on `<-ch` from `StartTransientUnitContext` assumes job notification arrives; behavior depends on dbus/systemd responsiveness.

### Study Notes
- Key reliability behavior is in fallback path: failed transient-unit start may still succeed by cgroup move if existing scope is discoverable.
- Rootless/rootful branch in `RunUnderSystemdScope` is central to understanding behavior differences across execution modes.
- Warning path intentionally gates some logs on `RunsOnSystemd()` to reduce noise on non-systemd systems.

---

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/systemd/systemd_unsupported.go`

### Purpose
Non-Linux stub implementation matching the same package API while explicitly disabling systemd scope features.

### Important Symbols / Configuration
- Build tag: `//go:build !linux`
- `RunsOnSystemd() bool` always `false`.
- `MovePauseProcessToScope(...)` is a no-op.
- `RunUnderSystemdScope(...)` returns fixed error: not supported on this OS.

### Dependencies
- Only stdlib `errors`.

### Integration Role
Provides compile-time portability for callers that import `systemd` helpers across platforms without scattering platform checks throughout higher-level code.

### Risks / Edge Cases
- Caller code that ignores `RunUnderSystemdScope` errors may assume behavior that never occurs on non-Linux.
- No-op `MovePauseProcessToScope` means lifecycle semantics differ by OS (expected but important for tests).

### Study Notes
- This file defines the contract baseline for unsupported platforms: safe to call, but no systemd functionality.
- Useful for identifying which higher-level paths must remain Linux-conditional if strict behavior is required.

