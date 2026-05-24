# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/errdefs/pkg/internal/types/collapsible.go

Source group: `group-028762-7e4a9d69590e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/containerd/vendor/github.com/containerd/errdefs/pkg/internal/types/collapsible.go`

### Purpose
Implements an internal error wrapper that preserves a primary error plus additional “collapsed” errors, so callers can keep multi-error unwrapping behavior while controlling how formatted output appears.

### Important Symbols / Configuration
- `type CollapsibleError interface { CollapseError() }`
  - Marker interface indicating an error type is intended to be collapsible.
- `func CollapsedError(err error, collapsed ...error) error`
  - Constructor returning `collapsedError{err, collapsed}`.
- `type collapsedError struct { error; collapsed []error }`
  - Embeds the main `error` and stores secondary errors.
- `func (c collapsedError) Unwrap() []error`
  - Returns all underlying errors (`main + collapsed`) as a multi-unwrapper.
- `func (c collapsedError) Format(s fmt.State, verb rune)`
  - `%+v`: prints detailed form of primary error, then each collapsed error on new lines.
  - `%s` / `%v`: prints `c.Error()` (effectively primary error message).
  - `%q`: quoted `c.Error()`.

### Dependencies
- Standard library only: `fmt`.
- Relies on Go error inspection behavior that understands `Unwrap() []error` for multi-error traversal.

### Integration Role
- Sits in vendored `errdefs` internal types as a formatting/aggregation primitive.
- Likely used where containerd wants:
  - user-facing message dominated by a primary error, and
  - diagnostic/unwrapping access to additional related errors.

### Risks / Edge Cases
- If `err` is `nil`, calls to `c.Error()` in formatting paths can panic.
- `collapsed` can contain `nil` errors; unwrapping/formatting behavior may be inconsistent or noisy.
- `%+v` output is newline-concatenated without labels/context, which may be ambiguous in logs.
- `Unwrap()` allocates a new slice each call (small but repeated-cost path).

### Study Notes
- Trace where `CollapsedError(...)` is called to understand intended primary-vs-collapsed semantics.
- Check for any code that tests `CollapsibleError` marker; interface is defined here but not used here.
- Verify how upstream consumers (logging, gRPC/status mapping, `errors.Is/As`) rely on this multi-unwrapped structure.

