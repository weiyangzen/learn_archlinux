# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/filter/filter.go

Source group: `group-035599-84f8d899d18b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/filter/filter.go`

### Purpose
Parses user-provided image search filter strings into a structured `SearchFilter` used by Podman image search flows.

### Important symbols / configuration
- `type SearchFilter`
  - `Stars int`: minimum star threshold.
  - `IsAutomated types.OptionalBool`: tri-state flag for automated builds.
  - `IsOfficial types.OptionalBool`: tri-state flag for official images.
- `func ParseSearchFilter(filter []string) (*SearchFilter, error)`
  - Accepts tokens like `stars=3`, `automated`, `official=false`.
  - Uses `strings.Cut` to split `key=value`.
  - Recognized keys come from `define` constants:
    - `define.SearchFilterStars`
    - `define.SearchFilterAutomated`
    - `define.SearchFilterOfficial`
  - Unknown keys return error.

### Dependencies
- Standard library:
  - `fmt` for error formatting
  - `strconv` for star parsing
  - `strings` for key/value split
- Podman/image libs:
  - `go.podman.io/common/libimage/define` for accepted filter key names
  - `go.podman.io/image/v5/types` for `OptionalBool` enum values

### Integration role
Provides normalization/validation at the boundary between CLI/API filter strings and internal search logic. Downstream search code can rely on typed fields instead of parsing raw strings repeatedly.

### Risks / edge cases
- Error message in stars missing `=` case prints the whole slice (`filter`) instead of the current token (`f`), which can reduce precision.
- `automated` / `official` treat any non-`false` value (including malformed values) as `true`; permissive but may hide user typos.
- No explicit validation for negative `stars`; behavior depends on downstream handling.
- Duplicate filters overwrite earlier values silently (last one wins).

### Study notes
- `types.OptionalBool` is used as a tri-state (`undefined/true/false`), useful when “not specified” must be distinct from `false`.
- Boolean filter semantics here are presence-driven: `automated` means true unless explicitly `=false`.
- This file is parser-only; actual filtering behavior lives elsewhere in search implementation.

