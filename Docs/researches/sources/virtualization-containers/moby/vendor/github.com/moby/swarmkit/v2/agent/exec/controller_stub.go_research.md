# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/exec/controller_stub.go

Source group: `group-033771-c1a5122ed0ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [controller.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/exec/controller.go)
- **Purpose:** Defines task execution control contracts and the core task-state progression logic (`Resolve`, `Do`) for Swarm agent execution.
- **Important symbols/config:** `Controller` lifecycle methods (`Update/Prepare/Start/Wait/Shutdown/Terminate/Remove/Close`), optional `ControllerLogs`, `ContainerStatuser`, `PortStatuser`, `Resolve`, `Do`, `ErrTaskRetry/ErrTaskNoop` handling, `logStateChange`, `contextDoneError`.
- **Dependencies:** SwarmKit `api` task/state types, `equality.TaskStatusesEqualStable`, SwarmKit logger, protobuf timestamp helper, `pkg/errors` cause unwrapping.
- **Integration role:** Acts as the per-task state machine adapter between agent reconciliation loops and runtime-specific controller implementations from `Executor.Controller`.
- **Risks:** Invalid backward transition panics; retry-vs-fatal classification is error-type-driven (wrong wrapping can misclassify); deferred container/port status collection may hide runtime introspection failures in logs only; shutdown branch caps max state at `TaskStateShutdown` for agent-side progression.
- **Study notes:** `Do` mutates a copied status and expects caller to persist/report it; context cancel/deadline errors are treated as retry, not terminal failure; terminal state chosen by failure timing (`Rejected` before start, `Failed` after start).

### [controller_stub.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/exec/controller_stub.go)
- **Purpose:** Test stub for `Controller` with injectable method behavior and per-method call counting.
- **Important symbols/config:** `StubController` function fields (`UpdateFn`, `PrepareFn`, etc.), `calls` map, `called()` runtime-based method name detection.
- **Dependencies:** `context`, `runtime`, `strings`, SwarmKit `api.Task`.
- **Integration role:** Enables unit tests to simulate controller behavior and verify invocation sequencing without real runtime backends.
- **Risks:** Nil function fields panic if not initialized; `calls` map is not concurrency-safe; runtime name parsing is string-fragile if symbol naming changes.
- **Study notes:** `NewStubController` only initializes the map; tests must explicitly set each function needed for scenario coverage.

### [errors.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/exec/errors.go)
- **Purpose:** Centralizes exec-layer sentinel errors and retry classification primitives.
- **Important symbols/config:** Sentinel vars (`ErrRuntimeUnsupported`, `ErrTaskPrepared`, `ErrTaskStarted`, `ErrTaskRetry`, `ErrTaskNoop`, `ErrDependencyNotReady`, etc.), `ExitCoder`, `Temporary`, `MakeTemporary`, `IsTemporary`, `temporary` wrapper.
- **Dependencies:** `github.com/pkg/errors` (`errors.As` compatibility via package wrapper).
- **Integration role:** Consumed by controller implementations and `Do` state machine to decide retry/noop/fatal behavior and propagate exit codes.
- **Risks:** Mixed wrapping conventions can break temporary detection if not wrapped consistently; `ErrDependencyNotReady` declared as mutable `error` var (not const-like sentinel).
- **Study notes:** Preferred retry signaling path is implementing `Temporary` or using `MakeTemporary(err)`; exit code propagation relies on `ExitCoder` type assertion.

### [executor.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/agent/exec/executor.go)
- **Purpose:** Defines executor contracts and dependency management interfaces for secrets/configs/volumes used by controllers.
- **Important symbols/config:** `Executor` (`Describe`, `Configure`, `Controller`, `SetNetworkBootstrapKeys`), provider/getter/manager interfaces (`Secrets*`, `Configs*`, `Volumes*`), `DependencyManager`, `DependencyGetter`, `VolumePluginManager.NodeInfo`.
- **Dependencies:** `context`, SwarmKit `api` (node description, node state, encryption keys, secret/config/volume types, CSI info).
- **Integration role:** Boundary between node agent orchestration and concrete runtime backend; also the injection point for task dependencies and volume plugin metadata.
- **Risks:** Interface contracts do not define thread-safety; not-found semantics (`nil, nil` vs error) must be handled carefully; volume removal callback behavior can create subtle state drift if callers assume strict ordering.
- **Study notes:** Interface split supports mocking and partial implementations; `VolumeGetter` returns mount/path string abstraction rather than full volume object, shaping downstream usage.

