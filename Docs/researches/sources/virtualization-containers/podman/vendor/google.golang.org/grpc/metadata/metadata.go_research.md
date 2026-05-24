# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/metadata/metadata.go

Source group: `group-035981-76fac029e9a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/metadata/metadata.go`

**Purpose**
- Implements gRPC metadata container (`MD`) and context plumbing for incoming/outgoing metadata.
- Normalizes keys to lowercase and provides merge/copy helpers used by call paths that attach/read metadata from `context.Context`.

**Important symbols / configuration**
- `type MD map[string][]string`: core metadata model (multi-value headers).
- Constructors: `New(map[string]string)`, `Pairs(kv ...string)`; both lowercase keys.
- Mutators/accessors: `Get`, `Set`, `Append`, `Delete`, `Copy`, `Len`, `Join`.
- Context APIs:
  - Incoming: `NewIncomingContext`, `FromIncomingContext`, `ValueFromIncomingContext`.
  - Outgoing: `NewOutgoingContext`, `AppendToOutgoingContext`, `FromOutgoingContext`.
- Internal bridge:
  - `init()` sets `internal.FromOutgoingContextRaw = fromOutgoingContextRaw`.
  - `rawMD` stores base `md` plus deferred appended kv slices (`added`).

**Dependencies**
- Standard: `context`, `fmt`, `strings`.
- gRPC internal package: `google.golang.org/grpc/internal` for internal hook wiring.

**Integration role**
- Acts as the canonical metadata utility used by higher-level gRPC client/server flows.
- Outgoing metadata supports layered accumulation (`AppendToOutgoingContext`) without immediate full merge; merge happens in `FromOutgoingContext`.
- Incoming read helpers defensively lowercase/copy because upstream callers may bypass helper constructors.

**Risks / edge cases**
- `Pairs`, `AppendToOutgoingContext`, and `FromOutgoingContext` panic on odd key/value length; caller input validation is required.
- `NewIncomingContext` / `NewOutgoingContext` require metadata not be mutated afterward; violating this can cause aliasing/race bugs.
- “`grpc-` reserved keys” is documented but not enforced here; invalid/reserved key usage may fail later in transport layers.
- `MD.Get` lowercases lookup key, but direct map writes outside helpers can still create mixed-case keys unless normalized.
- `FromOutgoingContext` returns copied map values, but repeated merge allocates; heavy use can add overhead.

**Study notes**
- Distinguish `NewOutgoingContext` (replace) vs `AppendToOutgoingContext` (incremental add).
- `ValueFromIncomingContext` does fast exact lookup first, then case-insensitive scan fallback.
- `fromOutgoingContextRaw` is intentionally unmerged/internal-facing; callers must still ensure key normalization when consuming raw data.

