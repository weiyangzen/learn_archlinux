# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/metadata/metadata.go

Source group: `group-037736-8d9d991c1ff9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/metadata/metadata.go`

**Purpose**
- Implements gRPC metadata container (`MD`) and context plumbing for incoming/outgoing metadata.
- Normalizes metadata keys to lowercase and provides helpers to build, merge, and retrieve metadata safely.

**Important symbols / configuration**
- `type MD map[string][]string`: core metadata type (multi-value per key).
- Constructors/helpers: `New`, `Pairs`, `Join`, `Copy`, `Get`, `Set`, `Append`, `Delete`, `Len`.
- Context APIs:
  - Incoming: `NewIncomingContext`, `FromIncomingContext`, `ValueFromIncomingContext`
  - Outgoing: `NewOutgoingContext`, `AppendToOutgoingContext`, `FromOutgoingContext`
- Internal transport shape: `rawMD { md MD; added [][]string }` used to preserve base metadata plus appended kv chunks.
- `init()` wires `internal.FromOutgoingContextRaw = fromOutgoingContextRaw` (grpc-internal hook).

**Dependencies**
- Standard: `context`, `fmt`, `strings`.
- gRPC internal package: `google.golang.org/grpc/internal` for raw outgoing metadata access.

**Integration role**
- This is foundational glue between application code and gRPC transport/interceptors: callers attach metadata to `context.Context`, and grpc internals later read/merge/normalize before sending or after receiving.
- Vendored under Skopeo tree, so behavior is pinned to this grpc version.

**Risks / edge cases**
- `Pairs` and `AppendToOutgoingContext` panic on odd kv length (call-site validation required).
- Comments say `"grpc-"` keys are reserved, but this file does not enforce rejection.
- `MD` is mutable map/slices; docs say “must not be modified after calling context setters” but not enforced.
- `ValueFromIncomingContext` first does exact key lookup, then case-insensitive scan (`EqualFold`) across map; scan is O(n).
- `fromOutgoingContextRaw` returns unmerged/raw data; consumers must lowercase keys themselves per comment.

**Study notes**
- Prefer `AppendToOutgoingContext` for additive metadata, `NewOutgoingContext` for overwrite semantics.
- `From*Context` returns copied slices (defensive copy), reducing accidental aliasing on reads.
- Key normalization is pervasive; any non-helper-created `MD` is still normalized at extraction time.

