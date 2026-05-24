# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/v4/header_rules.go

Source group: `group-033003-e0284ba56675`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/v4/const.go`
- **Purpose:** Centralizes SigV4/SigV4a signing constants (hash sentinels, `X-Amz-*` keys, and timestamp formats) used across canonical request and auth parameter construction.
- **Important symbols/configuration:**
  - `EmptyStringSHA256`, `UnsignedPayload`
  - Query/header keys: `AmzAlgorithmKey`, `AmzDateKey`, `AmzCredentialKey`, `AmzSignedHeadersKey`, `AmzSignatureKey`, `AmzSecurityTokenKey`, `ContentSHAKey`
  - Time layouts: `TimeFormat` (`20060102T150405Z`), `ShortTimeFormat` (`20060102`)
- **Dependencies:** None beyond Go constants.
- **Integration role:** Shared source-of-truth to prevent key/layout drift in signer internals.
- **Risks:** Any typo/change breaks wire compatibility with AWS signing verification.
- **Study notes:** Cross-check all usages of these constants in canonical request building and presign query generation.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/v4/header_rules.go`
- **Purpose:** Provides composable validation primitives for header selection/filtering.
- **Important symbols/configuration:**
  - `Rule` interface (`IsValid(string) bool`)
  - `Rules` = OR semantics (any rule passes)
  - `InclusiveRules` = AND semantics (all rules must pass)
  - `MapRule` exact-match set lookup
  - `AllowList`/`DenyList` wrappers
  - `Patterns` uses case-insensitive prefix (`sdkstrings.HasPrefixFold`)
- **Dependencies:** `github.com/aws/aws-sdk-go-v2/internal/strings` for folded prefix matching.
- **Integration role:** Foundation used by header/query filtering policy in `headers.go`.
- **Risks:** Semantics are subtle (`Rules` OR vs `InclusiveRules` AND); misuse can accidentally over/under-sign headers.
- **Study notes:** Track call sites to confirm expected composition type is used in each signing phase.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/v4/headers.go`
- **Purpose:** Defines concrete header policy for signing and query hoisting.
- **Important symbols/configuration:**
  - `IgnoredHeaders`: excludes `Authorization`, `User-Agent`, tracing, transfer-encoding.
  - `RequiredSignedHeaders`: allowlist of standard/S3-sensitive headers + `Patterns{"X-Amz-Meta-"}`.
  - `AllowedQueryHoisting`: `InclusiveRules{DenyList{RequiredSignedHeaders}, Patterns{"X-Amz-"}}` (only `X-Amz-*` headers not in required-signed set may be hoisted).
- **Dependencies:** Relies on rule combinators from `header_rules.go`.
- **Integration role:** Encodes AWS/S3-specific signing behavior and presign hoisting boundaries.
- **Risks:** Static lists can lag AWS feature/header evolution; missing entries can cause signature mismatch or behavior regressions.
- **Study notes:** Validate this policy against upstream AWS SDK version and service-specific signer tests.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/v4/hmac.go`
- **Purpose:** Minimal helper for HMAC-SHA256 computation.
- **Important symbols/configuration:** `HMACSHA256(key, data []byte) []byte`.
- **Dependencies:** `crypto/hmac`, `crypto/sha256`.
- **Integration role:** Core primitive for SigV4 key-derivation/signature steps.
- **Risks:** No explicit `Write` error handling (safe in practice for hash writers); otherwise straightforward.
- **Study notes:** Confirm callers handle returned raw bytes correctly (hex/base16 encoding stage elsewhere).

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/v4/host.go`
- **Purpose:** Normalizes request host for canonical header signing by stripping default ports.
- **Important symbols/configuration:**
  - `SanitizeHostForHeader(*http.Request)`
  - Helpers: `getHost`, `stripPort`, `portOnly`, `isDefaultPort`
  - Default-port rules: `http:80`, `https:443`, or empty port treated as default.
- **Dependencies:** `net/http`, `strings`.
- **Integration role:** Prevents host canonicalization mismatches between client and AWS verifier.
- **Risks:** Manual host parsing is brittle around unusual host forms; logic is copied from old stdlib behavior.
- **Study notes:** Review upstream tests for IPv6 literals, bracketed hosts, and explicit/non-default ports.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/v4/time.go`
- **Purpose:** Wraps `time.Time` with cached formatted strings for repeated signing operations.
- **Important symbols/configuration:**
  - `SigningTime` with cached `timeFormat` and `shortTimeFormat`
  - `TimeFormat()` and `ShortTimeFormat()` cache lazily via `format(...)`
- **Dependencies:** `time`, plus format constants from `const.go`.
- **Integration role:** Reduces repeated format calls when constructing credential scope and `X-Amz-Date`.
- **Risks:** Mutable cache on pointer receiver is not concurrency-safe if shared across goroutines.
- **Study notes:** Check signer lifecycle to ensure `SigningTime` instances are request-scoped, not reused concurrently.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/internal/v4a/internal/v4/util.go`
- **Purpose:** Utility helpers for canonicalization: whitespace normalization and URI path extraction.
- **Important symbols/configuration:**
  - `StripExcessSpaces(string) string`: trims ends and collapses repeated ASCII spaces.
  - `GetURIPath(*url.URL) string`: prefers derived path from `u.Opaque`, else `u.EscapedPath()`, default `/`.
- **Dependencies:** `net/url`, `strings`.
- **Integration role:** Supports canonical header value cleanup and canonical URI generation for signature input.
- **Risks:**
  - Space normalization targets `' '` only (not tabs/other whitespace).
  - `u.Opaque` path extraction assumes split structure (`[3:]`), which is fragile if opaque format is unexpected.
- **Study notes:** Inspect caller expectations for opaque URLs and compare against AWS canonical URI rules for edge cases.

