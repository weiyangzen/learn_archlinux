# Research: sources/virtualization-containers/moby/integration/internal/container/container.go

Source group: `group-032721-b6b92dded658`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/internal/container/container.go`

- **Purpose**
  - Core test helper layer for container lifecycle in integration tests: create, run, attach, inspect, remove, and fetch output.
  - Centralizes default test container config (`busybox` + long-running command) and assertion-heavy wrappers.

- **Important symbols / configuration**
  - `TestContainerConfig`: aggregate of `Config`, `HostConfig`, `NetworkingConfig`, `Platform`, plus optional `Name`.
  - `NewTestConfig(...)`: default command is `top` on Linux, `sleep 240` on Windows; applies option functions.
  - `Create`, `Run`, `RunAttach`, `Remove`, `RemoveAll`, `Inspect`, `Output`: high-level helpers over `client.APIClient`.
  - `demultiplexStreams(...)`: uses `stdcopy.StdCopy` in goroutine, selects on stream completion vs context cancellation, then closes hijacked response and waits.

- **Dependencies**
  - Docker/Moby client APIs (`ContainerCreate`, `ContainerStart`, `ContainerAttach`, `ContainerLogs`, etc.).
  - `stdcopy` for Docker multiplexed stdout/stderr framing.
  - `gotest.tools/assert` for immediate test failures.

- **Integration role**
  - Foundational utility package reused by integration suites to reduce repetitive API boilerplate and improve consistency.
  - `RunAttach`/`Output` provide canonical output capture semantics for tests that validate logs/command output.

- **Risks / edge cases**
  - `RunAttach` tolerates only `context.DeadlineExceeded`/`context.Canceled`; other stream errors fail tests.
  - `RemoveAll` is broad (`All: true`) and can remove every container visible to daemon in that test context.
  - `WithHostConfig`-style overrides (from `ops.go`) can replace defaults; callers must ensure fields remain coherent.
  - Potential goroutine/channel subtlety in `demultiplexStreams` depends on `StdCopy` exiting after `resp.Close()`.

- **Study notes**
  - This file establishes the option-pattern contract used by `ops.go`.
  - Compare `RunAttach` vs `Output`: attach while running vs logs-follow API after/while execution.

---

## `sources/virtualization-containers/moby/integration/internal/container/exec.go`

- **Purpose**
  - Synchronous helper for running `docker exec`-like commands inside an existing container and collecting exit code/stdout/stderr.

- **Important symbols / configuration**
  - `ExecResult`: stores `ExitCode` and internal output buffers; exposes `Stdout()`, `Stderr()`, `Combined()`.
  - `AssertSuccess(t)`: test helper to fail fast with output diagnostics on non-zero exit.
  - `Exec(...)`: builds `ExecCreateOptions` with `AttachStdout/Stderr=true`, applies optional mutators, create/attach/read/inspect flow.
  - `ExecT(...)`: wraps `Exec` and `t.Fatal` on error.

- **Dependencies**
  - Reuses `demultiplexStreams` from `container.go` for framed stream decoding.
  - Moby exec APIs: `ExecCreate`, `ExecAttach`, `ExecInspect`.

- **Integration role**
  - Primary primitive used by other helpers/tests needing in-container commands (e.g., namespace introspection in `ns.go`).

- **Risks / edge cases**
  - Context cancellation affects stream read and may return early errors.
  - `Combined()` concatenates stdout then stderr, not true interleaving order.
  - Stdin is closed by design; commands requiring interactive input will fail/hang unexpectedly.

- **Study notes**
  - Option hook (`ops ...func(*client.ExecCreateOptions)`) is key extension point for TTY/user/env exec variants.

---

## `sources/virtualization-containers/moby/integration/internal/container/ns.go`

- **Purpose**
  - Convenience helper to fetch a container process namespace handle string (via `/proc/self/ns/<name>`).

- **Important symbols / configuration**
  - `GetContainerNS(...)`: executes `readlink /proc/self/ns/<nsName>` inside container, asserts zero stderr and zero exit code, trims stdout.

- **Dependencies**
  - Depends on `Exec(...)` from `exec.go`.
  - Uses `gotest.tools/assert` + `cmp.Len` for strict test assertions.

- **Integration role**
  - Small specialized probe likely used in namespace isolation/inheritance tests.

- **Risks / edge cases**
  - Assumes Linux procfs namespace layout and availability of `readlink` in container image.
  - Hard assert behavior makes helper unsuitable for “best effort” checks.

- **Study notes**
  - Good example of composing generic exec helper into targeted assertions.

---

## `sources/virtualization-containers/moby/integration/internal/container/ops.go`

- **Purpose**
  - Large option-function catalog for mutating `TestContainerConfig` in a fluent, composable way.

- **Important symbols / configuration**
  - `ConfigOpt` type alias and many `WithX(...)` constructors:
    - Identity/runtime: `WithName`, `WithHostname`, `WithImage`, `WithCmd`, `WithUser`, `WithRuntime`, `WithPlatform`.
    - Host/runtime controls: `WithPrivileged`, `WithCgroupnsMode`, `WithPidsLimit`, `WithRestartPolicy`, `WithIsolation`, `WithPIDMode`, capabilities/security opts.
    - Storage/mounts: `WithMount`, `WithVolume`, `WithBind`, `WithBindRaw`, `WithTmpfs`.
    - Networking: `WithNetworkMode`, `WithDNS`, `WithExposedPorts`, `WithPortMap`, `WithIPv4`, `WithIPv6`, `WithMacAddress`, `WithEndpointSettings`, `WithExtraHost`.
    - Logging/devices: `WithLogDriver`, `WithWindowsDevice`, `WithCDIDevices`.
    - Misc: `WithAutoRemove`, `WithConsoleSize`, `WithAnnotations`, `WithHostConfig`.
  - Defensive cloning used in some setters (`maps.Clone`, `slices.Clone`, copy of DNS slice).

- **Dependencies**
  - Moby API types (`container`, `network`, `mount`) and OCI `Platform`.
  - Go stdlib helpers (`netip`, `net`, `strings`, `maps`, `slices`).

- **Integration role**
  - Shared DSL for test setup across integration suites; reduces raw struct construction and encourages reusable setup snippets.

- **Risks / edge cases**
  - Some mutators panic on invalid input (`WithMacAddress` parse panic, `WithIPv4/WithIPv6` use `MustParseAddr`).
  - `WithHostConfig` replaces entire host config, potentially discarding earlier options.
  - `WithEndpointSettings` sets only if network key absent; cannot override existing endpoint config.
  - `WithExposedPorts` ignores `ParsePort` errors (`p, _ := ...`), potentially inserting zero-value ports.

- **Study notes**
  - Review call ordering in tests: option sequence can materially change final config.
  - Distinguish append-style options vs replace-style options (`WithPortMap`, `WithHostConfig`).

---

## `sources/virtualization-containers/moby/integration/internal/container/states.go`

- **Purpose**
  - Polling predicates for asynchronous container state assertions in integration tests.

- **Important symbols / configuration**
  - `RunningStateFlagIs(...)`: checks boolean `State.Running`.
  - `IsStopped(...)`: alias for `RunningStateFlagIs(..., false)`.
  - `IsInState(...)`: matches `State.Status` against one or more enum values.
  - `IsSuccessful(...)`: waits for `exited` then enforces `ExitCode == 0`.
  - `IsRemoved(...)`: success on not-found from inspect.
  - All return `func(log poll.LogT) poll.Result` for use with `gotest.tools/poll`.

- **Dependencies**
  - Moby inspect API.
  - `gotest.tools/poll` contract.
  - Error helpers: `containerd/errdefs` not-found detection, `pkg/errors` for formatted failures.

- **Integration role**
  - Standardized wait conditions for flaky-prone async state transitions (start/stop/remove/exit).

- **Risks / edge cases**
  - Uses repeated inspect calls; incorrect poll intervals/timeouts outside this file can still cause flaky tests.
  - `IsRemoved` depends on error classification correctness (`cerrdefs.IsNotFound`).
  - Context passed into inspect is captured in closure; canceled context causes immediate poll errors.

- **Study notes**
  - These are predicate builders, not polling loops; behavior depends on how callers configure `poll.WaitOn`/timeout/backoff.

