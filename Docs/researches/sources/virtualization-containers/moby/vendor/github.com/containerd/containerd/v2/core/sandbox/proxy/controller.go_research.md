# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/sandbox/proxy/controller.go

Source group: `group-033160-f00a11d26e92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/sandbox/proxy/controller.go`

- **Purpose**: Implements `sandbox.Controller` as a gRPC proxy (`remoteSandboxController`) for sandbox lifecycle and runtime operations against containerd’s sandbox controller service.
- **Important symbols/config**:
  - `remoteSandboxController { client api.ControllerClient, sandboxerName string }`: carries RPC client plus sandboxer routing key.
  - `NewSandboxController(...)`: constructor returning interface type `sandbox.Controller`.
  - Lifecycle/ops methods: `Create`, `Start`, `Platform`, `Stop`, `Shutdown`, `Wait`, `Status`, `Metrics`, `Update`.
  - `Wait` retry logic: exponential backoff from `128ms` to `4096ms` on `errdefs.IsUnavailable`.
  - `Stop` timeout mapping: `StopOptions.Timeout` converted to `uint32 TimeoutSecs`.
- **Dependencies**:
  - API and transport: `api/services/sandbox/v1`, `errgrpc` for gRPC->native error conversion.
  - Domain conversions: `sandbox.ToProto`, `mount.ToProto`, `typeurl.MarshalProto`, `imagespec.Platform`.
  - Error classification: `errdefs.IsUnavailable`.
- **Integration role**:
  - Adapter between internal sandbox interfaces and protobuf RPC service.
  - Ensures callers operate on internal types while remote service receives proto requests.
  - Uses `sandboxerName` on most requests to target the appropriate sandbox backend.
- **Risks / edge cases**:
  - `Update` request does **not** set `Sandboxer` (unlike most methods); behavior depends on server expectations.
  - `Stop` timeout uses seconds and `uint32`; sub-second precision is dropped and very large durations could overflow.
  - `Wait` retries only on `Unavailable`; other transient classes won’t retry.
  - `Wait` returns last converted gRPC error when context is canceled during backoff, not `ctx.Err()`.
  - `Create` marshals opaque options with `typeurl`; wrong type registration can fail at runtime.
- **Study notes**:
  - This file is a thin proxy layer: most logic is request shaping, conversion, and error normalization.
  - Reliability logic is intentionally concentrated in `Wait` to handle controller-process restarts/disconnects.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/sandbox/proxy/store.go`

- **Purpose**: Implements `sandbox.Store` (`remoteSandboxStore`) as a low-level gRPC metadata client for sandbox records (CRUD + list).
- **Important symbols/config**:
  - `remoteSandboxStore { client api.StoreClient }`.
  - `NewSandboxStore(...)`: constructor returning `sb.Store`.
  - Methods: `Create`, `Update`, `Get`, `List`, `Delete`.
  - Conversion path: `sb.ToProto` on writes, `sb.FromProto` on reads/lists.
  - `List(filters ...string)`: passes filter expressions straight to service.
- **Dependencies**:
  - API client: `api/services/sandbox/v1` store RPCs.
  - Error conversion: `errgrpc.ToNative`.
  - Sandbox model package alias `sb` (`core/sandbox`).
- **Integration role**:
  - Storage-facing companion to controller proxy: manages persisted sandbox metadata while controller handles runtime lifecycle.
  - Keeps interface boundary stable for callers by hiding protobuf and gRPC error forms.
- **Risks / edge cases**:
  - No client-side validation of IDs/filters/field paths; malformed inputs fail remotely.
  - `Delete` always returns converted error from `errgrpc.ToNative(err)`; success path depends on `nil` handling there.
  - Field-path partial updates rely on server-side semantics; incorrect paths may silently no-op or error.
- **Study notes**:
  - Very thin transport adapter with minimal policy logic.
  - Useful contrast with `controller.go`: store proxy has no retry/backoff behavior and is purely request/response mapping.

