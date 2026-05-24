# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/v4/presign_middleware.go

Source group: `group-032973-70da71291f99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/v4/middleware.go`

**Purpose**
- Defines SigV4-related Smithy `Finalize` middlewares for payload hash handling, header injection, request signing (legacy), and streaming-event payload markers.
- Provides context-scoped payload-hash helpers and signature extraction utility.

**Important symbols / configuration**
- `computePayloadHashMiddlewareID`: shared middleware ID used by multiple payload-hash middlewares.
- Error wrappers: `HashComputationError`, `SigningError` with `Unwrap`.
- Payload hash strategies:
  - `ComputePayloadSHA256` (hash body stream + rewind),
  - `UnsignedPayload` (`UNSIGNED-PAYLOAD` sentinel),
  - `dynamicPayloadSigningMiddleware` (HTTPS => unsigned, HTTP => signed hash),
  - `StreamingEventsPayload` (`STREAMING-AWS4-HMAC-SHA256-EVENTS` fallback).
- Header middleware: `ContentSHA256Header` sets `X-Amz-Content-Sha256` from context.
- Deprecated signer middleware: `SignHTTPRequestMiddleware` (kept for compatibility; newer SDK auth path is internal per-service).
- Context keys/helpers: `GetPayloadHash`, `SetPayloadHash` using Smithy stack values.
- Utility: `GetSignedRequestSignature` parses auth header `Signature=` or query `X-Amz-Signature`.

**Dependencies**
- AWS SDK v2 core (`aws`, `aws/middleware`, `internal/auth`, `internal/sdk`).
- Smithy middleware/tracing/http transport.
- `v4Internal` constants and signing internals.
- Stdlib crypto/hash/io/http/string utils.

**Integration role**
- Sits in finalize stack around endpoint resolution and before actual signer invocation.
- Ensures payload hash is available in context for both signing and optional `X-Amz-Content-Sha256` header serialization.
- Bridges service-specific behaviors (e.g., unsigned payload over TLS) without changing signer core.

**Risks / edge cases**
- `ComputePayloadSHA256` requires rewindable streams; non-rewindable bodies fail after read.
- Reused middleware ID means stack ordering/swaps are sensitive; wrong composition can silently change payload mode.
- Dynamic unsigned payload should only be used for APIs that support it.
- If payload hash is missing in context, signing middleware fails hard.
- Deprecated middleware may diverge from newer internal auth-scheme behavior.

**Study notes**
- Trace middleware insertion points (`Insert`, `Swap`, `Remove`) to understand effective signing path.
- Verify where services pre-populate payload hash to bypass recomputation.
- Follow context flow from hash middleware -> signing middleware -> transport.

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/v4/presign_middleware.go`

**Purpose**
- Implements finalize middleware that converts a Smithy HTTP request into a SigV4 presigned URL result instead of forwarding request execution.

**Important symbols / configuration**
- `HTTPPresigner` interface: `PresignHTTP(...) (url, signedHeader, error)`.
- Output DTO: `PresignedHTTPRequest{URL, Method, SignedHeader}`.
- `PresignHTTPRequestMiddleware`:
  - builds `http.Request` via `req.Build(ctx)`,
  - fetches signing name/region + payload hash from context,
  - retrieves credentials and calls presigner,
  - short-circuits finalize chain by returning result directly.
- If credentials are absent/anonymous, returns unsigned URL and empty signed headers.

**Dependencies**
- Same SDK/Smithy ecosystem as signing middleware: aws creds provider, aws middleware context values, `sdk.NowTime`, Smithy HTTP request type.

**Integration role**
- Used in presign client flows where caller needs URL + required signed headers, not immediate network execution.
- Relies on upstream payload-hash middleware (`GetPayloadHash(ctx)` must be set).

**Risks / edge cases**
- Missing payload hash in context causes signing error.
- Type assertion requires Smithy HTTP request; non-HTTP transport fails.
- Any mismatch between returned `SignedHeader` and actual request replay by consumers can break auth.

**Study notes**
- Confirm stack setup in presign clients includes payload-hash middleware before this middleware.
- Compare behavior with normal signing middleware: this path intentionally does not call `next`.

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/v4/stream.go`

