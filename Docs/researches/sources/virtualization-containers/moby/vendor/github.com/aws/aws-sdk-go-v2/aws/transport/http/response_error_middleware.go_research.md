# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/transport/http/response_error_middleware.go

Source group: `group-032974-b99916f29d95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `client.go`
**Purpose**
Builds an AWS SDK HTTP client wrapper (`BuildableClient`) that is copy-on-configure, with sane transport/dialer defaults, redirect hardening, and connection tracing hooks.

**Important symbols / configuration**
- `BuildableClient`: immutable-style configurator (`WithTransportOptions`, `WithDialerOptions`, `WithTimeout`) plus `Do`.
- Defaults:
  - Pooling: `MaxIdleConns=100`, `MaxIdleConnsPerHost=10`, `MaxConnsPerHost=2048`.
  - Timeouts: idle `90s`, TLS handshake `10s`, expect-continue `1s`.
  - Dialer: connect `30s`, keepalive `30s`.
  - TLS minimum: `TLS 1.2`.
- `Freeze()`: returns plain `aws.HTTPClient` to stop further SDK default-mode mutation.
- `wrapWithLimitedRedirect`, `limitedRedirect`: only follow `307/308`; suppress `301/302` follow behavior.
- `suppressBadHTTPRedirectTransport`: injects fallback `Location` for malformed `301/302` (notably S3 behavior).
- `traceDialContext`: annotates tracing span with peer endpoint fields.
- `shallowCopyStruct`: copies only exported fields (used for dialer cloning).

**Dependencies**
- Go stdlib: `net/http`, `net`, `crypto/tls`, `sync`, `reflect`, `time`, `context`.
- AWS SDK: `aws`.
- Smithy tracing: `github.com/aws/smithy-go/tracing`.

**Integration role**
Core transport constructor for AWS service clients: provides per-client connection pools, controlled redirect semantics, timeout configuration, and telemetry-enriched dialing.

**Risks / edge cases**
- `timeout` here is whole-request `http.Client.Timeout`, not granular per-stage timeout.
- `shallowCopyStruct` ignores unexported fields by design; future struct internals won’t be preserved.
- Redirect behavior is intentionally strict; callers expecting normal `301/302` follows may see different behavior.
- `traceDialContext` assumes span retrieval is always safe; behavior depends on tracing implementation.

**Study notes**
- Copy semantics are central: each `With*` returns a cloned client with isolated pool state.
- Redirect hardening and S3 malformed redirect workaround are key AWS-specific behaviors.

---

### `content_type.go`
**Purpose**
Defines build middleware that removes `content-type` when request body length is zero/unset.

**Important symbols / configuration**
- `removeContentTypeHeader` middleware:
  - `ID() -> "RemoveContentTypeHeader"`.
  - `HandleBuild`: if `req.ContentLength == 0`, `Header.Del("content-type")`.
- `RemoveContentTypeHeader(stack)`: registers in build step with `middleware.After`.

**Dependencies**
- Smithy middleware stack and Smithy HTTP request type.

**Integration role**
Prevents sending misleading `content-type` on empty payload requests; improves protocol correctness for services sensitive to empty-body semantics.

**Risks / edge cases**
- Type assertion failure returns error (`unknown transport type`), so non-HTTP transport stacks will fail.
- Deletes lowercase header key; Go canonicalization usually handles this, but behavior assumes standard header map usage.

**Study notes**
- This is surgical middleware for request normalization, not global header management.

---

### `response_error.go`
**Purpose**
Adds AWS-specific response error wrapper carrying HTTP response + service request ID.

**Important symbols / configuration**
- `ResponseError` embeds `*smithyhttp.ResponseError` and adds `RequestID string`.
- `ServiceRequestID()`: accessor for request ID.
- `Error()`: formatted string with status code, request ID, and wrapped error.
- `As(target)`: forwards `errors.As` to embedded Smithy response error.

**Dependencies**
- `errors`, `fmt`, and Smithy HTTP response error.

**Integration role**
Standardizes higher-level error reporting for SDK callers, especially for debugging and support workflows needing request IDs.

**Risks / edge cases**
- Relies on wrapped `Response`/`Err` being non-nil when formatted.
- `As` only delegates to embedded error tree; behavior is tied to Smithy wrapper composition.

**Study notes**
- This type is the user-visible HTTP error envelope used by middleware wrapping.

---

### `response_error_middleware.go`
**Purpose**
Middleware that wraps deserialize-stage errors into `ResponseError` and attaches request ID metadata.

**Important symbols / configuration**
- `AddResponseErrorMiddleware(stack)`: inserts `ResponseErrorWrapper` **before** `"RequestIDRetriever"` in deserialize chain.
- `ResponseErrorWrapper.HandleDeserialize`:
  - Pass-through on success.
  - If raw response is `*smithyhttp.Response`, wraps error in:
    - `smithyhttp.ResponseError{Response, Err}`
    - then `ResponseError{..., RequestID}` from metadata via `awsmiddleware.GetRequestIDMetadata`.

**Dependencies**
- AWS middleware metadata helper (`GetRequestIDMetadata`).
- Smithy middleware + Smithy HTTP response.

**Integration role**
Ensures operation errors include both HTTP context and request ID for consistent downstream error handling.

**Risks / edge cases**
- If `RawResponse` is absent/non-HTTP, original error is returned unwrapped.
- Correct ordering depends on `"RequestIDRetriever"` middleware ID being present and stable.

**Study notes**
- Key behavior is conditional wrapping; no HTTP response means no transport-level envelope.

---

### `timeout_read_closer.go`
**Purpose**
Implements response-body read timeout wrapper and middleware (now deprecated) that applies it.

**Important symbols / configuration**
- `ResponseTimeoutError` with `Timeout() bool` for retry classification.
- `timeoutReadCloser.Read`:
  - Spawns goroutine per read.
  - Races underlying `Read` vs timer.
  - Returns timeout error on timer expiry.
- `AddResponseReadTimeoutMiddleware(stack, duration)`:
  - Deprecated; comment notes panic risk in stdlib networking loop and references issue `#2752`.
- `readTimeout` deserialize middleware wraps `response.Body`.

**Dependencies**
- `io`, `time`, `context`, `fmt`.
- Smithy core/middleware/HTTP response types.

**Integration role**
Historically allowed per-read timeout enforcement for streaming responses (not whole request timeout).

**Risks / edge cases**
- Explicitly documented as unsafe/deprecated; may panic in networking loop.
- Goroutine-per-read model can leak/stall if underlying reads block long-term.
- Timeout returns without canceling underlying read immediately.

**Study notes**
- Treat as legacy path; prefer safer timeout controls (transport/request-level) over this middleware.

