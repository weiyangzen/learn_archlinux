# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/order/order.go

Source group: `group-037189-bbf981a96b9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/order/order.go`

**Purpose**
Defines reusable comparator types and default order strategies for protobuf message fields and map keys, so callers can request deterministic or legacy-compatible traversal order.

**Important symbols / configuration**
- `type FieldOrder func(x, y protoreflect.FieldDescriptor) bool`
- `AnyFieldOrder`: `nil` sentinel meaning “no enforced order” (caller uses native iteration).
- `LegacyFieldOrder`: emulates historical `github.com/golang/protobuf` wire-emission ordering:
  - extension fields first,
  - non-`oneof` before real `oneof`,
  - different `oneof`s by oneof declaration index,
  - fallback by field number.
- `NumberFieldOrder`: numeric field-tag ascending.
- `IndexNameFieldOrder`:
  - non-extensions first by declaration index,
  - extensions by full name.
- `type KeyOrder func(x, y protoreflect.MapKey) bool`
- `AnyKeyOrder`: `nil` sentinel.
- `GenericKeyOrder`: bool (`false<true`), signed ints asc, unsigned ints asc, strings lexicographic; panics on unsupported key kind.

**Dependencies**
- `google.golang.org/protobuf/reflect/protoreflect` descriptors and map-key APIs.

**Integration role**
This file is policy-only: it provides comparator functions consumed by traversal helpers (see `range.go`) and likely higher-level marshal/format logic needing stable field/map ordering.

**Risks**
- `GenericKeyOrder` panics if used with unexpected key type; correctness depends on protobuf map-key type guarantees.
- `Any*Order == nil` makes ordering implicit/non-deterministic relative to map/message native iteration semantics.
- `LegacyFieldOrder` behavior is subtle (synthetic vs real `oneof`) and can surprise maintainers if they expect pure numeric order.

**Study notes**
- Distinguish ordering intents: wire-compat (`Legacy`), canonical numeric (`Number`), source/declaration-stable (`IndexName`).
- `inOneof` excludes synthetic oneofs, important for proto3 optional-field representation.


## `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/internal/order/range.go`

**Purpose**
Implements ordered iteration wrappers for protobuf messages and maps: collect entries, sort with provided comparator, then visit in that order.

**Important symbols / configuration**
- `FieldRanger` / `VisitField`, `EntryRanger` / `VisitEntry`: minimal interfaces matching `protoreflect.Message.Range` and `protoreflect.Map.Range`.
- `RangeFields(fs, less, fn)`:
  - if `less == nil`, delegates directly to `fs.Range`.
  - else buffers all fields, `sort.Slice` with `FieldOrder`, then visits sorted.
- `RangeEntries(es, less, fn)`: same pattern for map entries via `KeyOrder`.
- `sync.Pool` scratch buffers:
  - `messageFieldPool` for `[]messageField`
  - `mapEntryPool` for `[]mapEntry`
  - pooled buffers returned only when `cap < 1024` to avoid retaining very large backing arrays.

**Dependencies**
- Standard library: `sort`, `sync`.
- Protobuf reflection: `protoreflect` types for descriptors, values, map keys.

**Integration role**
Execution layer for ordering policies from `order.go`; central utility likely used by deterministic serialization, text/proto formatting, comparison, or traversal paths that need explicit order independent of native iteration.

**Risks**
- Ordered path is O(n log n) and requires full materialization; can be expensive for large messages/maps.
- Comparator must define a strict weak ordering; inconsistent `less` can yield unstable/undefined sort behavior.
- Pooling reduces allocations but can still pressure memory on huge traversals (large slices not re-pooled due to cap cutoff).

**Study notes**
- Early-stop semantics preserved in final visit loop (`fn` returning `false`).
- Direct `Range` fast-path when `less == nil` avoids overhead and preserves native traversal behavior.
- `sync.Pool` use here is an optimization, not a correctness dependency.

