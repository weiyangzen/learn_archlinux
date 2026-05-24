# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/leases/proxy/manager.go

Source group: `group-033149-9062595a9cd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/leases/proxy/manager.go`

### Purpose
Implements a `leases.Manager` adapter (`proxyManager`) that forwards lease operations over gRPC via `leasesapi.LeasesClient`. It is the client-side proxy layer for containerd lease management.

### Important symbols and behavior
- `type proxyManager struct { client leasesapi.LeasesClient }`
  - Holds the generated gRPC client.
- `NewLeaseManager(client)`:
  - Constructor returning `leases.Manager` interface, hiding transport details.
- `Create(ctx, opts...)`:
  - Applies `leases.Opt` functions to a local `leases.Lease`.
  - Sends `CreateRequest` with `ID` and `Labels`.
  - Maps response into domain `leases.Lease`, including `CreatedAt` conversion with `protobuf.FromTimestamp`.
- `Delete(ctx, lease, opts...)`:
  - Applies `leases.DeleteOpt` into `leases.DeleteOptions`.
  - Sends `DeleteRequest` with `ID` and `Sync` (`Synchronous` option).
- `List(ctx, filters...)`:
  - Sends `ListRequest` with filter strings.
  - Converts API leases slice to domain leases slice.
- `AddResource`, `DeleteResource`:
  - Map `leases.Resource` to API `Resource` and call corresponding RPC.
- `ListResources`:
  - Fetches and maps API resources to domain resources.
- Error handling pattern:
  - All RPC errors are normalized through `errgrpc.ToNative(...)`.

### Dependencies
- `leasesapi` (`github.com/containerd/containerd/api/services/leases/v1`): gRPC service/request/response/resource types.
- `leases` (`.../core/leases`): domain interfaces/types/options.
- `errgrpc` (`github.com/containerd/errdefs/pkg/errgrpc`): gRPC-to-native error translation.
- `protobuf` (`.../pkg/protobuf`): timestamp conversion from protobuf types.
- `context`: cancellation/deadline propagation to RPC calls.

### Integration role
This file is a transport boundary implementation: callers use the high-level `leases.Manager` interface, while this proxy serializes requests to the remote lease service and deserializes responses back into core types. It decouples business-facing lease operations from direct protobuf/gRPC usage.

### Risks and edge considerations
- Option functions (`leases.Opt`, `leases.DeleteOpt`) can fail before network calls; callers must handle preflight errors.
- `Create` only forwards `ID`/`Labels`; any additional local lease fields are not transmitted.
- Timestamp conversion assumes server returns valid protobuf timestamps.
- Error semantics depend on correct `errgrpc.ToNative` mappings.
- No local validation of resource/lease IDs; relies on server-side validation.

### Study notes
- This is a thin proxy with minimal logic; most behavior is defined by:
  1. `leases.Manager` contract,
  2. lease gRPC API definitions,
  3. error mapping rules in `errgrpc`.
- For deeper understanding, inspect:
  - server-side lease service implementation,
  - `core/leases` option helpers and `DeleteOptions`,
  - filter syntax expectations used by `List(filters...)`.

