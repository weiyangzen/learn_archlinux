# Research: sources/virtualization-containers/containerd/core/leases/proxy/manager.go

Source group: `group-028385-fc282679db7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/leases/proxy/manager.go`

### Purpose
Implements a gRPC-backed `leases.Manager` adapter (`proxyManager`) that forwards lease lifecycle and lease-resource operations to `leasesapi.LeasesClient`, converting API payloads/errors into core `leases` types.

### Important symbols / configuration
- `type proxyManager struct { client leasesapi.LeasesClient }`
  - Thin transport proxy; all behavior depends on remote lease service.
- `NewLeaseManager(client leasesapi.LeasesClient) leases.Manager`
  - Factory returning interface type for dependency injection.
- `Create(ctx, opts...)`
  - Applies `leases.Opt` into local `leases.Lease` seed, sends `CreateRequest{ID, Labels}`.
  - Maps response into `leases.Lease` and converts timestamp via `protobuf.FromTimestamp`.
- `Delete(ctx, lease, opts...)`
  - Applies `leases.DeleteOpt` into `leases.DeleteOptions`; only `Synchronous` is used (`DeleteRequest.Sync`).
- `List(ctx, filters...)`
  - Passes server-side filter strings directly.
- `AddResource`, `DeleteResource`, `ListResources`
  - Converts between `leases.Resource` and API `leasesapi.Resource`.
- Error handling
  - Every RPC error normalized through `errgrpc.ToNative(err)` for containerd-native error semantics.

### Dependencies
- `leasesapi` (`api/services/leases/v1`): generated gRPC service/client and protobuf request/response structs.
- `leases` (`core/leases`): domain interfaces/types (`Manager`, `Lease`, `Resource`, options).
- `errgrpc` (`errdefs/pkg/errgrpc`): gRPC→native error translation.
- `protobuf` (`pkg/protobuf`): timestamp conversion.

### Integration role
Acts as client-side boundary between higher-level containerd components and lease service transport:
- Lets code depend on `leases.Manager` while using remote gRPC implementation.
- Preserves domain type usage in callers (no protobuf leakage outside proxy layer).
- Centralizes API/type conversion and error normalization for lease operations.

### Risks / caveats
- Minimal local validation: invalid IDs/labels/filters rely on server rejection.
- Option behavior is partially explicit: only fields wired in this file are effective (e.g., delete uses `Synchronous` only).
- Conversion assumes response fields exist (`resp.Lease`, `resp.Leases[i]`); malformed server behavior could surface as runtime issues.
- Filter strings are opaque pass-through; misuse can silently change query behavior.

### Study notes
- This is a classic “transport adapter” pattern: domain interface in, RPC out, domain interface back.
- Good file to trace lease API contract mapping end-to-end (method-by-method parity with RPCs).
- When debugging lease behavior, check both this proxy and server-side lease service for semantic mismatches.

