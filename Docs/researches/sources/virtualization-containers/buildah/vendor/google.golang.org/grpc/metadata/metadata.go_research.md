# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/metadata/metadata.go

Source group: `group-028203-abbb515b5fa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/metadata/metadata.go`

### Purpose
Implements gRPC metadata primitives (`MD`) and context wiring for inbound/outbound metadata in Go. It normalizes keys to lowercase, supports multi-value headers, and provides safe copy semantics when reading from context.

### Important symbols and behavior
- `type MD map[string][]string`
  - Core metadata container; one key can have multiple values.
- Constructors:
  - `New(map[string]string) MD`: lowercases keys, one value per key.
  - `Pairs(kv ...string) MD`: builds from flat key/value list; panics on odd length.
- Mutators/accessors on `MD`:
  - `Get`, `Set`, `Append`, `Delete`, `Len`, `Copy`, `Join`.
  - All key-based methods lowercase keys before lookup/store.
- Context integration:
  - `NewIncomingContext`, `FromIncomingContext`, `ValueFromIncomingContext`.
  - `NewOutgoingContext`, `AppendToOutgoingContext`, `FromOutgoingContext`.
- Internal bridge:
  - `init()` assigns `internal.FromOutgoingContextRaw = fromOutgoingContextRaw`.
  - `fromOutgoingContextRaw` exposes unmerged outgoing metadata state for gRPC internals.
- Internal storage type:
  - `rawMD { md MD; added [][]string }` keeps base outgoing MD plus appended kv batches.

### Dependencies
- Standard library: `context`, `fmt`, `strings`.
- gRPC internal package: `google.golang.org/grpc/internal` (for raw outgoing metadata hook).

### Integration role
This is a foundational vendor file used by gRPC call paths to transport metadata through `context.Context` across client/server boundaries. It enforces case-insensitive key semantics and controls how appended outgoing metadata is accumulated then materialized.

### Risks and edge cases
- Panic-based validation:
  - `Pairs`, `AppendToOutgoingContext`, and `FromOutgoingContext` panic on odd kv length.
- Reserved keys:
  - Comments warn `grpc-` prefix is reserved; this file documents but does not enforce rejection.
- Mutability contract:
  - `NewIncomingContext`/`NewOutgoingContext` require caller not to mutate `md` after attach; violating this can cause shared-state issues.
- Case normalization subtleties:
  - Incoming/outgoing extraction lowercases keys defensively because contexts may carry non-helper-created maps.
- Context key isolation:
  - Uses unexported empty struct keys (`mdIncomingKey`, `mdOutgoingKey`) to avoid collisions.

### Study notes
- Understand why outgoing metadata is split into `raw.md` + `raw.added`: repeated append operations avoid immediate full merge; merge is deferred to `FromOutgoingContext`.
- `ValueFromIncomingContext` first tries exact map lookup, then `EqualFold` scan for robustness with non-normalized maps.
- `Copy`/`copyOf` are central to avoiding accidental slice aliasing when exposing metadata values.

