# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/parsers/parsers.go

Source group: `group-037582-27d7b518d784`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/parsers/parsers.go`

### Purpose
Utility parsing helpers for simple string formats used by storage/runtime code:
- `key=value` option strings.
- CPU/memory set-style integer lists/ranges (cgroup-like syntax).

### Important Symbols / Behavior
- `ParseKeyValueOpt(opt string) (string, string, error)`
  - Splits on first `=` via `strings.Cut`.
  - Trims whitespace on both key and value.
  - Errors only when `=` is missing.
  - Allows empty key or empty value (`"=x"`, `"k="`).

- `ParseUintList(val string) (map[int]bool, error)`
  - Parses comma-separated integers and ranges (`a-b`), returns set as `map[int]bool`.
  - Empty input returns empty map, no error.
  - Supports mixed ordering, overlaps, duplicates; output deduplicates naturally by map.
  - Range expansion is inclusive (`min..max`).
  - Rejects malformed numbers/ranges and `max < min`.

### Dependencies
Standard library only:
- `fmt` for formatted errors.
- `strconv` for numeric conversion.
- `strings` for splitting/cutting/trimming.

### Integration Role
This file acts as low-level normalization/validation used by higher-level configuration parsing (especially cgroup-like fields such as `cpuset.cpus` / `cpuset.mems` mentioned in comments). It centralizes permissive-but-structured parsing into reusable helpers.

### Risks / Edge Cases
- `ParseUintList` name implies unsigned semantics, but implementation uses `strconv.Atoi` and does **not** block negative integers; `-1` would parse successfully.
- Very large ranges can cause expensive loops / memory growth (`0-100000000`).
- `ParseKeyValueOpt` treats empty key/value as valid; callers must enforce stricter rules if needed.
- Error messages are intentionally coarse (`invalid format: <input>`), which may limit precise diagnostics.
- Uses `strings.SplitSeq`; build compatibility depends on toolchain support for that API.

### Study Notes
- Good example of parser design where output type is a set (`map[int]bool`) instead of preserving order/duplicates.
- Behavior is intentionally tolerant for real-world cgroup strings (duplicates, unsorted entries, overlapping ranges).
- If stricter semantics are needed (non-negative only, bounded values, non-empty key), enforcement must be added by callers or wrapped helpers.

