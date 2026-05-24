# Research: sources/virtualization-containers/skopeo/vendor/github.com/containerd/stargz-snapshotter/estargz/errorutil/errors.go

Source group: `group-037252-394784700e51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containerd/stargz-snapshotter/estargz/errorutil/errors.go`

### Purpose
Provides a small utility to combine multiple `error` values into one `error` for upstream reporting.

### Important symbols / behavior
- `func Aggregate(errs []error) error`
  - `len==0` → returns `nil`.
  - `len==1` → returns the single original error unchanged.
  - `len>1` → builds a new formatted error with:
    - header: `"<n> error(s) occurred:"`
    - one bullet line per error: `"* <err>"`
    - joined using `"\n\t"` indentation.
  - Uses `errors.New(...)`, so the aggregate is plain text (no custom type, no wrapping metadata).

### Dependencies
- Standard library only:
  - `errors` for constructing final error.
  - `fmt` for string formatting.
  - `strings` for joining lines.
- No external config, env vars, or package-level state.

### Integration role
- Shared helper in `estargz/errorutil` for call sites that collect multiple failures (e.g., batch validation/processing paths) and need one return value.
- Because this is under `vendor/.../stargz-snapshotter`, behavior is pinned to vendored version for this repository.

### Risks / edge cases
- Loses structural error identity in multi-error case:
  - Callers cannot `errors.Is` / `errors.As` against individual underlying errors.
- Includes each error’s `.Error()` text directly:
  - Potential leakage of sensitive details if upstream errors contain secrets/paths.
- Formatting is human-oriented, not machine-parseable.

### Study notes
- Semantics are intentionally minimal and predictable: `nil`/passthrough/new-string.
- If future code needs rich multi-error introspection, this helper would need replacement with a typed/wrapping multi-error approach.

