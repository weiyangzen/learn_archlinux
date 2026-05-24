# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/errdefs/pkg/internal/types/collapsible.go

Source group: `group-033217-1d6f724ed96e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/errdefs/pkg/internal/types/collapsible.go`

### Purpose
Provides a lightweight wrapper error type that:
- Preserves a primary error message for normal string formatting.
- Exposes additional “collapsed” errors through multi-error unwrapping.
- Expands full detail only when formatted with `%+v`.

### Important symbols
- `type CollapsibleError interface { CollapseError() }`
  - Marker-style interface indicating an error is intended to be collapsible.
- `func CollapsedError(err error, collapsed ...error) error`
  - Constructor returning a `collapsedError` wrapper around one primary error plus optional extra errors.
- `type collapsedError struct { error; collapsed []error }`
  - Embeds the main `error` and stores additional related errors.
- `func (c collapsedError) Unwrap() []error`
  - Returns `[]error{primary, ...collapsed}` so callers using `errors.Is/As` can traverse all components.
- `func (c collapsedError) Format(s fmt.State, verb rune)`
  - `%+v`: prints full multi-line detail (primary + each collapsed error).
  - `%s`/`%v`: prints only `c.Error()` (from embedded primary error).
  - `%q`: quoted primary error string.

### Dependencies
- Standard library only: `fmt`.
- Relies on Go’s multi-error unwrapping convention (`Unwrap() []error`) for integration with error inspection.

### Integration role
- Likely used in containerd/moby error normalization paths where many underlying causes exist but user-facing output should stay concise by default.
- Supports dual behavior:
  - concise default logging/UI (`Error()`),
  - deep diagnostic output (`%+v`) and programmatic cause matching (`errors.Is/As`).

### Risks / edge cases
- `CollapsedError(nil, ...)` would create a wrapper with nil embedded error; formatting paths that call `c.Error()` may panic if reached with nil primary error.
- `Unwrap()` allocates a new slice on each call (small but non-zero overhead in hot paths).
- If consumers never use `%+v`, collapsed details may remain hidden in logs.
- Behavior assumes callers/tools understand `Unwrap() []error` traversal semantics.

### Study notes
- This file separates **display collapse** from **cause graph richness**: terse by default, rich when explicitly requested.
- Compare with `errors.Join` patterns when reviewing adjacent code: this wrapper adds custom formatting policy, not just joining.

