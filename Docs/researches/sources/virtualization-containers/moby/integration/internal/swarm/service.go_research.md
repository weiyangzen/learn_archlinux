# Research: sources/virtualization-containers/moby/integration/internal/swarm/service.go

Source group: `group-032726-759d017a43dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/internal/swarm/service.go`

**Purpose**
- Test helper module for Swarm integration tests: bootstraps Swarm daemons, builds service specs, creates services, polls with tuned timing, and executes commands inside task containers.

**Important symbols / configuration**
- `ServicePoll`, `NetworkPoll`: central polling presets (`Timeout`, `Delay`) with slower timeouts on `arm/arm64`.
- `NewSwarm(...)`: creates test daemon, applies environment guards:
  - skips remote daemon, Windows daemon, rootless mode.
  - enables experimental daemon option if test env is experimental.
- `ServiceSpecOpt`: functional-options pattern for mutating `swarmtypes.ServiceSpec`.
- `CreateServiceSpec(...)`: default spec baseline:
  - image `busybox:latest`
  - command `["/bin/top"]`
  - replicated mode with `1` replica
- Mutators like `ServiceWithImage`, `ServiceWithReplicas`, `ServiceWithPlacementConstraints`, `ServiceWithCapabilities`, `ServiceWithPidsLimit`, `ServiceWithMemorySwap`, etc.
- `GetRunningTasks(...)`: filtered task lookup (`service`, `desired-state=running`).
- `ExecTask(...)`: `ExecCreate` + `ExecAttach` against a task container.
- Guard helpers: `ensureResources`, `ensureContainerSpec`, `ensurePlacement` prevent nil dereferences in option setters.

**Dependencies**
- Moby APIs: `api/types/swarm`, `client`.
- Internal test infra: `internal/testutil/daemon`, `internal/testutil/environment`.
- Test libs: `gotest.tools/v3/assert`, `poll`, `skip`.
- Runtime/arch behavior via `runtime.GOARCH`.

**Integration role**
- Shared test utility layer used by Swarm integration tests to reduce boilerplate and standardize setup/spec creation/polling behavior across architectures and environments.

**Risks / caveats**
- Default image tag `busybox:latest` is mutable; test determinism can drift with upstream image changes.
- Option composition can overwrite prior state (`ServiceWithMode`/`ServiceWithReplicas`) depending on call order.
- `ExecTask` assumes `task.Status.ContainerStatus.ContainerID` is present; invalid for non-container tasks or early task states.

**Study notes**
- Track where these helpers are called to understand expected option ordering.
- Compare poll timeout choices with real CI flake patterns (especially ARM).
- Check whether pinned images are used elsewhere to improve repeatability.

---

### `sources/virtualization-containers/moby/integration/internal/swarm/states.go`

**Purpose**
- Provides `poll.Result` closures for asserting Swarm task/node state transitions in tests (task deletion, running counts, job completion, manager leader election).

**Important symbols / configuration**
- `NoTasksForService(...)`: waits until no tasks remain for a specific service.
- `NoTasks(...)`: waits until global task list is empty.
- `RunningTasksCount(...)`: validates running-task count for a service; logs failed/rejected task errors.
- `JobComplete(...)`: for replicated jobs:
  - filters by service ID and `JobIteration`
  - enforces `MaxConcurrent` and `TotalCompletions`
  - succeeds only when completions reached and nothing running.
- `HasLeader(...)`: verifies at least one manager node has `Leader=true`.

**Dependencies**
- Moby swarm/task/node client APIs (`client.TaskAPIClient`, `client.NodeAPIClient`, `swarmtypes`).
- `gotest.tools/v3/poll` for asynchronous assertion loops.
- `fmt` for detailed poll errors.

**Integration role**
- Core state-checking primitives used by higher-level integration tests to express eventual-consistency expectations safely/reusably.

**Risks / caveats**
- `NoTasksForService` currently treats any `TaskList` error as success (explicit TODO notes this); can mask real failures.
- In `JobComplete`, on `TaskList` error it calls `poll.Error(err)` but does not `return` it; execution continues, potentially hiding API failures.
- `RunningTasksCount` reads `taskList.Items` before checking `err`; if API returns error with invalid/empty data semantics, behavior may be misleading.
- `JobComplete` dereferences `service.Spec.Mode.ReplicatedJob.*` pointers; caller must supply valid replicated-job service spec.

**Study notes**
- Verify downstream tests rely on the current permissive/error-masking behavior before tightening it.
- Audit similar polling helpers for the same “error not returned” pattern.
- Consider adding targeted unit tests for poll-closure logic around error paths and nil/pointer assumptions.

