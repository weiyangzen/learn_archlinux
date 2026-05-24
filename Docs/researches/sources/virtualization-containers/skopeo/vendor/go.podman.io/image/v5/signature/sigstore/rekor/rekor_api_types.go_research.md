# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/rekor/rekor_api_types.go

Source group: `group-037535-2907552e83be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/rekor/leveled_logger.go`

**Purpose**
- Adapter from `logrus` to `go-retryablehttp.LeveledLogger`, so retryable HTTP internals emit logs through the project’s logger.

**Important symbols/config**
- `type leveledLogger struct { logger *logrus.Logger }`
- `leveledLoggerForLogrus(*logrus.Logger) retryablehttp.LeveledLogger`
- `log(level, msg, keysAndValues)` converts key/value pairs into `logrus.Fields`.
- Methods implementing interface: `Debug`, `Info`, `Warn`, `Error`.

**Dependencies**
- `github.com/hashicorp/go-retryablehttp` (interface contract)
- `github.com/sirupsen/logrus` (actual logging backend)
- `fmt` for invalid-key fallback text.

**Integration role**
- Used by `newRekorClient` to wire retry-client logs into global `logrus` (`logrus.StandardLogger()`).

**Risks**
- Odd-length `keysAndValues` silently drops final dangling item (loop uses `len-1`).
- Non-string keys are coerced to synthetic string keys; avoids panic but may hide caller misuse.
- No explicit nil-check for `l.logger`.

**Study notes**
- Defensive choice favors resilience during failure paths over strict validation/panic.
- Behavior closely matches structured logger adapters used in other Go stacks.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/rekor/openapi_infra.go`

**Purpose**
- Minimal in-repo HTTP/JSON transport helpers extracted from go-openapi runtime behavior.

**Important symbols/config**
- `(*rekorClient).makeRequest(ctx, method, requestPath, bodyContent)`
  - Sets `Accept: application/json`.
  - Sets `Content-Type: application/json` and JSON-encodes body when present.
  - Builds URL path via `path.Join(r.basePath, requestPath)`.
  - Overwrites request URL `Scheme` and `Host` from `r.rekorURL`.
- `decodeHTTPResponseBodyAsJSON(res, data)`
  - `json.Decoder.UseNumber()`.
  - Treats `io.EOF` as non-error.

**Dependencies**
- Stdlib: `net/http`, `encoding/json`, `path`, `context`, `io`, `bytes`.

**Integration role**
- Shared plumbing for Rekor API calls (`createLogEntry`, `getLogEntryByUUID`), centralizing request construction and decode semantics.

**Risks**
- `path.Join` can alter path semantics and is called out in comments as less robust than URL-aware join.
- Ignores response `Content-Type`; blindly attempts JSON decode.
- EOF-as-success may mask unexpectedly empty responses.

**Study notes**
- Intentional compatibility with historical generated-client/openapi behavior, even where imperfect.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/rekor/rekor.go`

**Purpose**
- Core Rekor client lifecycle: configure signer integration, upload hashedrekord entries, and convert Rekor response into Sigstore SET bundle payload.

**Important symbols/config**
- `defaultRetryCount = 3`.
- `WithRekor(rekorURL)` returns signer option setting `SigstoreSigner.RekorUploader`.
- `type rekorClient { rekorURL, basePath, httpClient }`.
- `newRekorClient(rekorURL, baseTLSConfig)`:
  - Uses `retryablehttp` + `cleanhttp.DefaultTransport`.
  - Optional TLS config clone.
  - Retry max set to `3`.
  - Logger adapter wired via `leveledLoggerForLogrus`.
- `uploadEntry(ctx, proposedEntry)`:
  - Calls `createLogEntry`.
  - Handles 409 conflict via `Location` header + `getLogEntryByUUID`.
- `uploadKeyOrCert(...)`:
  - SHA-256 hash payload.
  - Builds `internal.RekorHashedrekordV001Schema`.
  - Uploads entry, enforces exactly one returned map entry.
  - Converts to SET via `rekorEntryToSET`, marshals JSON bytes.
