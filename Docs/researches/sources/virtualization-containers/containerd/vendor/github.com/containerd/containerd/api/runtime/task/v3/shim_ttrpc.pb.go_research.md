# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/containerd/api/runtime/task/v3/shim_ttrpc.pb.go

Source group: `group-028726-4a8214f25081`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `doc.go`
- **Purpose**: Package marker for `task` (`containerd/api/runtime/task/v3`); carries license header and defines package scope.
- **Important symbols/configuration**: No runtime symbols; just `package task`.
- **Dependencies**: None.
- **Integration role**: Ensures Go package documentation/build structure exists even if all functional code is generated elsewhere.
- **Risks**: None directly; only organizational.
- **Study notes**: Treat as scaffolding, not behavior.

### `shim.pb.go`
- **Purpose**: Generated protobuf message/types layer for `runtime/task/v3/shim.proto` (serialization, descriptors, type metadata).
- **Important symbols/configuration**:
  - Request/response messages for task lifecycle and process management: `CreateTaskRequest/Response`, `Start*`, `Delete*`, `State*`, `Wait*`, `Stats*`, `KillRequest`, `ExecProcessRequest`, `ResizePtyRequest`, `CloseIORequest`, `UpdateTaskRequest`, `Connect*`, `ShutdownRequest`, `PauseRequest`, `ResumeRequest`.
  - `Task` service descriptor embedded in raw proto descriptor bytes.
  - `Any`-typed extension points: `CreateTaskRequest.options`, `ExecProcessRequest.spec`, `CheckpointTaskRequest.options`, `UpdateTaskRequest.resources`, `StatsResponse.stats`.
  - `UpdateTaskRequest.annotations` map for metadata passthrough.
- **Dependencies**:
  - Containerd types: `types.Mount`, `task.Status`, `task.ProcessInfo`.
  - Protobuf runtime: `protoimpl`, `protoreflect`, `anypb`, `emptypb`, `timestamppb`.
- **Integration role**: Canonical wire-contract model used by both gRPC and ttrpc transports; other components depend on these exact field numbers/types for compatibility.
- **Risks**:
  - Generated file; manual edits will be lost and may break wire compatibility.
  - Heavy `Any` usage shifts type safety/validation to callers/servers.
  - API evolution risk if proto changes without synchronized regeneration.
- **Study notes**:
  - Focus on message fields and method IO types; ignore repetitive `Reset/String/ProtoReflect` boilerplate.
  - `ExecProcessResponse` exists but service currently returns `Empty` for `Exec` in proto/grpc/ttrpc surfaces.

### `shim.proto`
- **Purpose**: Source-of-truth API contract for per-container shim task service (`containerd.task.v3.Task`).
- **Important symbols/configuration**:
  - Service methods cover full task lifecycle: `Create/Start/State/Wait/Delete`, process ops (`Exec`, `Pids`, `Kill`, `ResizePty`, `CloseIO`), control (`Pause/Resume/Shutdown`), runtime mutation (`Update`), observability (`Stats`), reconnect (`Connect`), checkpointing (`Checkpoint`).
  - `option go_package = ".../runtime/task/v3;task"` controls Go import path/package name.
  - Key fields: container/process IDs (`id`, `exec_id`), stdio endpoints, terminal flag, signal + `all`, exit status/timestamps, resources/options via `Any`.
- **Dependencies**:
  - `google/protobuf/{any,empty,timestamp}.proto`
  - Containerd shared schemas: `types/mount.proto`, `types/task/task.proto`.
- **Integration role**: Defines interoperability contract between containerd core and shim implementations across transports; generated into Go + gRPC + ttrpc bindings.
- **Risks**:
  - Field-number stability is critical; breaking changes impact wire compatibility.
  - `Any` fields permit runtime-specific payloads but increase ambiguity and validation burden.
  - Method semantics (e.g., `Shutdown.now`) require strict cross-component agreement not enforced by schema alone.
- **Study notes**:
  - Use this file first when reasoning about behavior or compatibility; generated files are projections of this schema.
  - Map each RPC to container lifecycle phases for clearer mental model.

### `shim_grpc.pb.go`
- **Purpose**: Generated gRPC transport bindings for `Task` service.
- **Important symbols/configuration**:
  - `TaskClient` and `TaskServer` interfaces expose all unary RPCs.
  - `UnimplementedTaskServer` + `mustEmbedUnimplementedTaskServer` enforce forward-compatible server implementations.
  - `Task_ServiceDesc` registers method table and metadata (`runtime/task/v3/shim.proto`).
  - Build tag `//go:build !no_grpc` enables optional exclusion.
- **Dependencies**:
  - `google.golang.org/grpc` (`ClientConnInterface`, interceptors, status/codes).
  - `emptypb.Empty`.
  - Message types from `shim.pb.go`.
- **Integration role**: Adapter layer for environments using full gRPC stack; binds proto contract to client invocation and server dispatch.
- **Risks**:
  - Version coupling (`SupportPackageIsVersion7`, requires gRPC-Go >=1.32).
  - Generated boilerplate is easy to misuse if server forgets embedding unimplemented base (forward-compat issues).
- **Study notes**:
  - Transport-only file: business logic is elsewhere.
  - Handler functions (`_Task_*_Handler`) show exact method routing and interceptor integration.

### `shim_ttrpc.pb.go`
- **Purpose**: Generated ttrpc transport bindings for the same `Task` API.
- **Important symbols/configuration**:
  - `TTRPCTaskService` interface mirrors service methods.
  - `RegisterTTRPCTaskService` maps method names to decode+dispatch handlers.
  - `NewTTRPCTaskClient` and per-method `client.Call(...)` wrappers.
  - Service name fixed as `"containerd.task.v3.Task"`.
- **Dependencies**:
  - `github.com/containerd/ttrpc`
  - `emptypb.Empty`
  - Message types from `shim.pb.go`.
- **Integration role**: Lightweight RPC path used by containerd/shim internals where ttrpc is preferred over gRPC.
- **Risks**:
  - String-based service/method names must stay exactly aligned with server registration.
  - Same schema-evolution risks as gRPC path; both transports must be regenerated together.
- **Study notes**:
  - Compare with gRPC file to understand transport tradeoffs: same contract, different runtime stack.
  - Good entry point for tracing shim RPC traffic in containerd internals.

