# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/filter/filter.go

Source group: `group-027893-6f678a150f5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/filter/filter.go`

**Purpose**
- Defines search-filter parsing for image search inputs (CLI/API style `[]string` filters).
- Converts raw filter tokens into a typed `SearchFilter` struct used downstream by image-search logic.

**Important symbols / configuration**
- `type SearchFilter`
  - `Stars int`: minimum star threshold.
  - `IsAutomated types.OptionalBool`: tri-state-ish flag via optional bool constants.
  - `IsOfficial types.OptionalBool`: same optional bool model.
- `ParseSearchFilter(filter []string) (*SearchFilter, error)`
  - Parses each token with `strings.Cut(f, "=")`.
  - Supported keys are driven by constants:
    - `define.SearchFilterStars`
    - `define.SearchFilterAutomated`
    - `define.SearchFilterOfficial`
  - `stars` value parsed via `strconv.Atoi`.
  - `automated` / `official` interpret only explicit `=false` as false; all other forms become true.

**Dependencies**
- Stdlib: `fmt`, `strconv`, `strings`.
- Internal/external:
  - `go.podman.io/common/libimage/define` for accepted filter-key names.
  - `go.podman.io/image/v5/types` for `OptionalBool` values.

**Integration role**
- Acts as an input-normalization boundary between user-facing filter strings and typed search behavior.
- Centralizes validation of supported filter types and basic type conversion before search execution.

**Risks / edge cases**
- Error message in `stars` missing-value case reports `%q` with `filter` (full slice), not current item `f`; reduces diagnostics precision.
- `automated`/`official` accept unexpected values (e.g. `=nope`) as `true`; permissive behavior may hide user mistakes.
- No range validation for `Stars` (negative values are possible if provided).
- Duplicate keys are not rejected; later entries overwrite earlier ones.

**Study notes**
- Confirm whether permissive boolean parsing is intentional for CLI compatibility.
- Check callers to see whether zero-value `OptionalBool` has special meaning distinct from explicit true/false.
- If tightening validation, audit UX expectations for existing scripts using shorthand tokens (e.g. `official` without `=`).

