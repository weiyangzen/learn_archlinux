# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/errors/errors.go

Source group: `group-033158-911e014eb058`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/errors/errors.go`

**Purpose**
- Defines a typed error (`ErrUnexpectedStatus`) for registry/remote HTTP responses with unexpected status codes.
- Preserves HTTP status + limited response body context for diagnostics.
- Registers the error type with `typeurl` for typed serialization/deserialization across boundaries.

**Important symbols / configuration**
- `ErrUnexpectedStatus` struct fields:
  - `Status`, `StatusCode`: raw HTTP status string/code.
  - `Body`: optional response payload (`json:"body,omitempty"`).
  - `RequestURL`, `RequestMethod`: request context.
- `func (e ErrUnexpectedStatus) Error() string`:
  - Human-readable message: method + URL + status.
- `func NewUnexpectedStatusErr(resp *http.Response) error`:
  - Reads response body up to **64KB** via `io.LimitReader`.
  - Populates struct from `resp.Status`, `resp.StatusCode`, `resp.Request.Method`, optional URL.
- `init()` + `typeurl.Register(...)`:
  - Registers under namespace `github.com/containerd/containerd/v2/core/remotes/errors` with type name `ErrUnexpectedStatus`.

**Dependencies**
- Standard library: `fmt`, `io`, `net/http`.
- External: `github.com/containerd/typeurl/v2` (runtime type registration for transport/persistence).

**Integration role**
- Sits in `core/remotes/errors`, likely used by remote resolver/fetch/push code paths when registry API responses are not expected.
- Enables callers to inspect structured error data (`StatusCode`, `Body`) instead of only string errors.
- `typeurl` registration suggests this error may cross process/plugin/API boundaries where concrete type restoration matters.

**Risks / edge cases**
- `resp` and `resp.Request` are assumed non-nil (`resp.Request.Method`), so malformed/constructed responses could panic.
- Body read errors are ignored (`b, _ = ...`), potentially masking I/O issues.
- Body is truncated at 64KB; useful for safety, but can omit critical trailing diagnostics.
- Capturing raw response body may expose sensitive server data in logs if surfaced without filtering.
- Function does not close `resp.Body` (caller lifecycle responsibility).

**Study notes**
- Trace call sites of `NewUnexpectedStatusErr` to confirm nil-safety assumptions for `resp.Request`.
- Check how `ErrUnexpectedStatus.Body` is logged/propagated to assess data-leak risk.
- Review surrounding remote error handling for retry logic keyed on `StatusCode` and for typed error matching.