**Purpose**
- Implements chained SigV4 signing for AWS EventStream payload frames.

**Important symbols / configuration**
- `EventStreamSigner` interface with `GetSignature(headers, payload, signingTime, ...)`.
- `StreamSigner` state:
  - static: credentials/service/region/options,
  - mutable: `prevSignature` (updated each call),
  - key derivation via `v4Internal.SigningKeyDeriver`.
- `buildEventStreamStringToSign` format includes:
  - literal `AWS4-HMAC-SHA256-PAYLOAD`,
  - timestamp, credential scope,
  - previous signature hex,
  - SHA256(headers), SHA256(payload).

**Dependencies**
- `v4Internal` key derivation/scope/time/HMAC helpers.
- Stdlib SHA256/hex/strings/time.

**Integration role**
- Used after initial request signing to sign each event message in a stream, chaining signatures for tamper detection and ordering integrity.

**Risks / edge cases**
- `StreamSigner` is stateful; concurrent use without synchronization can corrupt `prevSignature` chain.
- Wrong seed signature or out-of-order calls invalidates downstream signatures.
- Time/service/region mismatch with initial request scope breaks verification.

**Study notes**
- Treat one `StreamSigner` instance as single-stream, sequential-use object.
- Track where seed signature comes from (typically initial HTTP SigV4 signature context).

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/v4/v4.go`

**Purpose**
- Core SigV4 implementation for HTTP request signing and presigning, including canonical request construction, credential scope derivation, and signature emission.

**Important symbols / configuration**
- Public constants/interfaces:
  - `Version = "SigV4"`,
  - `HTTPSigner` interface (`SignHTTP`).
- `SignerOptions` toggles:
  - `DisableHeaderHoisting`,
  - `DisableURIPathEscaping`,
  - `LogSigning`,
  - `DisableSessionToken`.
- Main flow:
  - `Signer.SignHTTP`: in-place header signing.
  - `Signer.PresignHTTP`: clone + query signing; returns URL and canonicalized signed headers.
- Internal engine: `httpSigner.Build()`:
  - required fields (`X-Amz-Date`, algorithm/credential/session token),
  - optional header hoisting to query (presign),
  - canonical headers/query/URI creation,
  - canonical string -> string-to-sign -> HMAC signature,
  - writes `Authorization` header or `X-Amz-Signature` query.
- Helper behavior:
  - lowercases specific S3-sensitive hoisted headers in `buildQuery`,
  - signs `content-length` only when `>0`,
  - URI path escaping via Smithy `httpbinding.EscapePath` unless disabled.

**Dependencies**
- AWS internals (`v4Internal` rules/constants/key derivation/time).
- Smithy logging/httpbinding.
- Stdlib HTTP, URL encoding, hashing, sorting, textproto canonicalization.

**Integration role**
- Foundational signer used by middleware layer (`middleware.go`, `presign_middleware.go`) and potentially direct callers.
- Encapsulates canonicalization/signature rules; middleware injects runtime context (payload hash, region, service, creds).

**Risks / edge cases**
- URI escaping differences (`URL.Opaque` vs default escaping) can cause signature mismatches outside SDK-managed requests.
- Header hoisting and canonicalization choices can affect interoperability with consumers of presigned URLs.
- `DisableSessionToken` misconfiguration can break temporary-credential auth.
- Logging canonical/signing strings (`LogSigning`) may leak sensitive request structure if enabled in insecure logs.
- Content-length signing behavior (`>0`) can create subtle diffs for zero/unknown-length bodies across environments.

**Study notes**
- Review `httpSigner.Build()` as the canonical signing algorithm implementation point.
- Pair this file with `v4Internal` rules (ignored headers, allowed hoisting, date/query key constants) for full behavior understanding.
- For debugging auth failures, inspect canonical string, string-to-sign, and escaped path handling first.

