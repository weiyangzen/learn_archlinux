# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/header_rules.go

Source group: `group-032972-7c52149d0fc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/cache.go`
- **Purpose**: Caches SigV4 derived signing keys to avoid recomputing HMAC chains per request.
- **Important symbols/config**:
  - `derivedKeyCache` (`map[string]derivedKey` + `sync.RWMutex`) keyed by `region/service` via `lookupKey`.
  - `SigningKeyDeriver` public wrapper (`DeriveKey`).
  - `deriveKey(secret, service, region, SigningTime)` implements AWS4 key ladder: date -> region -> service -> `aws4_request`.
  - Cache validity check: same `AccessKeyID` and same calendar day (`isSameDay`).
- **Dependencies**: `aws.Credentials`, `time`, `sync`, local `HMACSHA256`, local `SigningTime`.
- **Integration role**: Core performance primitive for signer flows that repeatedly sign requests with same credential+scope on the same day.
- **Risks**:
  - Cache is unbounded; long-lived processes with many region/service combos may accumulate entries.
  - Cached credential bytes are stored in memory (sensitive material lifecycle concerns).
  - Day matching depends on `time.Time` date fields; timezone semantics come from provided `SigningTime`.
- **Study notes**: Double-checked locking (`RLock` then `Lock`) prevents duplicate derivation under contention.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/const.go`
- **Purpose**: Centralizes SigV4 constants (headers/query keys, payload markers, date formats).
- **Important symbols/config**:
  - Payload markers: `EmptyStringSHA256`, `UnsignedPayload`, `StreamingEventsPayload`.
  - Query/header keys: `AmzAlgorithmKey`, `AmzDateKey`, `AmzCredentialKey`, `AmzSignatureKey`, etc.
  - Time formats: `TimeFormat` (`YYYYMMDDTHHMMSSZ`) and `ShortTimeFormat` (`YYYYMMDD`).
- **Dependencies**: None (pure constants).
- **Integration role**: Shared canonical vocabulary used across request canonicalization, presign, and signature generation.
- **Risks**: Any constant drift from AWS SigV4 spec would break interoperability broadly.
- **Study notes**: `ShortTimeFormat` is reused in credential scope and key derivation date step.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/header_rules.go`
- **Purpose**: Defines composable rule primitives for header/query inclusion/exclusion logic.
- **Important symbols/config**:
  - `Rule` interface with `IsValid(string)`.
  - Combinators: `Rules` (OR semantics), `InclusiveRules` (AND semantics), `AllowList`, `ExcludeList`.
  - Implementations: `MapRule` exact match, `Patterns` prefix match via `HasPrefixFold`.
- **Dependencies**: `github.com/aws/aws-sdk-go-v2/internal/strings` for case-folded prefix checks.
- **Integration role**: Policy engine backing signed-header selection and query hoisting filters.
- **Risks**:
  - Semantics are subtle (`Rules` = any-match, `InclusiveRules` = all-match); misuse can invert policy.
  - Case handling depends on `HasPrefixFold`; exact-map matches still require canonical key forms.
