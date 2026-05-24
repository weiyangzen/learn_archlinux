# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/metadata/metadata.go

Source group: `group-034467-cb000e63817f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/metadata/metadata.go`

### Purpose
Implements gRPC metadata container semantics (`MD`) plus context attachment/extraction for incoming and outgoing RPC metadata. It normalizes keys to lowercase, supports multi-valued headers, and provides merge behavior for layered outgoing metadata.

### Important Symbols / Configuration
- `type MD map[string][]string`: core metadata map.
- Constructors:
  - `New(map[string]string) MD`
  - `Pairs(kv ...string) MD` (panics on odd arg count)
- Mutators/accessors:
  - `Get`, `Set`, `Append`, `Delete`, `Copy`, `Len`, `Join`
- Context APIs:
  - `NewIncomingContext`, `FromIncomingContext`, `ValueFromIncomingContext`
  - `NewOutgoingContext`, `AppendToOutgoingContext`, `FromOutgoingContext`
- Internal bridge:
  - `init()` assigns `internal.FromOutgoingContextRaw = fromOutgoingContextRaw`
  - `rawMD{md MD, added [][]string}` stores base outgoing metadata + appended kv batches.
- Key behavior:
  - keys are lowercased on write paths in this file.
  - comments state `grpc-` prefix is reserved, but this file does not enforce that.
  - comments describe allowed key charset, but no runtime validation here.

### Dependencies
- Stdlib: `context`, `fmt`, `strings`
- Internal gRPC package: `google.golang.org/grpc/internal` (hook for raw outgoing metadata access).

### Integration Role
This is the canonical metadata utility layer used by higher gRPC client/server code to:
- carry metadata through `context.Context`,
- merge repeated `AppendToOutgoingContext` calls without immediate materialization,
- materialize normalized outgoing metadata at send time (`FromOutgoingContext`),
- safely copy slices to avoid accidental mutation leaks.

### Risks / Edge Cases
- Panic-driven validation for odd kv inputs in `Pairs`, `AppendToOutgoingContext`, and sanity check in `FromOutgoingContext`.
- `NewIncomingContext`/`NewOutgoingContext` docs require caller not to mutate provided `MD`; no deep copy on store.
- No key charset or reserved-prefix enforcement in this file despite documentation; enforcement must happen elsewhere (or not at all).
- `ValueFromIncomingContext` first does exact map lookup before case-insensitive scan; mixed-case external maps work, but with extra linear scan.
- Comment drift risk: `fromOutgoingContextRaw` comment says appended kv may not be lowercased, but `AppendToOutgoingContext` does lowercase keys.

### Study Notes
- Design intentionally separates “raw appended batches” (`rawMD.added`) from merged map for cheap incremental appends.
- Extraction functions defensively copy value slices (`copyOf`) to reduce aliasing side effects.
- Unexported context key types (`mdIncomingKey`, `mdOutgoingKey`) avoid collisions with other context values.

