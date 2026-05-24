# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/systemd/systemd_unsupported.go

Source group: `group-027933-1a22af27b105`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/systemd/systemd_linux.go`

- **Purpose:** Linux-specific helpers for interacting with systemd scopes, mainly to place long-lived/rootless helper processes (pause/slirp4netns) into dedicated transient scopes so they are not torn down with container scopes.
- **Important symbols/config:**
  - `RunsOnSystemd()` caches (`sync.Once`) whether `/run/systemd/system` exists.
  - `RunUnderSystemdScope(pid, slice, unitName)` creates/replaces a transient systemd scope with properties:
    - `Slice=<slice>`
    - `PIDs=[pid]`
    - `Delegate=true`
    - `DefaultDependencies=false`
  - `MovePauseProcessToScope(pausePidPath)` retries up to 10 times with randomized unit names `podman-pause-<hex>.scope`.
  - `MoveRootlessNetnsSlirpProcessToUserSlice(pid)` uses randomized `rootless-netns-<hex>.scope`.
  - Error softening:
    - Missing pid file => ignored in `moveProcessPIDFileToScope`.
    - DBus `UnixProcessIdUnknown` => treated as non-fatal (process already gone).
    - If transient unit exists, fallback moves PID into existing cgroup via `cgroups.MoveUnderCgroup`.
- **Dependencies:**
  - `github.com/coreos/go-systemd/v22/dbus` for systemd DBus API.
  - `github.com/godbus/dbus/v5` for DBus variants/error typing.
  - Podman common/storage packages: `cgroups`, `unshare`.
  - `logrus` for warnings/errors.
- **Integration role:** Bridges container/runtime process lifecycle and host user/system systemd manager. Rootless path uses `cgroups.UserConnection(rootlessUID)`; rootful path opens system bus DBus connection.
- **Risks/edge cases:**
  - `strconv.ParseUint(string(data), 10, 0)` is strict; pid files with trailing newline/whitespace can fail parsing.
  - `MovePauseProcessToScope` swallows failure except logs; caller gets no error signal.
  - Potential block on `<-ch` waiting for systemd job completion; depends on DBus behavior.
  - Randomized scope names reduce collisions but can leave many transient scopes over time depending on cleanup behavior.
- **Study notes:**
  - This file is defensive around process races and pre-existing scopes, indicating production issues with short-lived helper PIDs.
  - `DefaultDependencies=false` and `Delegate=true` are deliberate for cgroup delegation semantics in container runtimes.
  - Behavior is explicitly tuned for cgroup/systemd environments and degrades to warnings for non-critical helper moves.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/systemd/systemd_unsupported.go`

- **Purpose:** Non-Linux stub implementation for API compatibility.
- **Important symbols/config:**
  - Build tag `//go:build !linux`.
  - `RunsOnSystemd()` always `false`.
  - `MovePauseProcessToScope(...)` is a no-op.
  - `RunUnderSystemdScope(...)` returns explicit unsupported error.
- **Dependencies:** Only stdlib `errors`.
- **Integration role:** Keeps cross-platform builds compiling while preventing accidental Linux/systemd behavior on unsupported OSes.
- **Risks/edge cases:**
  - Callers that do not branch on OS may get runtime unsupported errors from `RunUnderSystemdScope`.
  - Pause process scope move silently does nothing on non-Linux, by design.
- **Study notes:** Clear platform split; same package API is preserved, enabling conditional behavior without scattering build tags across call sites.

