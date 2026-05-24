# Research: sources/virtualization-containers/moby/internal/testutil/daemon/daemon_freebsd.go

Source group: `group-032766-328bc2861074`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/container.go`
- **Purpose:** Test helper to list currently running container IDs from a daemon under test.
- **Important symbols/config:** `(*Daemon).ActiveContainers(ctx, t)`; uses `ContainerListOptions{}` and extracts `list.Items[i].ID`.
- **Dependencies:** `github.com/moby/moby/client`, `gotest.tools/v3/assert`.
- **Integration role:** Small convenience wrapper used by integration tests to assert runtime container state.
- **Risks:** Ignores passed `ctx` and uses `context.Background()` for API call, so caller cancellation/deadline is lost.
- **Study notes:** Pattern matches other helpers: create client via `NewClientT`, assert hard on error, return typed slice.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/daemon.go`
- **Purpose:** Core test daemon harness: create daemon state dirs, start/stop `dockerd`, build clients, inspect logs, reload config, load images, query info, and cleanup.
- **Important symbols/config:**
  - `Daemon` struct: lifecycle/process fields (`cmd`, `Wait`, `logFile`), runtime config (`storageDriver`, `dockerdBinary`, `usernsRemap`, rootless fields), swarm fields, cached info.
  - Constructors: `NewDaemon`, `New` (env-driven defaults, rootless handling, OOM score adjustment).
  - Startup path: `Start`, `StartWithError`, `StartWithLogFile` (arg synthesis, ping loop on `/_ping`, `queryRootDir`).
  - Shutdown path: `StopWithError`, `Kill`, `Signal`, `DumpStackAndQuit`.
  - Diagnostics: `TailLogs`, `ScanLogs`, matcher helpers, `PollCheckLogs`.
  - Mutation/ops: `ReloadConfig`, `SetEnvVar`, `LoadImage`, `TamperWithContainerConfig`.
- **Dependencies:** stdlib process/network/fs packages; Moby client and API types; `go-connections` (`sockets`, `tlsconfig`); test infra (`assert`, `poll`); internal request/tail/ioutils/container packages.
- **Integration role:** Central orchestration layer that all daemon-based integration tests build on; abstracts platform/process complexity and enforces test-oriented defaults.
- **Risks:**
  - `ActiveContainers`-style context loss appears elsewhere (`context.Background()/TODO` in some calls), reducing cancellation control.
  - `SetEnvVar`: `idx > 0` should likely be `>= 0`; index `0` never updated, causing duplicate env entries.
  - `queryRootDir` can return `("", nil)` when `/info` status is non-200 but body read succeeds.
  - In startup loop, `defer rcancel()` inside loop defers until function return; repeated iterations accumulate timers/resources.
  - Cleanup intentionally removes selective subdirs, so artifacts can linger by design.
