# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/http/identifier.go

Source group: `group-033635-152e324d4f6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/http/identifier.go`

- **Purpose:** Defines the HTTP source identifier model used by BuildKit’s source framework, including URL/TLS selection, fetch-time metadata knobs, and provenance capture.
- **Important symbols/config:**
  - `NewHTTPIdentifier(str, tls)` builds URL with `http://` or `https://`.
  - `HTTPIdentifier` carries fetch/cache-affecting fields: `Checksum`, `Filename`, `Perm`, `UID`, `GID`, auth secret name, user headers, optional signature verify options.
  - `Scheme()` maps to `srctypes.HTTPScheme` / `srctypes.HTTPSScheme`.
  - `Capture()` parses pinned digest and records HTTP source in provenance (`provenance.Capture.AddHTTP`).
- **Dependencies:** BuildKit provenance packages, `source.Identifier` interface, `opencontainers/go-digest`, `pkg/errors`.
- **Integration role:** Canonical cross-component contract between frontend attrs/parsing and downstream resolver/snapshot logic in `source.go`.
- **Risks:**
  - `NewHTTPIdentifier` does no URL validation beyond string concatenation.
  - Provenance capture fails hard if `pin` digest is malformed.
- **Study notes:** This file is mostly schema + interface conformance; behavioral complexity lives in `source.go`.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/http/source.go`

- **Purpose:** Core HTTP/HTTPS source implementation for BuildKit: identifier parsing, metadata resolution, conditional revalidation via ETag, caching/snapshotting, auth header injection, optional PGP signature verification, and optional derived checksum response.
- **Important symbols/config:**
  - `supportedUserDefinedHeaders`: only `Accept` and `User-Agent` attrs are honored; others silently dropped.
  - `Source.Identifier(...)`: parses `pb.Attr*` into `HTTPIdentifier`, sorts headers for deterministic cache keys, validates signature options.
  - `resolveMetadata*` flow:
    - `resolveMetadataStatic` short-circuits when checksum pinned.
    - `resolveMetadataRef` uses resolver cache + metadata store, HEAD/GET with `If-None-Match`, falls back to full download.
  - Cache keying:
    - `urlHash()` includes URL, filename, perm/uid/gid, auth secret name, headers.
    - `formatCacheKey()` includes resolved filename, digest, last-modified, and same option fields.
  - `save(...)`: writes payload into snapshot ref, computes SHA256 digest, applies ownership/perms/timestamps, stores ETag + checksum/modtime metadata.
  - `newHTTPRequest(...)`: default UA, applies whitelisted headers, resolves auth from explicit secret or host-derived secret names:
    - `HTTP_AUTH_HEADER_<hostname>`
    - `HTTP_AUTH_TOKEN_<hostname>` (as `Bearer ...`)
  - Optional security/integrity paths:
    - `verifySignature(...)` uses `pgpsign.VerifyArmoredDetachedSignature`.
    - `computeChecksumResponse(...)` supports SHA256/384/512 plus bounded suffix hashing.
- **Dependencies:** BuildKit cache/session/snapshot/solver internals, secret provider, tracing transport, digest/cachedigest, PGP utility, stdlib HTTP/FS/path/time/json.
- **Integration role:** This is the concrete `source.Source` backend for HTTP assets used in LLB builds; bridges network fetches and BuildKit cache refs.
- **Risks:**
  - Silent header dropping may surprise callers and lead to auth/content-negotiation mismatches.
  - Trust path can rely on ETag revalidation; weak/broken server ETag behavior is partially mitigated but still variable.
  - Signature verification/checksum-response require materialized cached ref; failures can occur late after network/download.
  - Uses `Last-Modified`/ETag metadata from remote server; malicious or inconsistent server headers can reduce cache correctness/performance.
  - File name derivation depends on remote headers/path; sanitized by `SafeFileName`, but naming unpredictability affects reproducibility if not explicitly pinned.
- **Study notes:**
  - Determinism is intentionally enforced via sorted headers and JSON-based cache key hashing.
  - Integrity model layers: pinned digest check, optional detached signature verification, optional derived checksum API.
  - Good place to inspect next: caller-side attr emission (`pb.AttrHTTP*`) to understand end-to-end behavior.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/http/transport.go`

- **Purpose:** Wraps HTTP transport so special `buildkit-session` URLs are served from active BuildKit session upload streams instead of external network.
- **Important symbols/config:**
  - `newTransport(...)` returns `sessionHandler`.
  - `RoundTrip(req)`:
    - Pass-through for non-`buildkit-session` hosts.
    - Enforces `GET` for session host.
    - Uses `session.Manager.Any(...)` + `upload.New(...)` and pipes upload stream into HTTP response body.
- **Dependencies:** BuildKit `session` and `session/upload`, stdlib `net/http`, `io`, `context`, `pkg/errors`.
- **Integration role:** Enables unified fetch path in `source.go` (`http.Client`) for both normal HTTP URLs and session-backed ephemeral uploads.
- **Risks:**
  - Non-GET methods are hard-rejected (`invalid request`).
  - Stream lifecycle depends on session availability; errors surface as transport failures.
- **Study notes:** This is a protocol adapter layer, not generic HTTP logic; key behavior trigger is `req.URL.Host == "buildkit-session"`.

