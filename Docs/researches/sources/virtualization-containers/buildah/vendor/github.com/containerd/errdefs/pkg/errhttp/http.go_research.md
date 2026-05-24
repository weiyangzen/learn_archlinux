# Research: sources/virtualization-containers/buildah/vendor/github.com/containerd/errdefs/pkg/errhttp/http.go

Source group: `group-027633-5dca20430e8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containerd/errdefs/pkg/errhttp/http.go`

### Purpose
Bridges containerd-style typed errors (`errdefs`) and HTTP semantics in both directions:
- `ToHTTP(err error) int`: classify an error into an HTTP status code.
- `ToNative(statusCode int) error`: map an HTTP status code back to a canonical `errdefs` error (or a fallback wrapper).

### Important symbols / behavior
- `ToHTTP` uses ordered `errdefs.Is*` predicates to choose status:
  - NotFound→404, InvalidArgument→400, Conflict→409, NotModified→304, FailedPrecondition→412, Unauthorized→401, PermissionDenied→403, ResourceExhausted→429, Internal→500, NotImplemented→501, Unavailable→503.
- Unknown-path handling:
  - If `errdefs.IsUnknown(err)` and `err` contains `cause.ErrUnexpectedStatus` with `200 <= Status < 600`, it returns that embedded status.
  - Otherwise defaults to 500.
- `ToNative` reverses common status codes into sentinel errors:
  - 401 maps to `errdefs.ErrUnauthenticated` (note naming difference vs `IsUnauthorized` check on the outbound side).
  - Unrecognized status returns `cause.ErrUnexpectedStatus{Status: statusCode}`.

### Dependencies
- Standard library: `errors`, `net/http`.
- containerd internals:
  - `github.com/containerd/errdefs` (error taxonomy + sentinels + predicate helpers).
  - `github.com/containerd/errdefs/pkg/internal/cause` (`ErrUnexpectedStatus` wrapper/type).

### Integration role
This is a translation seam for HTTP APIs/clients in vendored container tooling:
- Server side: convert domain errors to stable HTTP responses.
- Client side: normalize HTTP responses back into typed errors for consistent upstream handling/retry logic.

### Risks / edge cases
- Any unmapped/new status code collapses into `ErrUnexpectedStatus`, so caller logic must handle that explicitly.
- `ToHTTP` default is 500; missing predicate coverage can over-report internal failure.
- Pass-through of `ErrUnexpectedStatus` only for `[200,600)`; out-of-range values are coerced to 500.
- Semantic nuance between `Unauthorized` naming and `ErrUnauthenticated` sentinel could confuse maintainers unfamiliar with containerd conventions.

### Study notes
- Keep this file aligned with `errdefs` taxonomy changes; drift causes incorrect protocol translation.
- Order in `ToHTTP` matters if errors satisfy multiple predicates via wrapping.
- Good candidate for table-driven round-trip tests (`err -> status -> native`) including unknown and wrapped `ErrUnexpectedStatus` cases.

