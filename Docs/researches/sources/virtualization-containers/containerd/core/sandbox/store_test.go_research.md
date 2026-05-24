# Research: sources/virtualization-containers/containerd/core/sandbox/store_test.go

Source group: `group-028411-e9d9bfbf702f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/sandbox/bridge.go`
- **Purpose:** Transport adapter that returns a sandbox client implementing `api.TTRPCSandboxService` for either native TTRPC or gRPC connections.
- **Important symbols/configuration:**  
  - `NewClient(client any)` type-switches on `*ttrpc.Client` vs `grpc.ClientConnInterface`.  
  - `grpcBridge` wraps `api.SandboxClient` and forwards all sandbox RPCs (`CreateSandbox`, `StartSandbox`, `Platform`, `StopSandbox`, `WaitSandbox`, `SandboxStatus`, `PingSandbox`, `ShutdownSandbox`, `SandboxMetrics`).  
  - Compile-time interface assertion: `var _ api.TTRPCSandboxService = (*grpcBridge)(nil)`.
- **Dependencies:** `github.com/containerd/ttrpc`, `google.golang.org/grpc`, generated API package `api/runtime/sandbox/v1`.
- **Integration role:** Normalizes client-side call path so upper layers can program against one service interface regardless of wire protocol.
- **Risks:**  
  - Runtime failure for unsupported `client` type (`fmt.Errorf("unsupported client type %T", client)`).  
  - Adapter is pass-through only; no retry/timeout/translation logic beyond method mapping.
- **Study notes:** This is a compatibility bridge; behavioral semantics are inherited from underlying generated clients.

### `sources/virtualization-containers/containerd/core/sandbox/controller.go`
- **Purpose:** Defines the runtime-facing sandbox control contract and option patterns for create/stop operations.
- **Important symbols/configuration:**  
  - `CreateOptions` (`Rootfs`, `Options`, `NetNSPath`, `Annotations`) + functional options `WithRootFS`, `WithOptions`, `WithNetNSPath`, `WithAnnotations`.  
  - `StopOptions` with optional pointer timeout and `WithTimeout`.  
  - `Controller` interface lifecycle: `Create`, `Start`, `Platform`, `Stop`, `Wait`, `Status`, `Shutdown`, `Metrics`, `Update`.  
  - Status structs: `ControllerInstance`, `ExitStatus`, `ControllerStatus`.
- **Dependencies:** `mount.Mount`, `typeurl.Any`, OCI `imagespec.Platform`, `types.Metric`, `time`.
- **Integration role:** Core abstraction between containerd and shim/sandboxer implementations; enables pluggable sandbox runtime backends.
- **Risks:**  
  - `WithOptions` can fail at marshal time; caller must handle.  
  - `ControllerStatus.State` is stringly-typed (no enum guard).  
  - Pointer timeout semantics mean “unset” vs “zero” is significant and easy to misuse.
- **Study notes:** The comments clarify distinction between per-sandbox `CreateOptions.Options` and global runtime options passed at shim startup.

### `sources/virtualization-containers/containerd/core/sandbox/helpers.go`
- **Purpose:** Converts internal `Sandbox` model to/from protobuf `types.Sandbox`.
- **Important symbols/configuration:**  
  - `ToProto(*Sandbox) *types.Sandbox` marshals runtime/spec/extensions and timestamps.  
  - `FromProto(*types.Sandbox) Sandbox` reconstructs internal struct and maps extension anys directly.
- **Dependencies:** `api/types` protobuf model, `typeurl`, containerd protobuf timestamp helpers (`pkg/protobuf`), gogo `Any`.
- **Integration role:** Serialization boundary between metadata/runtime internals and API/storage protobuf representations.
- **Risks:**  
  - Assumes presence of `sandboxpb.Runtime` in `FromProto`; malformed protobuf could panic if nil.  
  - Marshal helpers (`typeurl.MarshalProto`) do not return errors here, so failures become implicit/opaque depending on implementation.
- **Study notes:** Extension handling is map-copy style, preserving arbitrary typed metadata payloads.

### `sources/virtualization-containers/containerd/core/sandbox/store.go`
- **Purpose:** Defines sandbox metadata model, store interface, and convenience helpers for labels/extensions.
- **Important symbols/configuration:**  
  - `Sandbox` fields: identity, labels, runtime, spec, sandboxer, timestamps, extensions.  
  - `RuntimeOpts` carries runtime name + typed options.  
  - `Store` interface: `Create`, `Update`, `Get`, `List`, `Delete`.  
  - Helper methods: `AddExtension`, `GetExtension`, `AddLabel`, `GetLabel`.
- **Dependencies:** `context`, `time`, `typeurl`, `errdefs` (`ErrNotFound`).
- **Integration role:** Metadata contract used by containerd components to persist/query sandbox definitions independent of execution state.
- **Risks:**  
  - `GetExtension` directly indexes `s.Extensions`; nil map is safe in Go, but caller may treat not-found vs uninitialized ambiguously.  
  - `GetLabel` wraps `ErrNotFound` with formatted message; callers relying on strict error matching must use `errors.Is`.  
  - No validation of IDs/label keys/options at this layer.
- **Study notes:** `AddExtension` lazily initializes map and uses `typeurl.MarshalAny`, making extension schema registration critical at runtime.

### `sources/virtualization-containers/containerd/core/sandbox/store_test.go`
- **Purpose:** Unit test validating extension round-trip marshal/unmarshal helpers on `Sandbox`.
- **Important symbols/configuration:**  
  - Registers local type via `typeurl.Register(&test{})`.  
  - Exercises `AddExtension` then `GetExtension`; asserts value integrity with testify.
- **Dependencies:** `testing`, `typeurl/v2`, `testify/assert`.
- **Integration role:** Guards the typed-extension mechanism used by metadata helpers.
- **Risks:**  
  - Narrow coverage: only happy-path for one registered type; no tests for missing extension, unmarshal failure, or label helpers.
- **Study notes:** Demonstrates required pattern: register concrete type before marshaling/unmarshaling through `typeurl`.

