# Research: sources/virtualization-containers/containerd/core/remotes/errors/errors.go

Source group: `group-028403-e283cab725e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/core/remotes/errors/errors.go`

### Purpose
Defines a structured error type for container registry HTTP calls that return an unexpected status, and provides a helper to build that error from `*http.Response`.

### Important symbols / configuration
- `type ErrUnexpectedStatus struct`
  - Captures:
    - `Status` (raw HTTP status text)
    - `StatusCode`
    - `Body` (optional response payload, truncated)
    - `RequestURL`, `RequestMethod` (request context)
- `func (e ErrUnexpectedStatus) Error() string`
  - Human-readable error format: method + URL + status.
- `func NewUnexpectedStatusErr(resp *http.Response) error`
  - Reads up to **64KB** from `resp.Body` via `io.LimitReader`.
  - Builds and returns `ErrUnexpectedStatus`.
- `init()`
  - Registers `ErrUnexpectedStatus` with `typeurl`:
    - namespace: `"github.com/containerd/containerd/v2/core/remotes/errors"`
    - type: `"ErrUnexpectedStatus"`
- `var _ error = ErrUnexpectedStatus{}`
  - Compile-time interface conformance check.

### Dependencies
- Standard library: `fmt`, `io`, `net/http`
- External: `github.com/containerd/typeurl/v2` (runtime type registration/serialization support)

### Integration role
Sits in the remotes/registry path as a canonical error object for HTTP status mismatches. It preserves enough request/response context for diagnostics and can participate in type-aware serialization due to `typeurl.Register`.

### Risks / edge cases
- `NewUnexpectedStatusErr` assumes `resp` and `resp.Request` are non-nil; nils would panic.
- Body read errors are ignored (`b, _ = ...`), possibly losing signal on transport/read failure.
- Reading body here consumes it; downstream code cannot re-read unless already buffered elsewhere.
- Body capture is capped at 64KB: safe for memory, but may truncate useful server diagnostics.

### Study notes
- This is a value-type error (not pointer) returned as `error`; type assertions should handle that (`errors.As` is preferred).
- `typeurl` registration suggests this error may cross process/plugin boundaries where concrete type identity matters.

