# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/rekor/rekor_api_types.go

Source group: `group-035727-3909d0eae977`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/rekor/leveled_logger.go`

- **Purpose**: Adapter from `logrus` to `go-retryablehttp.LeveledLogger` so retryable HTTP internals can log through Podman/image’s existing logger.
- **Important symbols/configuration**:
  - `type leveledLogger` wraps `*logrus.Logger`.
  - `leveledLoggerForLogrus(...)` returns `retryablehttp.LeveledLogger`.
  - `log(...)` converts variadic key/value pairs into `logrus.Fields`.
  - Level methods: `Debug`, `Info`, `Warn`, `Error`.
- **Dependencies**: `github.com/hashicorp/go-retryablehttp`, `github.com/sirupsen/logrus`, `fmt`.
- **Integration role**: Used by Rekor client construction (`newRekorClient`) to wire retry logging.
- **Risks**:
  - Odd number of `keysAndValues` silently drops the last value (`len-1` loop bound).
  - Non-string keys are stringified as synthetic field names; avoids panic but can pollute logs.
- **Study notes**:
  - Defensive behavior is intentional for failure-path logging.
  - No filtering/redaction here; sensitive fields passed by callers would be logged.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/rekor/openapi_infra.go`

- **Purpose**: Minimal OpenAPI runtime replacement for making JSON HTTP requests and decoding JSON responses.
- **Important symbols/configuration**:
  - `makeRequest(...)`: sets `Accept: application/json`; sets `Content-Type` and JSON-encodes body when present.
  - Uses `path.Join(r.basePath, requestPath)` then overrides `req.URL.Scheme/Host` from `r.rekorURL`.
  - `decodeHTTPResponseBodyAsJSON(...)`: `json.Decoder` with `UseNumber`; treats `io.EOF` as success.
- **Dependencies**: stdlib `net/http`, `encoding/json`, `path`, `io`, `bytes`, `context`.
- **Integration role**: Shared transport/serialization layer consumed by Rekor API wrappers (`createLogEntry`, `getLogEntryByUUID`).
- **Risks**:
  - `path.Join` may alter path semantics; comment acknowledges `JoinPath` would be safer for escaping.
  - Blindly assumes JSON response regardless of `Content-Type`.
  - EOF-as-success can mask unexpectedly empty response bodies.
- **Study notes**:
  - Behavior is deliberately compatibility-oriented with historical `go-openapi/runtime` paths.
  - Host/scheme from `rekorURL`; path authority comes from `basePath + requestPath`.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/rekor/rekor.go`

- **Purpose**: Core Rekor integration for sigstore signing flow: configure uploader, submit entry, convert Rekor response into SET bundle bytes.
- **Important symbols/configuration**:
  - `WithRekor(rekorURL)` option injects `s.RekorUploader = client.uploadKeyOrCert`.
  - `defaultRetryCount = 3`.
  - `rekorClient{rekorURL, basePath, httpClient}`.
  - `newRekorClient(...)`: retryable HTTP client + clean transport; optional TLS clone; retries + logger.
  - `uploadKeyOrCert(...)`: builds `hashedrekord` payload (`sha256` of artifact payload), uploads, expects exactly one log entry, converts via `rekorEntryToSET`.
  - `rekorEntryToSET(...)`: validates required fields, base64-decodes body, emits `internal.UntrustedRekorSET`.
  - `uploadEntry(...)`: handles 409 conflicts by parsing `Location` and calling `getLogEntryByUUID`.
- **Dependencies**:
  - External: `go-cleanhttp`, `go-retryablehttp`, `logrus`.
  - Internal packages: `signature/internal`, `signature/sigstore/internal`.
  - Crypto/encoding stdlib (`sha256`, `base64`, `hex`, `json`).
- **Integration role**: Bridge between signer internals and Rekor transparency log; produces bundle material embedded in signatures.
- **Risks**:
  - Conflict path depends on `Location` format and last `/` parsing.
  - `uploadKeyOrCert` hard-fails unless returned map has exactly one entry.
  - Validation in `rekorEntryToSET` is minimal by design (skips stricter schema checks).
  - TLS API is marked FIXME; currently no explicit Fulcio/Rekor shared trust policy in this code.
- **Study notes**:
  - Payload hash algorithm fixed to SHA-256 for cosign compatibility.
  - Comments indicate pragmatic tradeoff: avoid reflection-heavy generated validators.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/rekor/rekor_api.go`

- **Purpose**: Thin, hand-maintained API wrappers for Rekor endpoints, adapted from generated client logic.
- **Important symbols/configuration**:
  - `createLogEntryConflictError{location, err}` carries HTTP 409 conflict metadata.
  - `createLogEntry(...)` handles:
    - `201 Created` -> decode `rekorLogEntry`
    - `400 Bad Request` -> decode `rekorError`, return formatted error
    - `409 Conflict` -> decode `rekorError`, return `createLogEntryConflictError` with `Location` header
    - default -> decode `rekorError`, unexpected status
  - `getLogEntryByUUID(...)` uses `url.PathEscape(entryUUID)` and handles `200`, `404`, default.
- **Dependencies**: stdlib `net/http`, `net/url`, `context`, `fmt`; uses `makeRequest`/`decodeHTTPResponseBodyAsJSON`.
- **Integration role**: HTTP status-to-domain-error mapping layer used by higher-level upload flow in `rekor.go`.
- **Risks**:
  - Error decoding assumes JSON even on unexpected server responses.
  - Only select status codes are modeled; protocol changes could degrade diagnostics.
- **Study notes**:
  - Conflict error type is critical for duplicate-entry recovery in `uploadEntry`.
  - UUID endpoint path escaping is correctly explicit here.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/rekor/rekor_api_types.go`

- **Purpose**: Local type model for Rekor request/response payload fragments needed by this integration.
- **Important symbols/configuration**:
  - `rekorError` (`code`, `message`) for API error bodies.
  - `rekorProposedEntry` interface requires `Kind()/SetKind(string)` as minimal sanity contract.
  - `rekorLogEntry` is `map[string]rekorLogEntryAnon` (UUID-keyed entries).
  - `rekorLogEntryAnon` fields: `Body`, `IntegratedTime`, `LogID`, `LogIndex`, optional `Verification`, optional `Attestation`.
  - `rekorInclusionProof` structure included under verification.
- **Dependencies**: No imports; pure type declarations.
- **Integration role**: Shared contract between upload/request code and SET conversion (`rekorEntryToSET`).
- **Risks**:
  - Heavy use of pointers and `any` (`Body`) shifts validation burden to runtime checks.
  - Loose interface constraint (`Kind` only) permits structurally invalid proposed entries until request time.
- **Study notes**:
  - `rekorLogEntry` map shape explains single-entry extraction logic in `uploadKeyOrCert`.
  - `SignedEntryTimestamp` stored as `[]byte`, later serialized into untrusted SET bundle.

