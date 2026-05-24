# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/sandbox/controller.go

Source group: `group-033159-48fa42f6bbe6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/sandbox/bridge.go`
- **Purpose:** Adapts sandbox RPC clients so callers can always use `api.TTRPCSandboxService`, regardless of whether the underlying transport is TTRPC or gRPC.
- **Important symbols/configuration:** `NewClient(client interface{})`, `grpcBridge`, compile-time interface check `var _ api.TTRPCSandboxService = (*grpcBridge)(nil)`, and pass-through methods (`CreateSandbox`, `StartSandbox`, `Platform`, `StopSandbox`, `WaitSandbox`, `SandboxStatus`, `PingSandbox`, `ShutdownSandbox`, `SandboxMetrics`).
- **Dependencies:** `github.com/containerd/ttrpc`, `google.golang.org/grpc`, sandbox runtime API package `api/runtime/sandbox/v1`.
- **Integration role:** Transport-bridge layer used by higher-level sandbox code to avoid branching on protocol at every call site.
- **Risks:** Unsupported client types fail at runtime (`unsupported client type %T`); no retry/timeout/error enrichment here; API drift is partly mitigated by interface assertion but behavior remains thin forwarding.
- **Study notes:** This file is intentionally minimal; it is a compatibility shim, not business logic.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/sandbox/controller.go`
- **Purpose:** Defines runtime-facing sandbox control contract plus creation/stop option plumbing.
- **Important symbols/configuration:** `CreateOptions`, `CreateOpt`, `WithRootFS`, `WithOptions` (marshals arbitrary options via `typeurl.MarshalAny`), `WithNetNSPath`, `WithAnnotations`; `StopOptions`, `StopOpt`, `WithTimeout`; `Controller` interface; runtime result structs `ControllerInstance`, `ExitStatus`, `ControllerStatus`.
- **Dependencies:** `mount.Mount`, `typeurl/v2`, OCI `imagespec.Platform`, containerd `types.Metric`, `context`, `time`.
- **Integration role:** Core abstraction that sandbox controller implementations (shim-backed) satisfy; used by containerd client/runtime orchestration logic.
- **Risks:** `WithAnnotations`/`WithRootFS` assign references directly (caller mutation can leak); `Update(...fields)` uses raw field-path strings (no compile-time validation); status `State` is free-form string.
- **Study notes:** Separates lifecycle control from persistence; compare this interface with `Store` in `store.go` for metadata vs runtime boundaries.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/sandbox/helpers.go`
- **Purpose:** Converts between internal `sandbox.Sandbox` model and protobuf `types.Sandbox`.
- **Important symbols/configuration:** `ToProto(*Sandbox) *types.Sandbox`, `FromProto(*types.Sandbox) Sandbox`; extension/spec/runtime-option conversion through `typeurl.MarshalProto`; timestamp conversion through `pkg/protobuf` helpers.
- **Dependencies:** `github.com/containerd/containerd/api/types`, `pkg/protobuf`, `pkg/protobuf/types` (`Any`), `typeurl/v2`.
- **Integration role:** Serialization boundary used when passing sandbox metadata through API/storage layers that rely on protobuf structs.
- **Risks:** `FromProto` assumes `sandboxpb.Runtime` is non-nil; malformed/partial protobuf input could panic if invariants are broken upstream.
- **Study notes:** Extension map is copied key-by-key but values stay as `Any`; no deep semantic validation occurs here.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/sandbox/store.go`
- **Purpose:** Defines sandbox metadata model and CRUD store interface, plus convenience methods for labels/extensions.
- **Important symbols/configuration:** `Sandbox` struct (ID, Labels, Runtime, Spec, Sandboxer, CreatedAt/UpdatedAt, Extensions), `RuntimeOpts`, `Store` interface (`Create`, `Update`, `Get`, `List`, `Delete`), helpers `AddExtension`, `AddLabel`, `GetExtension`, `GetLabel`.
- **Dependencies:** `context`, `time`, `fmt`, `github.com/containerd/typeurl/v2`, `github.com/containerd/errdefs`.
- **Integration role:** Persistence contract for sandbox metadata DB layer; feeds serialization helpers (`helpers.go`) and runtime control workflows (`controller.go`).
- **Risks:** No locking/thread-safety in map mutation helpers; extension encoding/decoding depends on correct typeurl registration; label/extension key validity is not enforced here.
- **Study notes:** `GetExtension` returns `errdefs.ErrNotFound` directly when absent; `GetLabel` wraps not-found with additional context string.

