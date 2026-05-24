# Research: sources/virtualization-containers/containerd/plugins/services/tasks/service.go

Source group: `group-028601-54165b30abc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/services/tasks/local.go`

**Purpose**
Implements the concrete Tasks service logic (`api.TasksClient`) for containerd’s local runtime path: task lifecycle (create/start/kill/delete), exec process management, checkpoint/restore, metrics, and state queries.

**Important symbols / configuration**
- `Config`
  - `BlockIOConfigFile`, `RdtConfigFile`: optional plugin config paths loaded at init.
- `init()` + plugin registration
  - Registers `services.TasksService` as a `ServicePlugin`.
  - Declares hard dependencies (`EventPlugin`, `RuntimePluginV2`, `MetadataPlugin`, `TaskMonitorPlugin`, `WarningPlugin`).
  - Sets `stateTimeout` (`io.containerd.timeout.task.state`) to 2s for process state calls.
- `initFunc`
  - Builds `local` service with metadata container store, content store, runtime, task monitor, event publisher, warning service.
  - Re-attaches monitor to existing runtime tasks at startup.
  - Best-effort init for blockio/RDT (logs errors, does not fail startup).
- `type local`
  - Core fields: `containers`, `store`, `publisher`, `monitor`, `v2Runtime`, `warnings`.
- Key helpers
  - `getProcessState`: runtime status → protobuf `task.Process`, with timeout and status mapping.
  - `writeContent`: writes checkpoint blobs/config into content store.
  - `formatOptions`, `getCheckpointPath`: type-unmarshal task options/checkpoint options.

**Dependencies**
- Runtime/task orchestration: `core/runtime`, `plugins.RuntimePluginV2`.
- Metadata/content: `core/metadata`, `core/content`, OCI descriptor/digest APIs.
- Serialization/options: `typeurl`, protobuf Any, runc options types.
- Snapshot/archive handling: `pkg/archive`.
- Error surface normalization: `errdefs`, `errgrpc`, gRPC status/codes.
- Control-plane extras: warning/deprecation services, task monitor, filters, blockio/RDT setup.

**Integration role**
- This is the operational backend of the Tasks API; gRPC layer delegates directly here.
- Bridges API requests to runtime v2 (`Create`, `Get`, `Tasks`, `Delete`, etc.).
- Couples task operations with metadata lookup, monitor lifecycle, and content-store checkpoint materialization.

**Risks / edge cases**
- `Create` checkpoint temp dir is only created in one branch and not always cleaned up in-file; lifecycle likely external, but potential leak risk if runtime does not clean.
- Checkpoint option parsing is effectively runc-specific (`options.Options`, `options.CheckpointOptions`); non-runc runtime options can fail with type mismatch.
- `getProcessState` treats several transient errors specially; other state errors are logged but conversion continues, which can hide intermittent backend issues.
- `Delete` stops monitor before runtime delete; failures in ordering could leave monitor/task state inconsistent during races.
- Deprecated task API address/version fallback from runc options is still supported; mixed old/new clients can create ambiguity.

**Study notes**
- Trace `Create` carefully: container lookup → options/deprecation handling → checkpoint source resolution (annotation vs content store) → runtime create → monitor attach.
- Compare `Checkpoint` and `Create` restore path to understand full checkpoint image flow (content store descriptors vs filesystem image path).
- Status mapping (`runtime.*Status` → `task.Status_*`) is central for API compatibility; watch unknown status handling.
- Filtering in `Metrics` currently supports `id` and `namespace`; `runtime` path is stubbed/commented.

---

### `sources/virtualization-containers/containerd/plugins/services/tasks/service.go`

**Purpose**
Defines the gRPC-facing Tasks server plugin and forwards all RPCs to the local Tasks client implementation.

**Important symbols / configuration**
- `init()` registers `plugins.GRPCPlugin` with ID `tasks`.
- Requires `plugins.ServicePlugin`; retrieves `services.TasksService` and wraps it as `service{local: api.TasksClient}`.
- `type service`
  - Embeds `api.UnimplementedTasksServer`.
  - `Register(*grpc.Server)` wires `api.RegisterTasksServer`.
- All RPC methods are thin pass-through delegations (`Create`, `Start`, `Delete`, …, `Wait`).

**Dependencies**
- API contracts: `api/services/tasks/v1`.
- Plugin system: `plugin`, `registry`, `plugins`, `services`.
- gRPC server registration.

**Integration role**
- Adapter layer between containerd plugin framework and gRPC transport.
- Keeps transport concerns minimal; business logic remains in `local.go`.

**Risks / edge cases**
- Very low local logic risk; behavior/regressions mainly come from underlying `local` implementation.
- Any mismatch between registered ServicePlugin ID and expected tasks service would break initialization.

**Study notes**
- Use this file to map RPC surface quickly; then inspect corresponding methods in `local.go` for behavior.
- Good reference for plugin wiring pattern: `GRPCPlugin` delegating to a `ServicePlugin`.

