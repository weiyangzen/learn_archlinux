# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/buildid/metadata.go

Source group: `group-033547-8c8973087cb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/client/buildid/metadata.go`

### Purpose
Provides a tiny helper layer for attaching and extracting a BuildKit build ID through gRPC metadata using a fixed key.

### Important symbols / configuration
- `metadataKey` (package var): `"buildkit-controlapi-buildid"`
  - Hardcoded protocol key shared by sender/receiver.
- `AppendToOutgoingContext(ctx, id) context.Context`
  - Adds `metadataKey=id` to outgoing gRPC context only when `id != ""`.
  - Leaves context unchanged for empty IDs.
- `FromIncomingContext(ctx) string`
  - Reads incoming gRPC metadata and returns the build ID only if exactly one value is present for `metadataKey`.
  - Returns `""` if metadata missing, key missing, or multiple values present.

### Dependencies
- Go `context` package.
- `google.golang.org/grpc/metadata` for metadata propagation APIs:
  - `AppendToOutgoingContext`
  - `FromIncomingContext`
  - `MD.Get`

### Integration role
- Acts as a low-level interoperability utility between BuildKit client/server layers.
- Standardizes how build ID is propagated over RPC boundaries without exposing raw metadata operations everywhere.
- Supports correlation/tracing-like behavior for control API calls by carrying build identity in request context.

### Risks / edge cases
- `FromIncomingContext` rejects multi-valued keys (`len(ids) != 1`), which is strict and may drop usable IDs if intermediaries duplicate headers.
- Silent failure mode (`""`) for all invalid/missing cases can hide propagation issues unless callers log/validate.
- `metadataKey` must remain consistent across all participants; key drift breaks compatibility.

### Study notes
- This file is protocol-glue, not business logic.
- Behavior intentionally favors “safe default empty string” over errors.
- If debugging missing build IDs, inspect both outgoing context creation and inbound metadata cardinality.

