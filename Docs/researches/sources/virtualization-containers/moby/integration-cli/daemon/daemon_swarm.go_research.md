# Research: sources/virtualization-containers/moby/integration-cli/daemon/daemon_swarm.go

Source group: `group-032700-bdd1378c38d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/integration-cli/daemon/daemon.go`

**Purpose**
- Defines a test wrapper `Daemon` around `internal/testutil/daemon.Daemon` for integration-cli tests.
- Provides convenience methods to run Docker CLI/API calls against the daemon under test and poll for runtime state.

**Important symbols / configuration**
- `type Daemon struct { *daemon.Daemon; dockerBinary string }`: composition of shared daemon harness plus CLI binary path.
- `New(...)`: appends:
  - `daemon.WithDockerdBinary(dockerdBinary)`
  - `daemon.WithEnvVars("DOCKER_MIN_API_VERSION=1.24")`
- `Command` / `Cmd`: build/run `docker ...` commands targeted at this daemon.
- `PrependHostArg`: injects `--host <sock>` unless `--host`/`-H` already present.
- Inspect helpers: `InspectField`, `GetIDByName`, `inspectFilter`.
- Poll helper: `CheckActiveContainerCount(ctx)` returns `func(*testing.T) (any, string)` for test assertions/retries.
- `WaitRun` and deprecated `WaitInspectWithArgs(...)`: loop/poll `docker inspect` until expected output or timeout.

**Dependencies**
- Docker client API: `github.com/moby/moby/client`.
- Test command runner/assertions: `gotest.tools/v3/icmd`, `gotest.tools/v3/assert`.
- Utility: `stringid.TruncateID`, `pkg/errors`.

**Integration role**
- Bridges legacy integration-cli style tests with both CLI-based checks and API checks.
- Normalizes daemon targeting through socket host injection, reducing per-test boilerplate.

**Risks / edge cases**
- `WaitInspectWithArgs` matches `"no such"` via stderr substring; brittle to message changes/localization.
- Poll loops use fixed sleeps (10ms/100ms), which can be flaky under load/slow CI.
- `Cmd` returns combined output with error; callers must parse carefully.
- `DOCKER_MIN_API_VERSION=1.24` constrains API behavior and may mask newer API-path issues.

**Study notes**
- Track callers of deprecated `WaitInspectWithArgs` for migration to `cli.WaitCmd`.
- Compare when tests use CLI (`Cmd`) vs API (`client.New`) to understand coverage gaps and failure modes.

---

### FILE: `sources/virtualization-containers/moby/integration-cli/daemon/daemon_swarm.go`

**Purpose**
- Adds swarm/plugin-specific test check helpers as methods on `Daemon`.
- Most helpers return closures `func(*testing.T) (any, string)` suitable for polling/assert frameworks.

**Important symbols / configuration**
- Service/task state checks:
  - `CheckServiceTasksInState`
  - `CheckServiceTasksInStateWithError`
  - `CheckServiceRunningTasks`
  - `CheckServiceTasks`
  - `CheckServiceUpdateState`
- Plugin checks:
  - `CheckPluginRunning`
  - `CheckPluginImage`
  - Uses `cerrdefs.IsNotFound(err)` to map missing plugin to `(false, errString)`.
- Cluster/task aggregates:
  - `CheckRunningTaskNetworks` (counts `task.Spec.Networks[].Target`)
  - `CheckRunningTaskImages` (counts running task container images)
  - `CheckNodeReadyCount`, `CheckLocalNodeState`, `CheckControlAvailable`, `CheckLeader`
- Retry helper:
  - `CmdRetryOutOfSequence(args...)` retries up to 10 times on output containing `"update out of sequence"`.

**Dependencies**
- Swarm types: `github.com/moby/moby/api/types/swarm`.
- Docker API client/list options/filters: `github.com/moby/moby/client`.
- Containerd error defs for not-found detection: `github.com/containerd/errdefs`.
- `gotest.tools/v3/assert`.

**Integration role**
- Centralizes common swarm assertions used across integration tests (task convergence, leader election, node readiness, plugin state).
- Encapsulates transient swarm update races (`update out of sequence`) behind one retry helper.

**Risks / edge cases**
- String-based retry trigger in `CmdRetryOutOfSequence` is fragile and output-format dependent.
- `CheckLeader` returns `error` as the `any` value on failure rather than asserting; caller behavior must interpret this correctly.
- Network/image counters rely on current task list snapshot; eventual consistency can cause intermittent mismatches.
- `CheckControlAvailable` asserts active local node state; this can hard-fail early in transitions.

**Study notes**
- Identify the polling utility consuming these closures to understand timeout/retry semantics in real tests.
- Verify whether swarm API filter usage (`desired-state=running`) aligns with each test’s intended “running” definition.

