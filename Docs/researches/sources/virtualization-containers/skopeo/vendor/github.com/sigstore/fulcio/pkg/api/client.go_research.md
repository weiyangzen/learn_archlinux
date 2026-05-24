# Research: sources/virtualization-containers/skopeo/vendor/github.com/sigstore/fulcio/pkg/api/client.go

Source group: `group-037397-95e6a306d59b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/fulcio/pkg/api/client.go`

### Purpose
Implements a legacy Fulcio HTTP client for requesting signing certificates and retrieving the current root certificate chain from a Fulcio server (default public endpoint constant provided).

### Important symbols / configuration
- `LegacyClient` interface:
  - `SigningCert(cr, token)` -> issues cert request to `/api/v1/signingCert`.
  - `RootCert()` -> fetches CA chain from `/api/v1/rootCert`.
- Request/response models:
  - `CertificateRequest` supports `PublicKey`, `SignedEmailAddress`, `CertificateSigningRequest`.
  - `CertificateResponse` returns leaf cert PEM, chain PEM, and SCT bytes.
  - `RootResponse` wraps returned chain PEM.
- Constants:
  - `signingCertPath`, `rootCertPath`
  - `SigstorePublicServerURL = "https://fulcio.sigstore.dev"`
- Client construction:
  - `NewClient(url, opts...)` with functional options (`WithTimeout`, `WithUserAgent`).
  - Optional wrapping transport (`roundTripper`) injects `User-Agent` header.

### Dependencies
- Standard library only: `net/http`, `net/url`, `encoding/json`, `encoding/pem`, `encoding/base64`, `path`, `io`, `bytes`, `time`, etc.
- Internal dependency surface: `createRoundTripper` and option plumbing are local to this file.

### Integration role
- Acts as transport adapter between higher-level sigstore/skopeo logic and Fulcio REST API.
- Encodes certificate request JSON, attaches OIDC bearer token, parses Fulcio response format:
  - expects `201 Created` for signing endpoint,
  - expects base64 `SCT` response header,
  - splits returned PEM blob into first cert block + remaining chain.
- Root retrieval is simpler pass-through PEM fetch with `200 OK` check.

### Risks / edge cases
- `path.Join` on URL paths can normalize unexpectedly if base path handling is unusual; generally fine for API paths but worth awareness in proxied deployments.
- `SigningCert` hard-fails if `SCT` header is missing/malformed (base64 decode error).
- PEM parsing assumes first PEM block is the leaf cert; additional non-cert blocks could mislead parsing.
- Error handling inconsistency:
  - `SigningCert` includes HTTP method/URL/status/body in errors.
  - `RootCert` returns raw body string on non-200 (less structured).
- `WithUserAgent` comment is misleading (“media type of the signature”) versus actual behavior (HTTP User-Agent).
- No retry/backoff logic; transient network or Fulcio errors are surfaced directly.

### Study notes
- This is explicitly a “LegacyClient”; check newer Fulcio client packages for parity and migration patterns.
- For callers, provide a timeout via `WithTimeout` to avoid hanging network operations.
- Validate upstream expectations about SCT presence and PEM ordering before changing parsing behavior.

