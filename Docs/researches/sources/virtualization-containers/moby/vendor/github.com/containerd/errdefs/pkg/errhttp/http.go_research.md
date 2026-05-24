# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/errdefs/pkg/errhttp/http.go

Source group: `group-033215-f9223819c51f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/errdefs/pkg/errhttp/http.go`

- **Purpose**
  - Defines HTTP/native error translation helpers for containerd `errdefs`.
  - `ToHTTP(err error) int` maps typed errors to HTTP status codes.
  - `ToNative(statusCode int) error` maps HTTP codes back to canonical `errdefs` errors.

- **Important symbols / behavior**
  - `ToHTTP` uses ordered `switch` checks via `errdefs.Is*` predicates.
  - Explicit mappings include:
    - `NotFound -> 404`, `InvalidArgument -> 400`, `Conflict -> 409`, `NotModified -> 304`, `FailedPrecondition -> 412`, `Unauthorized -> 401`, `PermissionDenied -> 403`, `ResourceExhausted -> 429`, `Internal -> 500`, `NotImplemented -> 501`, `Unavailable -> 503`.
  - Unknown-path handling:
    - If `errdefs.IsUnknown(err)` and `errors.As(err, *cause.ErrUnexpectedStatus)` succeeds with `200 <= Status < 600`, it returns that embedded status.
    - Otherwise falls back to `500`.
  - `ToNative` reverse-maps selected status codes to `errdefs.Err*`.
  - Unmapped status codes return `cause.ErrUnexpectedStatus{Status: statusCode}`.

- **Dependencies**
  - Standard library: `errors`, `net/http`.
  - External: `github.com/containerd/errdefs`.
  - Internal package: `github.com/containerd/errdefs/pkg/internal/cause` (for `ErrUnexpectedStatus`).

- **Integration role**
  - Acts as boundary glue between HTTP transport semantics and containerd’s typed error model.
  - Useful in both server handlers (emit status from internal errors) and clients (convert received HTTP statuses into typed errors for upstream logic).

- **Risks / edge cases**
  - Non-covered status codes are not normalized; they become `ErrUnexpectedStatus`.
  - Default-to-500 behavior can mask finer error intent when errors are not properly wrapped with `errdefs`.
  - Asymmetry is intentional but notable: HTTP `401` maps to `ErrUnauthenticated`, while `ToHTTP` checks `IsUnauthorized` (terminology mismatch to watch when wrapping errors).
  - Unknown status passthrough only occurs when error satisfies `IsUnknown` and carries `cause.ErrUnexpectedStatus`.

- **Study notes**
  - This file is a compact compatibility layer; correctness depends on using `errdefs` wrappers consistently across the codebase.
  - Review alongside call sites that produce/consume `ErrUnexpectedStatus` to confirm end-to-end status preservation behavior.

