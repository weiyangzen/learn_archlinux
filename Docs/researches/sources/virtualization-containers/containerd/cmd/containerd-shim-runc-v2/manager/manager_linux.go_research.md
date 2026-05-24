# Research: sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/manager/manager_linux.go

Source group: `group-028314-da75cc579ccb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/manager/manager_linux.go`

**Purpose**
- Linux implementation of the `runc.v2` shim manager (`shim.Shim`) for containerd.
- Owns shim process bootstrap (`Start`), teardown cleanup (`Stop`), runtime metadata reporting (`Info`), and runtime feature probing (`features`).

**Important symbols / configuration**
- `NewShimManager(name string) shim.Shim`: constructor returning `manager`.
- `groupLabels`: grouping precedence for shared shim socket:
  - `io.containerd.runc.v2.group`
  - `io.kubernetes.cri.sandbox-id`
- `readSpec()`: reads local `config.json` and only decodes `annotations` via shallow `spec` struct.
- `newCommand(...)`:
  - re-execs current binary (`os.Executable`) with `-namespace/-id/-address`.
  - sets `GOMAXPROCS=4`, `OTEL_SERVICE_NAME=containerd-shim-<id>`, `Setpgid=true`.
- `newShimSocket(...)`:
  - creates/reuses/removes UNIX socket via `shim.*` helpers.
  - returns `ErrAlreadyExists` if existing live shim is connectable.
- `Start(...)`:
  - bootstrap result protocol/version: `ttrpc` / `3`.
  - socket dir default: `defaults.DefaultStateDir + "/s"` if unset.
  - debug mode (`log level <= DEBUG`) creates an additional debug socket.
  - optional sched core enablement when `SCHED_CORE` env is set.
  - joins configured shim cgroup (`options.Options.ShimCgroup`) for cgroup v1/v2.
  - adjusts shim OOM score.
- `Stop(...)`:
  - reads runtime/options from bundle path, uses `process.NewRunc(...).Delete(...Force=true)`.
  - unmounts `rootfs` recursively, reads init PID file, returns synthetic kill-like exit status `128 + SIGKILL`.
- `Info(...)`:
  - reports runtime name/version/revision.
  - reads runtime options from stream, marshals to protobuf-any.
  - resolves runtime binary (`BinaryName` override supported) and probes features via `<runtime> features` JSON.
  - feature probe failures are debug-logged, not fatal.

**Dependencies**
- containerd internals: `shim`, `namespaces`, `process`, `runc`, `mount`, `schedcore`, `defaults`, `version`.
- runtime/cgroups: `github.com/containerd/go-runc`, `cgroups/v3` (`cgroup1`, `cgroup2`).
- API/proto types: bootstrap API, runtime `types`, `options`, `typeurl`.
- OS/runtime primitives: `os/exec`, `syscall`, UNIX signals, sockets, JSON.

**Integration role**
- This is the runtime-manager boundary between containerd and per-container shim processes for Linux `runc.v2`.
- It translates bootstrap params into an actual shim process + socket lifecycle and applies runtime-specific host controls (cgroup placement, OOM, sched core).

**Risks / edge cases**
- Strong working-directory assumptions: `readSpec()` expects local `config.json`; `Stop()` path is derived from `cwd`.
- Socket collision paths are subtle (grouping + stale sockets); correctness depends on `CanConnect`/cleanup behavior.
- `cmd.Wait()` runs in background with no surfaced wait error.
- `Stop()` always reports SIGKILL-style status, which may not reflect true termination cause.
- cgroup join / OOM adjust / sched-core operations can fail due to privilege or host config.
- Runtime feature probing depends on binary implementing `features` command (known non-universal).

**Study notes**
- Trace startup in this order: namespace resolution -> command build -> OCI annotation grouping -> socket setup -> process start -> cgroup join -> OOM tune.
- Grouping semantics are annotation-driven and first-match by `groupLabels` order.
- `Info()` is intentionally resilient: missing options/features do not fully break runtime info reporting.

