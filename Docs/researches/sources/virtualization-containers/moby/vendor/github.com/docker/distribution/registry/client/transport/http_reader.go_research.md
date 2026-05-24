# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/transport/http_reader.go

Source group: `group-033299-d4a4afafc0fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/transport/http_reader.go`

**Purpose**
- Implements `ReadSeekCloser` over HTTP GET, including byte-range resume/seek behavior.
- Lazily opens/reopens remote stream only when needed, so `Seek` can be cheap until next `Read`.

**Important symbols / configuration**
- `contentRangeRegexp`: parses `Content-Range` like `bytes start-end/total|*`.
- `ErrWrongCodeForByteRange`: returned when ranged request does not get `206 Partial Content`.
- `NewHTTPReadSeeker(...)`: constructor taking `*http.Client`, URL, and optional `errorHandler`.
- `httpReadSeeker` fields:
- `readerOffset` vs `seekOffset`: separation allows deferred connection reset.
- `size`: learned from `Content-Length` or `Content-Range`; `-1` means unknown.
- `err`: sticky terminal error state (e.g., after `Close`).
- `reader()`: core state machine for request creation, range validation, size inference, and body selection.

**Dependencies**
- Standard library only: `net/http`, `io`, `regexp`, `strconv`, `fmt`, `errors`.
- Relies on server correctness for `206` + valid `Content-Range` semantics.

**Integration role**
- Used as a remote blob/content reader in registry/distribution client flows where random-access reads are needed (e.g., probing length, resumed reads).
- `errorHandler` hook allows upper layers to convert HTTP error responses while still consuming/closing bodies safely on non-2xx/3xx paths.

**Risks / edge cases**
- In `reader()`, when status is success but range/header validation fails, function returns without closing `resp.Body` (potential connection/resource leak).
- Assumes ranged response extends to end (`endByte+1 == size`), which rejects some valid partial-range server behaviors.
- `Seek(io.SeekEnd, ...)` fails when size unknown (`size < 0`), expected but important for callers.
- Sticky closed error string is hardcoded (`"httpLayer: closed"`), not exported/typed.

**Study notes**
- Key design pattern: defer reconnection until `Read` to avoid unnecessary reset churn around speculative seeks.
- Validate how callers guarantee `Close()` on this reader, since HTTP connection reuse depends on body closure.


### FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/registry/client/transport/transport.go`

**Purpose**
- Wraps an `http.RoundTripper` to clone requests, apply request modifiers, and preserve cancelation mapping from original request to modified request.

**Important symbols / configuration**
- `RequestModifier` interface with `ModifyRequest(*http.Request) error`.
- `NewHeaderRequestModifier(http.Header)`: appends configured headers.
- `NewTransport(base, modifiers...)`: builds wrapper transport.
- `transport.modReq map[*http.Request]*http.Request`: tracks original→modified request for cancelation.
- `RoundTrip`:
- clones request via `cloneRequest`
- applies modifiers in order
- stores mapping
- wraps `res.Body` with `onEOFReader` to clear mapping on EOF/Close.
- `CancelRequest`: forwards to underlying transport if it supports legacy `CancelRequest(*http.Request)`.

**Dependencies**
- Standard library: `net/http`, `io`, `sync`.
- Behavior depends on underlying transport implementing optional `CancelRequest`.

**Integration role**
- Shared client transport utility for auth/header injection and request mutation without mutating caller’s original request.
- Supports concurrent in-flight requests through mutex-protected mapping.

**Risks / edge cases**
- `cloneRequest` deep-copies headers only; other pointer fields (`URL`, `Body`, etc.) are shared/shallow. Modifiers touching shared internals could create side effects.
- `modReq` cleanup depends on response body EOF/Close; callers that never drain/close body can retain map entries longer than expected.
- `CancelRequest` uses a deprecated pattern (modern contexts are preferred), but remains for compatibility.

**Study notes**
- `onEOFReader` is the lifecycle hook ensuring map cleanup exactly once.
- Modifier order is significant; later modifiers can override/append prior mutations.

