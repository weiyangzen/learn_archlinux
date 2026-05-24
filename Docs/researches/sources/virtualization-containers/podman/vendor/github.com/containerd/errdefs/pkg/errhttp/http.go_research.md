# Research: sources/virtualization-containers/podman/vendor/github.com/containerd/errdefs/pkg/errhttp/http.go

Source group: `group-035136-b5eafb73806a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/containerd/errdefs/pkg/errhttp/http.go`

- **Purpose**
  - Provides bidirectional translation between containerd-style typed errors (`errdefs`) and HTTP status codes.
  - `ToHTTP(err)` is for server-side response mapping; `ToNative(statusCode)` is for client-side normalization back into typed errors.

- **Important symbols / behavior**
  - `ToHTTP(err error) int`:
    - Uses `errdefs.Is*` predicates (`IsNotFound`, `IsConflict`, etc.) to choose HTTP codes.
    - Special case for `errdefs.IsUnknown(err)`: if error contains `cause.ErrUnexpectedStatus` with status in `200..599`, it returns that embedded status; otherwise falls back to `500`.
    - Default fallback is `500 Internal Server Error`.
  - `ToNative(statusCode int) error`:
    - Maps known HTTP codes to sentinel errors like `errdefs.ErrNotFound`, `errdefs.ErrInternal`, etc.
    - Unknown/unmapped codes return `cause.ErrUnexpectedStatus{Status: statusCode}`.

- **Dependencies**
  - Standard library: `errors`, `net/http`.
  - Internal/containerd packages:
    - `github.com/containerd/errdefs` (error taxonomy + sentinels/predicates).
    - `github.com/containerd/errdefs/pkg/internal/cause` (`ErrUnexpectedStatus` carrier type).

- **Integration role**
  - Central adapter between transport-level HTTP semantics and domain-level error semantics in containerd/podman vendored code.
  - Enables consistent error handling across API boundaries and preserves status details for unmapped responses via `ErrUnexpectedStatus`.

- **Risks / edge cases**
  - Mapping is intentionally partial: many HTTP statuses (e.g., redirects, `429` covered but others like `422`, `502`, `504`) become `ErrUnexpectedStatus`.
  - `ToHTTP` may emit non-error statuses (`2xx/3xx`) if wrapped as `ErrUnexpectedStatus`; acceptable for passthrough, but potentially surprising in error paths.
  - Naming asymmetry: `401` maps to `ErrUnauthenticated` in `ToNative`, while `ToHTTP` checks `IsUnauthorized`; relies on `errdefs` alias/equivalence.

- **Study notes**
  - This file is a thin policy layer; real semantics depend on `errdefs` predicate/sentinel definitions and how `cause.ErrUnexpectedStatus` is wrapped/propagated upstream.
  - Good target for contract tests: round-trip known statuses and behavior for unknown/invalid status codes.

