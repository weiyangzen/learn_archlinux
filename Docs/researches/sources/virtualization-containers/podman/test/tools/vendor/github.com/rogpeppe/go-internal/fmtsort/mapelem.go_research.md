# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/rogpeppe/go-internal/fmtsort/mapelem.go

Source group: `group-034977-02cad177d74e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/rogpeppe/go-internal/fmtsort/mapelem.go`

- **Purpose:** Extracts map entries into parallel `[]reflect.Value` slices (`keys`, `values`) for later sorting while preserving key/value alignment by index.
- **Important symbols/configuration:**  
  - `const brokenNaNs = false`: present but unused in this snippet; likely compatibility leftover or used elsewhere in package versions.  
  - `mapElems(mapValue reflect.Value)`: central entry collector.  
  - `MapRange()` iterator is used instead of direct map iteration syntax.
- **Dependencies:** Only `reflect`; depends on `reflect.Value.Len`, `MapRange`, `Key`, `Value`.
- **Integration role:** Called by `Sort` in `sort.go` to decouple map traversal from ordering logic; this file handles collection, `sort.go` handles comparison + stable sort.
- **Risks:**  
  - Concurrent map writes during iteration can still trigger runtime failure; function comment explicitly says runtime handles that, not this code.  
  - Capacity preallocation uses `Len()` snapshot; if map changes concurrently, final lengths may differ from initial capacity assumption (safe but non-deterministic behavior before runtime panic).
- **Study notes:** The function is intentionally minimal and panic-avoidant in user-space; correctness relies on Go runtime map safety checks.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/rogpeppe/go-internal/fmtsort/sort.go`

- **Purpose:** Provides deterministic/stable ordering for map entries represented as `reflect.Value`, intended for formatting/template use where Go map iteration order is random.
- **Important symbols/configuration:**  
  - `type SortedMap { Key, Value []reflect.Value }` with `Len/Less/Swap` to satisfy `sort.Interface`.  
  - `Sort(mapValue reflect.Value) *SortedMap`: returns `nil` for non-map inputs; otherwise collects entries then `sort.Stable(sorted)`.  
  - `compare(aVal, bVal reflect.Value) int`: recursive total-order-ish comparator across key-capable kinds.  
  - `nilCompare`: defines `nil` as low for nil-capable kinds.  
  - `floatCompare` + `isNaN`: treats NaN as lower than non-NaN.
- **Dependencies:** `reflect` for runtime type/value inspection and recursion; `sort` for stable ordering.
- **Integration role:** Core engine used by vendored formatting utilities to make map output reproducible and human-diffable in tests/tools.
- **Risks:**  
  - Comparator panics on unhandled kinds (`default` case). Map-key illegal kinds are excluded by language, but interface-typed keys can still carry tricky comparable values; behavior depends on covered kinds.  
  - Pointer/channel ordering is by runtime address, so ordering can vary across process runs/alloc patterns even if stable within one call.  
  - Type mismatch returns `-1` (not equality), a pragmatic but non-mathematical fallback; mostly relevant for interface-key mixed concrete types.  
  - Reflect-heavy recursion can be expensive on large maps or deeply nested struct/array keys.
- **Study notes:**  
  - Design avoids `Value.Interface()` to prevent legality/panic issues with unexported or restricted values.  
  - Stable sort preserves relative order of equal keys per comparator, but original map iteration order is random, so “equal-key stability” does not imply cross-run determinism in ambiguous cases (e.g., incomparable distinctions collapsed to equal).

