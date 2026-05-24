# Research: sources/virtualization-containers/containerd/plugins/services/sandbox/controller_service_test.go

Source group: `group-028598-b53a4982c6c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/services/sandbox/controller_service.go`

- **Purpose**
  - Implements gRPC `api.ControllerServer` for sandbox lifecycle/control operations (`Create`, `Start`, `Stop`, `Wait`, `Status`, `Shutdown`, `Metrics`, `Update`).
  - Registers plugin ID `sandbox-controllers` (`plugins.GRPCPlugin`) and wires available sandbox controller backends.

- **Important symbols / configuration**
  - `init()` plugin registration:
    - Requires `PodSandboxPlugin`, `SandboxControllerPlugin`, `EventPlugin`.
    - Merges both old/new controller plugin types into `map[string]sandbox.Controller`.
    - Fails init with `plugin.ErrPluginNotFound` if no controllers found.
  - `controllerService`:
    - `sc map[string]sandbox.Controller`
    - `publisher events.Publisher`
  - `getController(name string)`:
    - Empty name -> `ErrInvalidArgument`
    - Unknown name -> `ErrNotFound`
  - Event topics emitted:
    - `"/sandboxes/create"`, `"/sandboxes/start"`, `"/sandboxes/exit"`.

- **Dependencies**
  - gRPC/protobuf (`grpc`, `anypb`)
  - containerd APIs (`api/services/sandbox/v1`, `api/events`)
  - core sandbox/mount/events abstractions
  - error mapping via `errgrpc` and `errdefs`
  - plugin registry framework.

- **Integration role**
  - Acts as the runtime control-plane bridge between external gRPC callers and concrete sandbox controller implementations.
  - Normalizes request->core type conversion (`sandbox.FromProto`, `mount.FromProto`) and core->API mapping.
  - Publishes lifecycle events for downstream subscribers.

- **Risks / edge cases**
  - `Update` nil sandbox returns plain `fmt.Errorf("sandbox can not be nil")` (not wrapped with `errdefs`), so gRPC status mapping may be less specific.
  - `Stop` logs `"delete sandbox"` (message mismatch; cosmetic but confusing in ops logs).
  - Event publish failure causes RPC failure after successful controller action (possible action/event consistency tradeoff).
  - Controller map key collisions when both legacy/new plugin types share same name: later assignment wins silently.

- **Study notes**
  - Good example of migration compatibility (`PodSandboxPlugin` + `SandboxControllerPlugin`).
  - `Status` defensively ensures non-nil `Extra` in response.
  - Timeout conversion in `Stop`: `req.TimeoutSecs * time.Second` via `sandbox.WithTimeout`.

---

### `sources/virtualization-containers/containerd/plugins/services/sandbox/controller_service_test.go`

- **Purpose**
  - Unit tests for `controllerService` behavior using `stubController`.
  - Verifies delegation, error surface, and key field mappings across controller RPC methods.

- **Important symbols / configuration**
  - `stubController` captures last call args and injects per-method errors.
  - `newTestService()` builds service with one controller key `"test"` and in-memory event exchange (`exchange.NewExchange()`).
  - `nsCtx()` injects namespace `"testing"` for context-sensitive operations.
  - Fixed timestamps: `createdAt`, `exitedAt` for deterministic assertions.

- **Dependencies**
  - `testing`, `testify/assert`, `testify/require`
  - gRPC status/codes for error-code assertions
  - containerd sandbox API/core types and namespace package.

- **Integration role**
  - Documents expected contract of gRPC layer:
    - sandboxer lookup validation (`InvalidArgument`, `NotFound`)
    - request-to-controller forwarding (IDs, options, fields)
    - response field propagation (PID, labels, status data, extra payload).

- **Risks / gaps**
  - Does not assert event publication side effects or failure paths (`Publish` errors).
  - `Stop` timeout option not validated by stub (method ignores `StopOpt`).
  - Error mapping checked mainly for controller lookup; less coverage of method-specific `errgrpc.ToGRPCf` wrapping.
  - No test for plugin init wiring/legacy-vs-v2 controller merge behavior.

- **Study notes**
  - Useful reference for expected behavior of `Status.Extra` nil handling (response must still contain non-nil `Any`).
  - `Create` path tests both explicit `Sandbox` proto and fallback `SandboxID` construction.

---

### `sources/virtualization-containers/containerd/plugins/services/sandbox/store_local.go`

- **Purpose**
  - Registers local sandbox store plugin implementation under `plugins.SandboxStorePlugin` with ID `"local"`.

- **Important symbols / configuration**
  - `init()` plugin registration:
    - Requires `plugins.MetadataPlugin`.
    - `InitFn` fetches metadata DB and returns `metadata.NewSandboxStore(...)`.

- **Dependencies**
  - containerd plugin framework (`plugin`, `registry`, `plugins`)
  - metadata subsystem (`core/metadata`).

- **Integration role**
  - Provides persistence backend used by sandbox store gRPC service.
  - Binds sandbox metadata storage to containerd metadata DB.

- **Risks / edge cases**
  - Hard cast `m.(*metadata.DB)` assumes plugin returns exact type; mismatch would panic.
  - Single implementation ID `"local"` couples callers expecting that ID.

- **Study notes**
  - Very thin adapter file; key behavior lives in `core/metadata` sandbox store implementation.

---

### `sources/virtualization-containers/containerd/plugins/services/sandbox/store_service.go`

- **Purpose**
  - Implements gRPC `api.StoreServer` CRUD/list operations over `sandbox.Store`.
  - Registers plugin ID `"sandboxes"` (`plugins.GRPCPlugin`).

- **Important symbols / configuration**
  - `init()`:
    - Requires `plugins.SandboxStorePlugin`.
    - Explicitly resolves store by ID `"local"` via `ic.GetByID(...)`.
  - `sandboxService` methods:
    - `Create`, `Update`, `List`, `Get`, `Delete`
    - Converts between API proto (`types.Sandbox`) and core `sandbox.Sandbox`.
  - Error conversion: `errgrpc.ToGRPC`.

- **Dependencies**
  - gRPC server registration
  - containerd sandbox API/types
  - core sandbox store interface
  - logging and plugin registry packages.

- **Integration role**
  - Metadata-plane API endpoint for sandbox records (distinct from runtime control in controller service).
  - Encapsulates store backend behind stable gRPC API and conversion helpers.

- **Risks / edge cases**
  - Hard dependency on store ID `"local"` reduces backend flexibility unless additional wiring changes are made.
  - No local request validation; relies on store layer for semantic checks.
  - Logs include full request objects, which may increase log verbosity/sensitivity.

- **Study notes**
  - Clear separation of concerns: this file handles persistent descriptors; lifecycle actions are in `controller_service.go`.
  - `List` allocates result slice once and fills by index; straightforward mapping path.

