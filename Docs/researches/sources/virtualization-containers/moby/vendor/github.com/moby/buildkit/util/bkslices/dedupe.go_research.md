# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/bkslices/dedupe.go

Source group: `group-033650-4de114651338`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/bkslices/dedupe.go`

### Purpose
Implements a generic slice de-duplication helper that preserves first-seen order. It removes repeated values from an input slice and returns a new slice.

### Important Symbols / Configuration
- `func Dedupe[T comparable](in []T) []T`
  - Type parameter `T comparable` is required so values can be map keys.
  - `seen := make(map[T]struct{}, len(in))` tracks membership with zero-size values.
  - `out := make([]T, 0, len(in))` preallocates output capacity for efficiency.
  - Keeps only the first occurrence of each value; later duplicates are skipped.

### Dependencies
- Only Go built-ins (`map`, `slice`, `append`, generics).
- No external imports; no runtime/config flags.

### Integration Role
- Utility function in BuildKit’s `bkslices` package, likely reused anywhere deduped lists are needed (e.g., identifiers, options, refs) while preserving deterministic order.
- Vendor location indicates this is consumed as part of Moby’s vendored BuildKit code.

### Risks / Edge Cases
- Works only for `comparable` types; cannot be used for slices/maps/functions/structs containing non-comparable fields.
- Returns a new slice header/backing array (`out`), not in-place mutation.
- `nil` input returns non-`nil` empty slice (`[]T{}` semantics via `make` path), which may matter if callers distinguish nil vs empty.
- Memory overhead is O(n) due to `seen` map + output slice.

### Study Notes
- Pattern is idiomatic Go for stable dedupe:
  - map membership test for O(1) expected lookup
  - append first-seen elements in iteration order.
- Good reference for generic utilities balancing readability and performance (preallocation, `struct{}` map values).

