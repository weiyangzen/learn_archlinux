# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/leases/context.go

Source group: `group-033148-526805bf03f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `context.go`
- **Purpose**: Binds a lease ID to `context.Context` for in-process use and cross-process propagation fallback.
- **Important symbols/config**:
  - `type leaseKey struct{}`: unexported typed key to avoid context key collisions.
  - `WithLease(ctx, lid)`: stores lease ID in context value, then also writes gRPC metadata via `withGRPCLeaseHeader`.
  - `FromContext(ctx)`: reads typed context value first; if absent, falls back to gRPC incoming metadata via `fromGRPCHeader`.
- **Dependencies**: Go `context` package; internal dependency on `grpc.go` helpers.
- **Integration role**: Core entry/exit point for lease scoping across containerd API paths where context is the carrier.
- **Risks**:
  - Lease propagation depends on always passing the returned context from `WithLease`.
  - No validation for empty/malformed `lid`.
- **Study notes**: Precedence is explicit: local typed context value overrides gRPC header value.

### `grpc.go`
- **Purpose**: Encodes/decodes lease IDs into gRPC metadata.
- **Important symbols/config**:
  - `GRPCHeader = "containerd-lease"`: wire-level metadata key.
  - `withGRPCLeaseHeader`: prepends latest lease header using `metadata.Join(txheader, md)` so newest value is first.
  - `fromGRPCHeader`: reads first value from incoming metadata key.
- **Dependencies**: `google.golang.org/grpc/metadata`, Go `context`.
- **Integration role**: Transport bridge so lease context survives client/server boundaries.
- **Risks**:
  - Multiple header values may accumulate; behavior relies on first-value precedence.
  - Header trust boundary is external on server side; callers should ensure authorization elsewhere.
- **Study notes**: Uses outgoing context for send path and incoming context for receive path, matching gRPC conventions.

### `id.go`
- **Purpose**: Provides lease ID option setters, including random ID generation.
- **Important symbols/config**:
  - `WithRandomID() Opt`: sets `Lease.ID` as `"<nanosecond>-<base64url(3 random bytes)>"`.
  - `WithID(id string) Opt`: direct explicit assignment.
- **Dependencies**: `crypto/rand`, `encoding/base64`, `fmt`, `time`.
- **Integration role**: Option layer used during `Manager.Create(...)` to choose deterministic or generated lease IDs.
- **Risks**:
  - `rand.Read` error is ignored; potential silent entropy/read failure.
  - Entropy is small (3 bytes) plus timestamp fragment; likely fine for typical use but not strong uniqueness guarantees under extreme concurrency/distribution.
- **Study notes**: ID generation is convenience-oriented, not cryptographic identity management.

### `lease.go`
- **Purpose**: Defines lease domain model, manager interface, and option patterns for create/delete behavior.
- **Important symbols/config**:
  - `Manager` interface: `Create/Delete/List` and resource attachment methods.
  - Data types: `Lease{ID, CreatedAt, Labels}`, `Resource{ID, Type}`, `DeleteOptions{Synchronous}`.
  - Option types: `Opt`, `DeleteOpt`.
  - Helpers:
    - `SynchronousDelete`: sets synchronous deletion semantics.
    - `WithLabel`, `WithLabels`: merge/overwrite label maps.
    - `WithExpiration(d)`: writes `containerd.io/gc.expire` as RFC3339 timestamp.
- **Dependencies**: Go `context`, `time`.
- **Integration role**: Contract surface for lease implementations (likely metadata store + GC coordination) and shared option vocabulary across callers.
- **Risks**:
  - Label key conventions are stringly typed (no compile-time safety).
  - `WithExpiration` uses `time.Now()` at call site; clock skew/timezone assumptions may affect GC timing interpretation.
  - `WithLabels`/`WithLabel` mutate map in place; caller expectations about immutability may be wrong.
- **Study notes**: GC behavior is driven indirectly by labels (`containerd.io/gc.expire`), so lease lifecycle policy is metadata-driven rather than dedicated fields.

