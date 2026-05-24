# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/runcexecutor/executor_common.go

Source group: `group-033563-d6a43e6541f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/runcexecutor/executor.go`

- **Purpose:** Core Linux `runc` executor implementation for BuildKit. It creates container bundles/specs, launches processes (`Run`), executes additional processes in running containers (`Exec`), tracks lifecycle, and normalizes exit semantics.
- **Important symbols/configuration:** `Opt` (runtime config), `runcExecutor` (stateful executor), `New` (runtime discovery + root setup), `Run`, `Exec`, `exitError`, `procKiller`, `procHandle`, `runcProcessHandle`, `handleSignals`. Key knobs include `Rootless`, `DefaultCgroupParent`, `NoPivot`, `DNS`, `OOMScoreAdj`, `ApparmorProfile`, `SELinux`, `TracingSocket`, `ResourceMonitor`, `CDIManager`.
- **Dependencies:** Heavy coupling to BuildKit internals (`executor`, `oci`, `resources`, `network`, `cdidevices`) plus containerd/runc stack (`go-runc`, `containerd/oci`, mount helpers) and OCI spec types.
- **Integration role:** This is the main bridge between BuildKit solve/execution requests and low-level OCI runtime operations. It wires network namespace setup, rootfs mounts, OCI spec generation, runtime invocation, signal/TTY forwarding, cleanup, and resource accounting.
- **Risks/edge cases:** `w.resmon` is used without a nil check when `cgroupPath` is non-empty; closed signal channels in `handleSignals` are not explicitly handled; kill path for `runc exec` depends on pidfile timing/retries; behavior assumes Linux cgroup v2-style OOM event file for OOM attribution.
- **Study notes:** Focus on lifecycle ordering in `Run` (mount/spec/start/record/cleanup), concurrent state tracking via `running map[id]chan error`, and the cancellation model where context cancellation triggers in-container SIGKILL first, then falls back to canceling runc monitoring context only if needed.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/runcexecutor/executor_common.go`

- **Purpose:** Placeholder common package file.
- **Important symbols/configuration:** None; only `package runcexecutor`.
- **Dependencies:** None declared.
- **Integration role:** Keeps package structure consistent for shared/non-OS-specific compilation units.
- **Risks/edge cases:** None directly; all behavior lives in other files.
- **Study notes:** Can be ignored for behavior analysis.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/runcexecutor/executor_linux.go`

- **Purpose:** Linux-specific runtime execution plumbing: host-OS runc tweaks, `run`/`exec` wrappers, IO/TTY handling, signal forwarding, and OOM detection from cgroup memory events.
- **Important symbols/configuration:** `updateRuncFieldsForHostOS` (sets `PdeathSignal`), `callWithIO` (shared execution path with errgroup + TTY/non-TTY branches), `detectOOM`, `readMemoryEvent`.
- **Dependencies:** `containerd/console` for PTY handling, `go-runc` call surfaces, BuildKit logging and executor types, Linux syscalls/signals, `errgroup` for concurrent stream/signal tasks.
- **Integration role:** Implements the OS-dependent half of executor process control used by `executor.go` (`run`, `exec`, OOM classification). It is where runtime IO semantics and terminal resize behavior are enforced.
- **Risks/edge cases:** PTY copy/close ordering is delicate; resize loop reads from `process.Resize` without explicit closed-channel handling; OOM detection hardcodes `/sys/fs/cgroup` and `memory.events`, so mismatched cgroup layout degrades to warning-only detection.
- **Study notes:** `callWithIO` is the key control point: understand how `procHandle` readiness gates signal forwarding, why `SIGKILL` is redirected to in-container kill logic, and how TTY mode maps both stdout/stderr through PTY while non-TTY uses direct pipes.

