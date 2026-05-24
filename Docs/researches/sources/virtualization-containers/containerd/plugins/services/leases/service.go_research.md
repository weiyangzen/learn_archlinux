# Research: sources/virtualization-containers/containerd/plugins/services/leases/service.go

Source group: `group-028594-bd4e096296c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/plugins/services/leases/service.go`

**Purpose**
- Implements the containerd gRPC `leases` service as a thin adapter over `core/leases.Manager`.
- Registers itself as plugin ID `leases` under `plugins.GRPCPlugin`, depending on `plugins.LeasePlugin` (`manager` instance).

**Important Symbols / Configuration**
- `init()` + `registry.Register(...)`: plugin wiring and dependency declaration.
- `type service struct { lm leases.Manager; api.UnimplementedLeasesServer }`: service implementation with embedded unimplemented server for forward-compatible gRPC interface changes.
- RPC handlers:
  - `Create`: builds `leases.Opt` from request (`WithLabels`, `WithID` or `WithRandomID`).
  - `Delete`: optional `leases.SynchronousDelete` when `r.Sync` is true.
  - `List`: passes filter strings directly to manager.
  - `AddResource` / `DeleteResource` / `ListResources`: lease-resource binding operations.
- `leaseToGRPC`: converts internal `leases.Lease` to API type, including `CreatedAt` via `protobuf.ToTimestamp`.
- Shared `empty` (`*ptypes.Empty`) singleton for empty responses.

**Dependencies**
- API surface: `github.com/containerd/containerd/api/services/leases/v1`.
- Core lease domain: `github.com/containerd/containerd/v2/core/leases`.
- Plugin framework: `github.com/containerd/plugin`, `registry`, `plugins`.
- Error translation: `github.com/containerd/errdefs/pkg/errgrpc`.
- Transport/runtime: `google.golang.org/grpc`.
- Timestamp conversion: `pkg/protobuf`.

**Integration Role**
- Serves as the gRPC boundary between external clients and internal lease manager logic.
- Keeps business logic in `leases.Manager`; this layer mainly validates/request-shapes data, forwards calls, and normalizes errors to gRPC status codes.
- Participates in containerd plugin lifecycle through `InitFn` and runtime server registration (`Register`).

**Risks / Edge Cases**
- Minimal input validation in this layer (e.g., assumes `r.Resource` is non-nil in resource RPCs); correctness relies on protobuf-generated/request-level guarantees or upstream validation.
- Direct forwarding of filter expressions to manager means malformed/expensive filters are handled downstream.
- `Create` ID behavior is bifurcated (random vs explicit), so caller expectations around deterministic IDs must be explicit.
- Error mapping quality depends on `errgrpc.ToGRPC`; unknown internal errors may surface as generic gRPC errors.

**Study Notes**
- This file is intentionally “thin”: useful to study as a reference for containerd service-plugin patterns (register -> resolve dependency -> wrap manager -> translate errors/types).
- To understand semantics (lease lifecycle, GC interaction, filter grammar, sync delete behavior), follow `leases.Manager` implementations rather than this service wrapper.

