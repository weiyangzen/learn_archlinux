# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/errutil/errutil.go

Source group: `group-033662-aaf98a438f2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/errutil/errutil.go`

### Purpose
Adds richer, user-facing error formatting around container registry remote errors (especially Docker/OCI API responses) while preserving unwrap semantics for programmatic handling.

### Important symbols and configuration
- `const maxPrintedBodySize = 256`
  - Caps raw HTTP body text included in error strings to avoid huge log output.
- `WithDetails(err error) error`
  - Main entry point.
  - If `err` is `remoteserrors.ErrUnexpectedStatus`, it tries:
    1. Parse body as `docker.Errors` and return `formattedDockerError`.
    2. Fallback to `verboseUnexpectedStatusError` that appends parsed/body details.
  - Non-matching errors pass through unchanged.
- `type verboseUnexpectedStatusError`
  - Wraps `ErrUnexpectedStatus`.
  - `Error()` prefers JSON field `details`; otherwise prints/truncates raw body.
  - `Unwrap()` returns original `ErrUnexpectedStatus`.
- `type formattedDockerError`
  - Wraps `docker.Errors` list.
  - Formats each Docker error, appending string `Detail` when present.
  - Multi-error output prefixed by `"errors:\n"`.
  - `Unwrap()` returns `docker.Errors` (error chain preservation).

### Dependencies
- Stdlib: `encoding/json`, `errors`, `fmt`, `strings`.
- External:
  - `github.com/containerd/containerd/v2/core/remotes/docker`
  - `github.com/containerd/containerd/v2/core/remotes/errors` (aliased `remoteserrors`)

### Integration role
- Utility layer for BuildKit/containerd registry interactions.
- Improves diagnostics without changing upstream error types fundamentally.
- Maintains compatibility with `errors.As`/`errors.Is` workflows through `Unwrap()`.

### Risks / edge cases
- Body parsing assumes expected Docker/JSON schema; non-JSON bodies fall back to raw text.
- Truncation can hide critical tail details for long bodies.
- Multi-error formatting always adds trailing newline.
- Returning wrapped types changes exact error string output, which may affect brittle tests relying on literal messages.

### Study notes
- Trace call sites of `WithDetails` to see where user-facing CLI/build logs are improved.
- Verify how `docker.Errors` implements `error` and how `Unwrap()` interacts with Go error traversal in practice.
- Check whether 256-byte truncation is sufficient for common registry error payloads.

