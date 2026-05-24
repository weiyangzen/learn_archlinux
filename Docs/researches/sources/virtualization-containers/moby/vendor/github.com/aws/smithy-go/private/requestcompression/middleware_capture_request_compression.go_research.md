# Research: sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/private/requestcompression/middleware_capture_request_compression.go

Source group: `group-033041-60d3a0cf9fe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/private/requestcompression/gzip.go`

**Purpose**
- Implements `gzipCompress(input io.Reader) ([]byte, error)` used by request-compression middleware to gzip an entire request payload.

**Important symbols/config**
- `gzip.NewWriterLevel(&b, gzip.DefaultCompression)`: fixed to default gzip level.
- Returns compressed bytes from an in-memory `bytes.Buffer`.

**Dependencies**
- Stdlib only: `bytes`, `compress/gzip`, `io`, `fmt`.

**Integration role**
- Registered via `allowedAlgorithms` in `request_compression.go` under key `"gzip"`.

**Risks**
- Full payload is read into memory with `io.ReadAll`, then compressed into another buffer (high peak memory for large payloads).
- Not streaming; latency/memory scale with body size.
- Error strings use `%v` and are wrapped manually, not `errors.Is`-friendly.

**Study notes**
- If performance matters, compare with a streaming compressor path (pipe/body wrapper) instead of full-buffer compression.


### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/private/requestcompression/middleware_capture_request_compression.go`

**Purpose**
- Adds a serialize middleware that captures the uncompressed request body into a caller-provided `*bytes.Buffer`, before compression middleware runs.

**Important symbols/config**
- Middleware ID const: `captureUncompressedRequestID = "CaptureUncompressedRequest"`.
- `AddCaptureUncompressedRequestMiddleware(...)` inserts middleware **before** `"RequestCompression"` in `stack.Serialize`.
- `HandleSerialize` copies `request.GetStream()` into `m.buf` and then calls `request.RewindStream()`.

**Dependencies**
- Smithy runtime: `github.com/aws/smithy-go/middleware`, `transport/http` (`smithyhttp.Request`).
- Stdlib: `bytes`, `context`, `io`, `net/http`, `fmt`.

**Integration role**
- Diagnostic/test helper for validating what payload looked like pre-compression.

**Risks**
- Assumes stream is rewindable; failure to rewind aborts request.
- Consumes body during capture; correctness depends on successful rewind.
- Struct has unused fields (`req`, `bytes`), suggesting leftover/dead state.

**Study notes**
- Verify call sites pass a fresh buffer per request and avoid shared mutable buffer across concurrent operations.


### FILE: `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/private/requestcompression/request_compression.go`

**Purpose**
- Core private Smithy middleware that conditionally compresses outbound request streams based on config and supported algorithms.

**Important symbols/config**
- Package marked private/unstable in header comment.
- `MaxRequestMinCompressSizeBytes = 10485760` (10 MiB) hard cap for min-compress threshold.
- Supported algorithm enum currently only `GZIP = "gzip"`.
- `allowedAlgorithms` maps algorithm string to `compressFunc`.
- `AddRequestCompression(stack, disabled, minBytes, algorithms)` installs middleware in serialize step (`middleware.After`).

**Behavior**
- Skips compression if disabled.
- Validates `requestMinCompressSizeBytes` in `[0, 10485760]`.
- Type-asserts request to `*http.Request` (smithy transport).
- Iterates configured algorithms and uses first recognized one.
- Requires stream length to be known and `>= minBytes`; otherwise skips compression.
- Replaces stream with compressed bytes via `SetStream(bytes.NewReader(...))`.
- Appends/sets `Content-Encoding` header with selected algorithm.

**Dependencies**
- Smithy middleware + smithy HTTP transport request type.
- Compression helper from same package (`gzipCompress`).

**Integration role**
- Runtime hook for Smithy-generated/Smithy-based clients to honor modeled request compression options.

**Risks**
- Compression path is memory-heavy (full read + compressed buffer).
- Unknown algorithms are silently ignored; may lead to unexpected no-op compression.
- If `StreamLength()` is unknown, compression is skipped (behavioral surprise for chunked/unknown-size streams).
- Error message on bad type uses `%T` on `req` variable (likely `nil *http.Request`) rather than `in.Request`, reducing diagnosability.

**Study notes**
- Check upstream config plumbing for `disabled`, `minBytes`, and algorithm order.
- Check tests for multi-encoding header behavior and unknown algorithm handling.
- Confirm whether 10 MiB cap is protocol/model driven or defensive runtime bound.

