# Research: sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/tracestate/tracestate.go

Source group: `group-034122-2710882b662e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opencensus.io/trace/tracestate/tracestate.go`

### Purpose
Implements W3C TraceContext `tracestate` handling for OpenCensus: validates key/value entries, enforces limits, and builds derived `Tracestate` values from a parent plus new entries.

### Important Symbols / Configuration
- `type Tracestate struct { entries []Entry }`
  - Internal ordered list of key-value pairs.
- `type Entry struct { Key, Value string }`
  - `Key` and `Value` rules are documented and enforced via regex.
- Limits:
  - `keyMaxSize = 256`, `valueMaxSize = 256` (declared, but not directly used in checks).
  - `maxKeyValuePairs = 32` (actively enforced).
- Validation regex:
  - `keyWithoutVendorFormat`, `keyWithVendorFormat`, `keyFormat`
  - `valueFormat`
  - Compiled as `keyValidationRegExp`, `valueValidationRegExp`.
- Core methods/functions:
  - `Entries()` returns internal slice (nil-safe on receiver).
  - `remove(key)` removes first matching key from `entries`.
  - `add(entries []Entry)` de-duplicates against existing keys, prepends new entries, enforces 32-pair limit.
  - `New(parent, entries...)` validates input, checks duplicate keys within input, copies parent entries, merges new entries.

### Dependencies
- Standard library only: `fmt`, `regexp`.

### Integration Role
- Vendor utility used by tracing propagation code paths to construct/modify tracestate when creating child spans or propagating context across process/service boundaries.
- Preserves ordering semantics by prepending newer entries and removing overwritten parent keys.

### Risks / Edge Cases
- `Entries()` exposes underlying slice directly; callers could mutate internal state if they modify returned elements/slice.
- `keyMaxSize` / `valueMaxSize` constants are unused; true enforcement is via regex and may drift if constants change.
- `valueFormat` requires final char from a stricter set, which may reject values ending with space; this is likely spec-driven but easy to misread.
- `remove` is O(n); repeated removals during `add` make merge cost O(n*m), acceptable for max 32 entries.
- `New(nil)` with no entries returns `nil, nil` (not empty object), so callers must handle nil tracestate explicitly.

### Study Notes
- Focus on merge semantics in `add`: “new wins” and moves to front.
- Compare regex formats with current W3C TraceContext spec to confirm compatibility (especially vendor key format and allowed value chars).
- If auditing callers, check for assumptions that `Entries()` is immutable or copied.

