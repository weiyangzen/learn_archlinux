# Research: sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/runc/container.go

Source group: `group-028316-ba5773402e20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/runc/container.go`

**Purpose**
- Core container lifecycle/state manager for shim `runc` backend on Linux.
- Builds init process config, mounts rootfs, creates init process, tracks exec processes, and exposes task operations (`Start`, `Exec`, `Kill`, `Checkpoint`, `Update`, etc.).
- Persists runtime metadata in bundle (`options.json`, `runtime`).

**Important symbols / configuration**
- `NewContainer(...)`: main constructor; resolves namespace, unmarshals `task.CreateTaskRequest.Options`, mounts rootfs, creates init process, loads cgroup.
- `newInit(...)`: converts API/runtime options into `process.Init` fields (`IoUid`, `IoGid`, `NoPivotRoot`, `NoNewKeyring`, `CriuWorkPath`, etc.).
- `Container` struct:
  - `process` (init), `processes` (exec map), `reservedProcess` (exec ID reservation), `cgroup` (`cgroup1` or `cgroup2` manager via `any`), guarded by `mu`.
- Metadata helpers: `ReadOptions` / `WriteOptions`, `ReadRuntime` / `WriteRuntime`.
- `loadProcessCgroup(...)`: runtime detect cgroup v1 vs v2 and load by pid.

**Dependencies**
- Containerd task API types (`task/v3`), runc options protobuf any decoding (`typeurl`), mount helpers, namespace utilities, shim-local `process` package.
- cgroups libs: `github.com/containerd/cgroups/v3`, `cgroup1`, `cgroup2`.
- Error mapping through `errdefs` + `errgrpc`.

**Integration role**
- Sits between shim gRPC task handlers and lower-level process/runc execution.
- Owns in-memory process registry and bundle-scoped runtime metadata used across container lifecycle restarts/recovery paths.

**Risks / edge cases**
- Multiple type assertions (`v.(*options.Options)`, `c.process.(*process.Init)`) can panic if invariants break.
- `cgroup` typed as `any` weakens compile-time safety for later consumers.
- Mount cleanup only on constructor error path; relies on later delete/cleanup for success path.
- `CloseIO` only closes stdin; callers may assume broader IO shutdown.
- Concurrency appears lock-protected for maps, but external callers must respect object lifetime (e.g., process deleted while referenced).

**Study notes**
- Trace call graph from shim task service methods into `Container` methods to see full lifecycle sequencing.
- Verify how/where `ReadOptions`/`ReadRuntime` are used during shim restart/recovery.
- Check consumers of `Container.Cgroup()` to understand required runtime type assertions.

---

## FILE: `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/runc/platform.go`

**Purpose**
- Linux stdio/console plumbing implementation (`stdio.Platform`) for shim-runc-v2.
- Manages epoll-backed console forwarding between container PTY and FIFOs or logging binaries.

**Important symbols / configuration**
- `bufPool`: shared 4KiB buffers (aligned to `PIPE_BUF`) for copy loops.
- `NewPlatform()`: creates `console.Epoller`, starts background `Wait()`.
- `linuxPlatform.CopyConsole(...)`:
  - Adds console to epoller.
  - Optional stdin FIFO reader -> epoll console writer.
  - stdout handling branch:
    - URI scheme `binary` / `binary-v2`: start external logging binary (`process.NewBinaryCmd`), pass extra FDs, readiness pipe handshake.
    - default: FIFO writer/reader copy path.
- `binary-v2` readiness is strict (`must read >=1 byte`), `binary` accepts EOF for backward compatibility.
- `ShutdownConsole(...)`: requires `*console.EpollConsole`.
- `Close()`: closes epoller.

**Dependencies**
- `github.com/containerd/console` epoll console abstraction.
- `github.com/containerd/fifo` for shim FIFO endpoints.
- Shim-local `process.NewBinaryCmd` for out-of-process log drivers.
- Namespace injection (`namespaces.NamespaceRequired`) for logging binary context.

**Integration role**
- Provides the IO bridge used by process lifecycle code when attaching terminal streams.
- Encapsulates compatibility behavior for legacy and newer logging binary protocols.

**Risks / edge cases**
- Uses `context.Background()` for stdin FIFO open, ignoring request cancellation.
- Goroutine/FD lifecycle is complex; incorrect error paths can leak if not carefully maintained.
- Readiness contract mismatch with custom logging binaries can stall or fail startup.
- `stdout` must parse as URI; malformed values fail container IO setup.

**Study notes**
- Compare with corresponding non-terminal/stdpipe path in process package for complete IO model.
- Validate expected logging binary protocol (`binary` vs `binary-v2`) in docs/tests to avoid integration drift.

---

## FILE: `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/runc/util.go`

**Purpose**
- Small OCI-spec utility focused on exit-time kill behavior decision.

**Important symbols / configuration**
- `ShouldKillAllOnExit(ctx, bundlePath) bool`:
  - Reads `config.json`.
  - On read/decode error: logs and returns `true`.
  - If Linux PID namespace entry exists with `ns.Path == ""` (private PID namespace), returns `false`.
  - Otherwise returns `true`.
- `readSpec(...)`: opens and JSON-decodes OCI spec.

**Dependencies**
- OCI runtime spec types (`github.com/opencontainers/runtime-spec/specs-go`).
- Containerd logging package.

**Integration role**
- Likely consulted during task/container exit cleanup policy to decide whether shim should issue kill-all behavior.

**Risks / edge cases**
- Function comment appears inconsistent with implementation: comment says private PID namespace -> `true`, code returns `false`.
- Any spec read/parse failure defaults to aggressive behavior (`true`), which is safe-ish operationally but may over-kill.
- Assumes only Linux namespace rules matter for this decision.

**Study notes**
- Confirm call sites to establish intended semantics (`true` meaning kill entire cgroup/process set vs not).
- Add/inspect tests for host PID namespace vs private PID namespace to validate behavior and comment correctness.

