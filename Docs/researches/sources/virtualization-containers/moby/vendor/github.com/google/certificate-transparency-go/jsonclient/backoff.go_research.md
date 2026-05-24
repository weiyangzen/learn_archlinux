# Research: sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/jsonclient/backoff.go

Source group: `group-033420-d16194ee317d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/jsonclient/backoff.go`

**Purpose**
- Implements thread-safe retry backoff state for the JSON client.
- Tracks next-allowed request time and exponential backoff multiplier.

**Important symbols / configuration**
- `type backoff`: fields `mu`, `multiplier`, `notBefore`.
- `const maxMultiplier = 8`: caps exponential growth at `2^(8-1)=128s`.
- `set(override *time.Duration) time.Duration`:
  - If already in backoff, optionally extends `notBefore` when `override` is longer.
  - Otherwise sets wait from `override` or exponential sequence (`1s,2s,4s,...,128s`).
- `decreaseMultiplier()`: slowly relaxes backoff after success.
- `until() time.Time`: exposes current `notBefore` safely.

**Dependencies**
- Standard library only: `sync`, `time`.

**Integration role**
- Concrete implementation behind `backoffer` interface used by `JSONClient` retry flow (`PostAndParseWithRetry`).

**Risks / edge cases**
- Uses wall-clock `time.Now()` comparisons; clock jumps can affect timing behavior.
- Backoff state is shared per client instance, so concurrent callers influence each other’s pacing (intentional but important).

**Study notes**
- Useful to trace alongside `client.go` retry paths (`429/503`, transport errors) to understand effective request rate behavior.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/jsonclient/client.go`

**Purpose**
- Provides a reusable JSON-over-HTTP client for CT-related endpoints, with optional signature-verifier setup, request metadata headers, structured response errors, and retry/backoff logic for POST.

**Important symbols / configuration**
- `type JSONClient`:
  - Core fields: `uri`, `httpClient`, `Verifier`, `logger`, `backoff`, `userAgent`, `authorization`.
- `type Options` + `ParsePublicKey()`:
  - Prefers `PublicKeyDER` over PEM `PublicKey`; returns parsed crypto key or nil.
- `New(...)`:
  - Trims trailing `/` from base URI.
  - Builds optional `ct.SignatureVerifier`.
  - Defaults: `http.Client`, `basicLogger`, `backoff`.
- `RspError`:
  - Wraps `Err`, `StatusCode`, and raw `Body` for caller diagnostics.
- `GetAndParse(...)`:
  - GET with URL params; requires HTTP `200`; decodes JSON into `rsp`.
- `PostAndParse(...)`:
  - POST JSON body; does not treat non-200 as immediate error.
  - Guards against redirect method rewrite (`POST` changed to another verb).
- `waitForBackoff(...)`:
  - Sleeps until backoff expiry plus random jitter (`maxJitter = 250ms`) or context cancel.
- `PostAndParseWithRetry(...)`:
  - Retry loop (caller must provide deadline/cancel).
  - Retries transport failures (except context cancel/deadline).
  - Handles statuses:
    - `200`: success
    - `408`: immediate retry
    - `503`/`429`: backoff, honoring `Retry-After` (seconds or RFC1123 date)
    - others: returns `RspError`

**Dependencies**
- Stdlib: HTTP, context, JSON, URL, time, rand, logging, strconv, etc.
- External: `github.com/google/certificate-transparency-go` and its `x509` helper.

**Integration role**
- Shared low-level transport utility for CT log interactions in vendored CT client stack; centralizes request formatting, response parsing, and retry policy.

**Risks / edge cases**
- Retry loop can be unbounded without context deadline.
- Full response bodies are read into memory (`io.ReadAll`) before decode.
- `PostAndParse` only unmarshals on 200; callers must inspect body/status for non-200 semantics.
- `GetAndParse` closes body after read (good), but all parsing is buffer-based (not streaming).

**Study notes**
- `Verifier` is constructed here but not used in this file; verification likely happens in higher-level CT API code.
- Backoff behavior depends on shared per-client state, so high-concurrency usage should be reviewed for fairness/throughput expectations.