- **Study notes:** This file defines the behavioral contract of test daemons (defaults, retry behavior, failure semantics); downstream helpers (`swarm`, `service`, `node`, `plugin`) assume these invariants.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/daemon_freebsd.go`
- **Purpose:** FreeBSD-specific stubs/behavior.
- **Important symbols/config:** no-op `cleanupNetworkNamespace`; `CgroupNamespace` hard-asserts unsupported.
- **Dependencies:** `gotest.tools/v3/assert`.
- **Integration role:** Build-tag specialization to keep shared test API compiling on FreeBSD.
- **Risks:** Tests calling `CgroupNamespace` on FreeBSD will fail by design.
- **Study notes:** Explicitly documents unsupported cgroup namespace semantics for this platform.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/daemon_linux.go`
- **Purpose:** Linux-specific cleanup and namespace inspection.
- **Important symbols/config:** `cleanupNetworkNamespace` unmounts/removes `execRoot/netns`; `CgroupNamespace` reads `/proc/<pid>/ns/cgroup`.
- **Dependencies:** `golang.org/x/sys/unix`, stdlib fs/path, `assert`.
- **Integration role:** Ensures per-daemon netns artifacts are detached/removed across test runs; exposes cgroup namespace identity for assertions.
- **Risks:** `WalkDir` callback ignores incoming walk errors (`_ error`), so traversal failures may be silent.
- **Study notes:** Uses `MNT_DETACH` and tolerates `EINVAL`/`ENOENT`, reflecting best-effort cleanup semantics.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/daemon_test.go`
- **Purpose:** Regression coverage for test-name/path sanitization.
- **Important symbols/config:** `TestSanitizeTestName`; table-driven cases for quotes, dots, dashes, slashes, edge-only symbols.
- **Dependencies:** stdlib `testing`, `filepath`.
- **Integration role:** Guards filesystem-safe naming used when creating per-test daemon directories.
- **Risks:** Focused on current sanitization rules; future behavior changes require updating expected fixtures.
- **Study notes:** Includes Windows normalization via `filepath.FromSlash`.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/daemon_unix.go`
- **Purpose:** Shared Unix (non-Windows) process/signal/mount helpers.
- **Important symbols/config:** `cleanupMount`, `SignalDaemonDump(SIGQUIT)`, `signalDaemonReload(SIGHUP)`, `setsid`.
- **Dependencies:** `github.com/moby/sys/mount`, `golang.org/x/sys/unix`, `syscall`.
- **Integration role:** Supplies Unix lifecycle primitives used by core daemon startup/stop/reload logic.
- **Risks:** `cleanupMount` logs only; unmount failures do not fail tests automatically.
- **Study notes:** `setsid` is specifically used for rootless+sudo signal propagation.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/daemon_windows.go`
- **Purpose:** Windows-specific signal/reload/cleanup/cgroup behavior.
- **Important symbols/config:** `SignalDaemonDump` uses named global event pulse; `signalDaemonReload` unsupported; no-op cleanup helpers; `setsid` no-op.
- **Dependencies:** `golang.org/x/sys/windows`, `assert`.
- **Integration role:** Platform adaptation layer matching shared daemon API.
- **Risks:** `signalDaemonReload` always errors; tests must gate reload expectations on platform.
- **Study notes:** Cgroup namespace method asserts unsupported and returns fallback string.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/doc.go`
- **Purpose:** Package doc stub.
- **Important symbols/config:** Declares package intent: launch `dockerd` for tests.
- **Dependencies:** none.
- **Integration role:** Minimal package-level documentation anchor.
- **Risks:** none.
- **Study notes:** Confirms this package is test infra, not production daemon control.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/node.go`
- **Purpose:** Swarm node CRUD/update helpers for integration tests.
- **Important symbols/config:** `GetNode`, `RemoveNode`, `UpdateNode` (retry on “update out of sequence”), `ListNodes`; `NodeConstructor`.
- **Dependencies:** Moby swarm types/client, `assert`, `time`.
- **Integration role:** Encapsulates common node operations with test assertions and optimistic-concurrency retry behavior.
- **Risks:** Retry strategy is string-match based (`err.Error()` contains text), brittle to message changes.
- **Study notes:** `errCheck` callbacks in `GetNode` allow caller-controlled tolerated failures.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/ops.go`
- **Purpose:** Functional option set for configuring daemon instances.
- **Important symbols/config:** `Option func(*Daemon)` plus `With*` helpers (containerd socket, userns, cgroupns mode, logger, experimental/init, binary path, swarm networking params, storage driver, rootless user, OOM score, env vars, custom resolv.conf).
- **Dependencies:** `net/netip`, `os`, `os/user`, internal `environment`.
- **Integration role:** Primary configuration injection mechanism used by tests and constructors.
- **Risks:** `WithRootlessUser` panics on lookup failure (hard failure, not returned error).
- **Study notes:** `WithUserNsRemap` includes explicit workaround for `overlayfs` vs `overlay2` tied to referenced issue `moby/moby#47377`.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/plugin.go`
- **Purpose:** Poll-based plugin state assertions (running/not running/not present/reference match).
- **Important symbols/config:** `PluginIsRunning`, `PluginIsNotRunning`, `PluginIsNotPresent`, `PluginReferenceIs`; internal `withPluginInspect`, `withClient`.
- **Dependencies:** containerd `errdefs`, Moby plugin/client types, `gotest.tools/v3/poll`.
- **Integration role:** Composable polling checks for async plugin lifecycle in tests.
- **Risks:** `withClient` creates clients without explicit close in this file path; may rely on test cleanup from `NewClientT`, so resource lifetime is deferred rather than immediate.
- **Study notes:** Not-found is treated as `poll.Continue` or success depending on desired predicate.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/service.go`
- **Purpose:** Swarm service/task helpers for create/read/update/delete/list and filtered task lookup.
- **Important symbols/config:** `ServiceConstructor`; `CreateService`, `GetService`, `GetServiceTasks*`, `UpdateService`, `RemoveService`, `ListServices`, `GetTask`.
- **Dependencies:** Moby swarm/client types; stdlib `maps`, `slices`, `time`; `assert`.
- **Integration role:** Thin, assertive wrappers used by swarm integration scenarios.
- **Risks:** `GetServiceTasksWithFilters` assumes additional filter map values are key-sets (`maps.Keys(values)`), so caller-provided structure must match expected client filter shape.
- **Study notes:** `createServiceWithOptions` wraps create call in 30s timeout, unlike several other methods that rely on caller context directly.

### FILE: `sources/virtualization-containers/moby/internal/testutil/daemon/swarm.go`
- **Purpose:** Swarm lifecycle orchestration for test daemons: start node modes, init/join/leave/unlock, inspect/update swarm, rotate tokens.
- **Important symbols/config:**
  - Constants/defaults: `DefaultSwarmPort=2477`, `defaultSwarmListenAddr`.
  - Startup args toggled by iptables mode via `startArgs()` (`--iptables=false` by default).
  - High-level flows: `StartAndSwarmInit`, `StartAndSwarmJoin`.
  - API wrappers: `SwarmInitWithError`, `SwarmJoin`, `SwarmLeave`, `GetSwarm`, `UpdateSwarm`, `RotateTokens`, `JoinTokens`.
  - Cache usage: updates `d.CachedInfo` after successful init/join.
- **Dependencies:** Moby swarm/client packages, `assert`, `pkg/errors`, stdlib context/fmt/testing.
- **Integration role:** Main test abstraction for multi-daemon swarm cluster scenarios; coordinates daemon process layer with swarm API layer.
- **Risks:** Global mutable `startArgs` slices are package vars; currently read-only, but future mutation would impact all tests.
- **Study notes:** `SwarmLeave` and `SwarmUnlock` intentionally return errors for caller-side assertion patterns instead of hard-failing.

