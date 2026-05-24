# Research: sources/virtualization-containers/containerd/core/sandbox/proxy/controller.go

Source group: `group-028412-60b34a085c23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/sandbox/proxy/controller.go`

**Purpose**
- Implements `sandbox.Controller` as a remote gRPC proxy (`remoteSandboxController`) for sandbox lifecycle/control operations.

**Important symbols / configuration**
- `remoteSandboxController{client, sandboxerName}`: binds all calls to one sandboxer.
- `NewSandboxController(...)`: constructor returning the interface type.
- Lifecycle methods: `Create`, `Start`, `Platform`, `Stop`, `Shutdown`, `Wait`, `Status`, `Metrics`, `Update`.
- `Wait` has explicit retry/backoff on `errdefs.Unavailable` (128ms doubling up to 4096ms).

**Dependencies**
- gRPC API: `api/services/sandbox/v1` (`ControllerClient`, request/response protos).
- Domain conversions: `sandbox.ToProto`, `mount.ToProto`, `typeurl.MarshalProto`.
- Error mapping: `errgrpc.ToNative`, `errdefs.IsUnavailable`.
- Platform/status types: OCI `imagespec.Platform`, `types.Metric`.

**Integration role**
- Adapter layer between internal `core/sandbox` interfaces and remote sandbox controller service.
- Normalizes protobuf responses into internal structs (`sandbox.ControllerInstance`, `sandbox.ExitStatus`, `sandbox.ControllerStatus`).
- Ensures RPC errors become containerd-native errors.

**Risks / edge cases**
- `Stop`: `TimeoutSecs` uses `uint32(soptions.Timeout.Seconds())`; fractional seconds are truncated, negative duration would convert badly if not validated upstream.
- `Wait`: on context cancellation branch it returns last gRPC unavailable error, not `ctx.Err()`, which may obscure cancellation reason.
- `Update`: request does not include `Sandboxer` unlike most other methods; could be intentional API design, but worth confirming for multi-sandboxer routing.
- Retry loop has no jitter; synchronized reconnect storms are possible under fleet-wide outages.

**Study notes**
- This file is a pure proxy/translation layer; behavior correctness mostly depends on API contract and upstream option validation.
- `Wait` is the only method with resilience logic; others are one-shot RPCs.

---

### `sources/virtualization-containers/containerd/core/sandbox/proxy/store.go`

**Purpose**
- Implements `sandbox.Store` (`sb.Store`) as a remote gRPC metadata-store proxy (`remoteSandboxStore`).

**Important symbols / configuration**
- `remoteSandboxStore{client api.StoreClient}` and `NewSandboxStore(...)`.
- CRUD/list methods: `Create`, `Update`, `Get`, `List`, `Delete`.
- Uses field-path updates (`fieldpaths ...string`) for partial metadata updates.

**Dependencies**
- gRPC API: `api/services/sandbox/v1` (`StoreClient` and store request/response protos).
- Domain conversion helpers: `sb.ToProto`, `sb.FromProto`.
- Error translation: `errgrpc.ToNative`.

**Integration role**
- Thin transport adapter for sandbox metadata persistence/query.
- Converts list responses to internal slice of `sb.Sandbox`.
- Keeps store interactions interface-driven (`sb.Store`) so callers stay decoupled from transport.

**Risks / edge cases**
- No local validation of IDs/filters/field paths; malformed input relies on server-side rejection.
- `Delete` always maps returned error via `errgrpc.ToNative`; nil-safe behavior depends on `ToNative` implementation (commonly safe, but worth verifying in tests).
- As with controller proxy, this layer adds minimal policy; semantics come from remote store service.

**Study notes**
- Extremely thin wrapper: most test value is in conversion correctness and error mapping consistency.
- Good target for contract tests against mocked `StoreClient` to verify field propagation and proto/domain round-trip behavior.

