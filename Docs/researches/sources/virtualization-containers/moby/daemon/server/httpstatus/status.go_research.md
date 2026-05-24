# Research: sources/virtualization-containers/moby/daemon/server/httpstatus/status.go

Source group: `group-032639-8cfabd165ba7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/server/httpstatus/status.go`

### Purpose
Maps internal/runtime error types to HTTP status codes for daemon API responses, with layered fallback logic to reduce accidental `500` where a more precise code exists.

### Important symbols and behavior
- `FromError(err error) int`
  - Primary entrypoint.
  - Special-case `nil` error: logs unexpected state and returns `500`.
  - Normalizes with `cerrdefs.Resolve(err)` to choose status from the outermost resolved containerd error.
  - Priority mapping from `cerrdefs` predicates:
    - `NotFound -> 404`, `InvalidArgument -> 400`, `Conflict -> 409`, `Unauthorized -> 401`,
      `Unavailable -> 503`, `PermissionDenied -> 403`, `NotModified -> 304`,
      `NotImplemented -> 501`.
    - `Internal/DataLoss/DeadlineExceeded/Canceled -> 500`.
  - Fallbacks:
    1. `statusCodeFromGRPCError(err)`
    2. `statusCodeFromDistributionError(err)`
    3. Recursive unwrapping for `Unwrap() error` and `Unwrap() []error` (first non-500 wins)
  - If still unmatched and not `cerrdefs.Unknown`, emits debug `FIXME` log, returns `500`.

- `statusCodeFromGRPCError(err error) int`
  - Uses `status.Code(err)` and maps selected gRPC codes to HTTP (`400/401/403/404/409/501/503`), default `500`.

- `statusCodeFromDistributionError(err error) int`
  - Handles Docker distribution registry errors:
    - `errcode.Errors` (takes first element, if present)
    - `errcode.ErrorCoder` (uses descriptor HTTP code)
  - Default `500`.

### Dependencies
- `github.com/containerd/errdefs` (`Resolve`, `Is*` classifiers)
- `google.golang.org/grpc/status`, `codes` (gRPC code extraction/mapping)
- `github.com/docker/distribution/registry/api/errcode` (registry error -> HTTP mapping)
- `github.com/containerd/log` for anomaly/debug logging
- Go stdlib: `context`, `fmt`, `net/http`

### Integration role
Central translation utility likely used by HTTP handlers/middleware in the daemon server path to standardize API status semantics across containerd-native, gRPC, and distribution-registry-originated errors.

### Risks / edge cases
- `nil` handling logs `WithError(nil)` as error path; safe but indicates caller misuse.
- Recursive unwrap may skip richer context and prefer first non-500 encountered in multi-error.
- For `errcode.Errors`, only first error is considered; later entries ignored.
- Many gRPC codes intentionally collapse to `500`; may hide retryability/detail unless callers add richer wrapping/classification.
- `FIXME` debug path indicates known gap surface for unmapped error types.

### Study notes
- Mapping priority is explicit: `cerrdefs` first, then gRPC, then distribution, then unwrap recursion.
- Comment enforces policy: avoid adding arbitrary type checks; rely on `errdefs` classification model.
- Good file to cross-read with daemon HTTP response writers to confirm where `FromError` is invoked and whether body payloads align with these status decisions.

