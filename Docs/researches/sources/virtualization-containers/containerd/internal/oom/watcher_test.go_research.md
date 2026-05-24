# Research: sources/virtualization-containers/containerd/internal/oom/watcher_test.go

Source group: `group-028494-449e013675c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/internal/oom/oom.go`

- **Purpose**: Defines the Linux-only OOM watcher contract for container cgroup v2 memory OOM events.
- **Important symbols**:
  - `EventFunc func(containerID string)`: callback invoked on detected OOM kill.
  - `Interface` with `Add(containerID, pid, fn)` and `Stop(containerID)`.
- **Configuration/API shape**:
  - `Add` currently takes `pid` (not a cgroup manager/path), with TODO noting this is a temporary API due to cgroupsv2 path export limitations.
- **Dependencies**: No imports; this is a pure abstraction layer.
- **Integration role**: Entry-point contract used by concrete watcher implementation (`watcher.go`) and callers that need OOM event hooks.
- **Risks / study notes**:
  - API tightly coupled to live PID-to-cgroup resolution; PID lifecycle/race sensitivity should be understood when integrating.
  - Track upstream cgroupsv2 API changes; TODO suggests future signature change.

---

## FILE: `sources/virtualization-containers/containerd/internal/oom/utils.go`

- **Purpose**: Utility helpers for cgroup v2 path resolution, inotify FD setup, and key-value stats parsing (`memory.events`).
- **Important symbols/config**:
  - `memoryEventNonBlockFD(cgroupPath)`: creates nonblocking inotify FD, watches:
    - `memory.events` for OOM counter changes.
    - `cgroup.events` to notice cgroup lifecycle changes.
  - `getCgroup2Path(pid)`: resolves `/sys/fs/cgroup/<group>` via `cgroupsv2.PidGroupPath` + `VerifyGroupPath`.
  - `readKVStatsFile`, `parseKV`, `parseUint`: parse kernel stats files.
- **Dependencies**:
  - `golang.org/x/sys/unix` for inotify syscalls.
  - `github.com/containerd/cgroups/v3/cgroup2` for group path and format error type.
  - Standard file/path/string/strconv packages.
- **Integration role**: Shared low-level primitives consumed by runtime watcher loop in `watcher.go`.
- **Risks**:
  - Hardcoded cgroup mount root `"/sys/fs/cgroup"` assumes standard layout.
  - `parseUint` coerces negative values to `0`; robust, but can hide unexpected kernel/userland anomalies.
  - Inotify watches are set by path; if cgroup files disappear/recreate, behavior depends on higher-level error handling.
- **Study notes**:
  - TODO indicates duplicate logic from cgroupsv2 package; future upstream helper export could simplify and reduce divergence.

---

## FILE: `sources/virtualization-containers/containerd/internal/oom/watcher.go`

- **Purpose**: Concrete OOM watcher manager and per-container goroutine monitor implementation.
- **Important symbols/flow**:
  - `New() Interface` returns `*oomWatchers`.
  - `oomWatchers`: mutex + `map[string]*watcher`.
  - `Add(cid, pid, fn)`:
    - resolves cgroup path,
    - opens inotify FD,
    - rejects duplicate `cid` (`errdefs.ErrAlreadyExists`),
    - starts watcher goroutine.
  - `watcher.start()` loop:
    - reads inotify events from `eventFD`,
    - re-reads `memory.events`,
    - triggers callback when `oom_kill` counter increases.
  - `watcher.stop()` closes FD and joins goroutine via `errCh`.
- **Dependencies**:
  - `errdefs` for canonical already-exists error.
  - `unix` for inotify event struct sizing.
  - utilities from `utils.go`.
- **Integration role**: Core runtime mechanism translating cgroup file mutations into containerd-level OOM callbacks.
- **Risks**:
  - `Stop` does **not remove** entry from `oomWatchers.watchers`; can leave stale map entries and block re-`Add` for same container ID.
  - Inotify events are not decoded by watch descriptor/type; any readable event prompts full `memory.events` parse (simple but potentially noisy).
  - Error path treats missing `memory.events` as normal termination, but other transient filesystem errors propagate and end watcher.
- **Study notes**:
  - Current logic is cgroup v2-specific and Linux-only (`//go:build linux`).
  - Callback depends on monotonic `oom_kill` counter; no callback for non-kill OOM pressure stats.

---

## FILE: `sources/virtualization-containers/containerd/internal/oom/watcher_test.go`

- **Purpose**: Integration-style test validating watcher receives exactly one OOM kill event when memory-constrained process is killed.
- **Important symbols/config**:
  - Root-only test via `testutil.RequiresRoot`.
  - Skips unless cgroup mode is unified v2 and `dd` exists.
  - Creates cgroup manager at `/sys/fs/cgroup/<test-name>`.
  - Starts `dd if=/dev/zero of=/dev/null bs=20M`, moves pid into cgroup, then sets:
    - `Memory.Max = 15 MiB`
    - `Memory.Swap = 15 MiB`
  - Expects process exit contains `"signal: killed"`.
  - Uses `atomic.Uint64` + `require.Eventually` to assert one callback.
- **Dependencies**:
  - `containerd/cgroups/v3` + `cgroup2`.
  - `containerd/pkg/testutil`.
  - `stretchr/testify` (`assert`, `require`).
- **Integration role**: Verifies end-to-end behavior from cgroup limit enforcement to watcher callback path.
- **Risks**:
  - Environment-sensitive: requires root, cgroup v2, and host/kernel behavior that reliably OOM-kills `dd`.
  - Potentially flaky timing (`Eventually` 30s window) under heavily loaded CI.
- **Study notes**:
  - Test calls `Stop` twice (explicit + deferred) and expects idempotent behavior.
  - Does not currently assert watcher map cleanup/re-add semantics after `Stop`.