- **Study notes**: `AllowList`/`ExcludeList` are thin wrappers enabling readable policy declarations in `headers.go`.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/headers.go`
- **Purpose**: Encodes concrete SigV4 header policy sets.
- **Important symbols/config**:
  - `IgnoredHeaders`: excludes volatile/non-signable headers (`Authorization`, `User-Agent`, `Expect`, etc.).
  - `RequiredSignedHeaders`: explicit allowlist of important HTTP/S3/AWS headers plus `X-Amz-Object-Lock-*` and `X-Amz-Meta-*` patterns.
  - `AllowedQueryHoisting`: `ExcludeList{RequiredSignedHeaders}` + `Patterns{"X-Amz-"}` (only certain AWS headers can move to query for presign-like flows).
- **Dependencies**: Rule framework from `header_rules.go`.
- **Integration role**: Governs canonical request construction stability and security characteristics.
- **Risks**:
  - Static lists can lag service-specific header evolution.
  - Incorrect hoisting policy can produce invalid signatures or leak signing material into URL query unexpectedly.
- **Study notes**: Hoisting is intentionally constrained by both prefix and “not already required signed header” condition.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/hmac.go`
- **Purpose**: Small utility for HMAC-SHA256 computation.
- **Important symbols/config**: `HMACSHA256(key, data []byte) []byte`.
- **Dependencies**: Go `crypto/hmac`, `crypto/sha256`.
- **Integration role**: Cryptographic primitive used by signing-key derivation and likely final signature assembly.
- **Risks**: Minimal; correctness delegated to stdlib.
- **Study notes**: Returns raw bytes (not hex), matching intermediate SigV4 key ladder needs.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/host.go`
- **Purpose**: Normalizes host header for signing by removing default ports.
- **Important symbols/config**:
  - `SanitizeHostForHeader(*http.Request)` mutates `r.Host` when port is default for scheme.
  - Helpers: `getHost`, `stripPort`, `portOnly`, `isDefaultPort`.
  - Includes IPv6-aware parsing behavior (adapted from Go 1.8 URL helpers).
- **Dependencies**: `net/http`, `strings`.
- **Integration role**: Prevents canonical host mismatches (`example.com:443` vs `example.com`) that would invalidate signatures.
- **Risks**:
  - Non-standard or missing scheme may affect default-port logic.
  - Custom host formatting edge cases (malformed bracket/port input) could behave unexpectedly.
- **Study notes**: `isDefaultPort` treats empty port as default (`true`), so no rewrite needed unless explicit default port exists.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/scope.go`
- **Purpose**: Builds credential scope string for SigV4.
- **Important symbols/config**: `BuildCredentialScope(signingTime, region, service)` => `YYYYMMDD/region/service/aws4_request`.
- **Dependencies**: `strings`, local `SigningTime`.
- **Integration role**: Scope string is embedded in `X-Amz-Credential` and ties signatures to date/region/service.
- **Risks**: Wrong region/service/time input directly invalidates signatures.
- **Study notes**: Final literal `aws4_request` must align with `deriveKey` terminal HMAC step.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/time.go`
- **Purpose**: Wraps `time.Time` with cached formatted outputs used in signing.
- **Important symbols/config**:
  - `SigningTime` with cached `timeFormat` and `shortTimeFormat`.
  - `TimeFormat()` and `ShortTimeFormat()` lazily memoize formatted strings.
- **Dependencies**: `time`, constants `TimeFormat`/`ShortTimeFormat`.
- **Integration role**: Reduces repeated formatting overhead and ensures consistent date strings across signer steps.
- **Risks**:
  - Not concurrency-safe for concurrent writes to cached fields (if same instance shared across goroutines).
  - If underlying `Time` were mutated after caching, cached strings would be stale.
- **Study notes**: Value is usually created per signing operation, which likely avoids concurrency/staleness issues in practice.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/aws/signer/internal/v4/util.go`
- **Purpose**: Misc helpers for canonicalization: space normalization and URI path extraction.
- **Important symbols/config**:
  - `StripExcessSpaces(string) string`: trims ends and collapses consecutive spaces.
  - `GetURIPath(*url.URL) string`: derives escaped path, including `Opaque` URL handling and default `/`.
- **Dependencies**: `net/url`, `strings`.
- **Integration role**: Supports canonical header/value normalization and canonical URI generation for SigV4 request building.
- **Risks**:
  - Space normalization is byte-based and only handles ASCII space (`' '`), not other whitespace types.
  - Opaque URL parsing logic is nuanced; unusual opaque forms may be hard to reason about.
- **Study notes**: `GetURIPath` explicitly strips query from `Opaque` and handles scheme separator before extracting path, mirroring signer canonical-path needs.

