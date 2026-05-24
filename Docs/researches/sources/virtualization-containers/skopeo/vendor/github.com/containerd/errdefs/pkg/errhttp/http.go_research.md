# Research: sources/virtualization-containers/skopeo/vendor/github.com/containerd/errdefs/pkg/errhttp/http.go

Source group: `group-037249-e085519a3925`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containerd/errdefs/pkg/errhttp/http.go`

### Purpose
Bridges containerd-style typed errors (`errdefs`) with HTTP semantics in both directions:
- `ToHTTP(err error) int`: server-side mapping from native error type to HTTP status code.
- `ToNative(statusCode int) error`: client-side mapping from HTTP status code back to a canonical `errdefs` error.

### Important Symbols / Behavior
- `ToHTTP` uses `errdefs.Is*` predicates in priority order (`NotFound`, `InvalidArgument`, `Conflict`, etc.).
- Special `IsUnknown` handling:
  - If error unwraps to `cause.ErrUnexpectedStatus` and its `Status` is in `[200, 599]`, that status is returned directly.
  - Otherwise falls back to `500`.
- `ToNative` maps known statuses to sentinel errors like `errdefs.ErrNotFound`, `errdefs.ErrInternal`, etc.
- Unknown status codes return `cause.ErrUnexpectedStatus{Status: statusCode}` instead of forcing a generic errdefs type.

### Dependencies
- Standard library: `errors`, `net/http`.
- Internal/external packages:
  - `github.com/containerd/errdefs` (error taxonomy and predicates/sentinels).
  - `github.com/containerd/errdefs/pkg/internal/cause` (unexpected status wrapper type).

### Integration Role
- Normalizes error contracts across HTTP boundaries:
  - Service handlers can emit consistent status codes from domain errors.
  - Clients can reconstruct meaningful native errors from response codes.
- Supports round-trip behavior for unmapped HTTP statuses via `ErrUnexpectedStatus`.

### Risks / Edge Cases
- `nil` passed to `ToHTTP` likely maps to `500` (surprising if caller expects “no error” handling elsewhere).
- Unknown status pass-through in `ToHTTP` accepts any 2xx–5xx from `ErrUnexpectedStatus`; could propagate non-error statuses (2xx/3xx) from error paths.
- Mapping is intentionally lossy: only status class/type is preserved, not rich error context/message.
- Slight naming mismatch to watch: `401` maps to `ErrUnauthenticated` while predicate is `IsUnauthorized`.

### Study Notes
- Compare this with call sites to confirm whether `nil` is filtered before `ToHTTP`.
- Verify whether any upstream code depends on preserving 3xx statuses through `ErrUnexpectedStatus`.
- If extending mappings, keep `ToHTTP` and `ToNative` symmetric where possible to reduce translation drift.

