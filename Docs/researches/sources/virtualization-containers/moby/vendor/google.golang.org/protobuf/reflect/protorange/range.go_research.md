# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protorange/range.go

Source group: `group-034511-a92ca543990e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/reflect/protorange/range.go`

**Purpose**
- Implements depth-first traversal for protobuf reflective messages (`protoreflect.Message`) with path/value tracking via `protopath.Values`.
- Provides callback hooks (`push`, `pop`) at each traversal step and supports controlled short-circuit behavior.

**Important Symbols / Configuration**
- `Break`: stop traversing children of current composite node (message/list/map) but continue overall traversal.
- `Terminate`: stop the whole range operation (while still executing required `pop` callbacks).
- `Range(m, f)`: convenience wrapper calling `Options{}.Range` with a single callback as `push`.
- `Options`:
- `Stable bool`: deterministic iteration order for fields/maps (`NumberFieldOrder`, `GenericKeyOrder`) vs unspecified order.
- `Resolver`: used for `google.protobuf.Any` expansion; defaults to `protoregistry.GlobalTypes`.
- `Options.Range(...)`: root orchestration (`Root` push, recursive traversal, final pop, error normalization).
- `rangeMessage`, `rangeList`, `rangeMap`: recursive traversal for each composite kind.
- `rangeAnyMessage`: special-case expansion of `Any`, decode/visit/possibly re-encode-writeback if mutated.
- `amendError(prev, curr)`: error-precedence combiner (`nil < Break < Terminate < regular errors` with retention rules).

**Dependencies**
- Public protobuf reflection stack: `proto`, `protoreflect`, `protopath`, `protoregistry`.
- Internal protobuf helpers: `internal/order` (field/map ordering), `internal/genid` (Any field numbers).
- `bytes.Equal` used to detect mutation of expanded `Any` payload by deterministic marshal comparison.

**Integration Role**
- Core utility for code that needs structural walking of protobuf values (inspection, transformation, validation, redaction, etc.) while preserving location context (`Path` + `Values` stack).
- Handles known fields, extensions (via `RangeFields`), unknown bytes, repeated/map recursion, and transparent `Any` payload traversal when resolvable.

**Risks / Behavioral Edges**
- Mutation contract is strict: only mutate the last value in callback stack; other mutations yield undefined traversal effects.
- `Stable=false` can cause nondeterministic visit order (important for reproducibility/tests).
- `Any` expansion failures (`FindMessageByURL`/unmarshal) are silently treated as normal message traversal, which may hide schema mismatch issues.
- Deeply nested messages rely on recursion and may risk stack depth issues in pathological data.
- `protopath.Values` lifetime is temporary per callback; retaining it outside callback scope is unsafe.

**Study Notes**
- Callback ordering is always push → recurse → pop per node; even on termination signals, pop paths are still unwound.
- `Break` is normalized at each container boundary; `Terminate` propagates farther.
- Unknown fields are represented as a synthetic `UnknownAccess` step with raw bytes value.
- `Any` mutation detection is byte-based using deterministic marshal before/after traversal, then writeback to `Any.value` only when changed.