- `rekorEntryToSET(entry)`:
  - Validates required fields.
  - Decodes base64 `Body`.
  - Constructs `internal.UntrustedRekorPayload` JSON + carries `SignedEntryTimestamp`.

**Dependencies**
- External: `go-cleanhttp`, `go-retryablehttp`, `logrus`.
- Internal: `go.podman.io/image/v5/signature/internal`, `.../sigstore/internal`.
- Stdlib crypto/encoding/http/url/context packages.

**Integration role**
- Bridge between image signature generation and transparency-log anchoring; returns SET bytes embedded in final signature artifact.

**Risks**
- Conflict recovery parses UUID by last `/` from `Location`; brittle if header format changes.
- Assumes `len(uploadedPayload)==1`; hard-fails otherwise.
- `rekorEntryToSET` trusts `Verification.SignedEntryTimestamp` presence/format indirectly.
- Base path normalization is simple prefixing; no deeper URL sanitization.

**Study notes**
- Strong emphasis on compatibility with cosign/Rekor conventions (SHA-256 hashing, hashedrekord schema).
- Explicit comments show tradeoffs: reduced reflection-based validation, pragmatic conflict handling for debug/replay scenarios.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/rekor/rekor_api.go`

**Purpose**
- Thin, hand-maintained equivalents of selected generated Rekor API client operations.

**Important symbols/config**
- `createLogEntryConflictError { location, err }` custom typed error for HTTP 409.
- `createLogEntry(ctx, proposedEntry)`:
  - `POST /api/v1/log/entries`.
  - Handles `201`, `400`, `409`, default unexpected.
- `getLogEntryByUUID(ctx, entryUUID)`:
  - `GET /api/v1/log/entries/{entryUUID}` with `url.PathEscape`.
  - Handles `200`, `404`, default unexpected.

**Dependencies**
- Stdlib: `context`, `fmt`, `net/http`, `net/url`.
- Uses local infra helpers/types (`makeRequest`, `decodeHTTPResponseBodyAsJSON`, `rekorError`, `rekorLogEntry`).

**Integration role**
- API surface consumed by higher-level upload flow in `rekor.go`, especially conflict fallback path.

**Risks**
- Error typing only specialized for conflict; other classes are plain formatted errors (less machine-actionable).
- Assumes error payload is JSON for non-2xx; decode failures can obscure status-specific details.
- Endpoint paths are hard-coded.

**Study notes**
- Deliberately narrowed subset of generated client to reduce dependency/complexity while preserving needed behavior.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/rekor/rekor_api_types.go`

**Purpose**
- Local type definitions for Rekor request/response payloads and minimal interface constraints for proposed entries.

**Important symbols/config**
- `rekorError { Code, Message }`.
- `rekorProposedEntry` interface requires `Kind()` and `SetKind(string)` (sanity gate on accepted entry-like objects).
- `rekorLogEntryAnon` with key fields:
  - `Body any`
  - `IntegratedTime`, `LogID`, `LogIndex`
  - `Verification` containing `InclusionProof`, `SignedEntryTimestamp`.
- `type rekorLogEntry map[string]rekorLogEntryAnon` (UUID-keyed map shape).
- `rekorInclusionProof` checkpoint/hash/tree metadata.

**Dependencies**
- No imports; pure structural types used across `rekor_api.go` and `rekor.go`.

**Integration role**
- Schema backbone for decoding Rekor responses and constructing validation/SET conversion flow.

**Risks**
- `Body any` is weakly typed; callers must runtime-assert string/base64.
- Pointer-heavy fields mean many nil checks required; missing data only caught later.
- `[]byte` JSON fields rely on base64 encoding semantics implicitly.

**Study notes**
- Types are intentionally permissive/flexible to mirror Rekor API variability while keeping local client lightweight.

