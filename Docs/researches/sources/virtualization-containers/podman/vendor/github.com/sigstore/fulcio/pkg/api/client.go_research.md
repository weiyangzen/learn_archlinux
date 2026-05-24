# Research: sources/virtualization-containers/podman/vendor/github.com/sigstore/fulcio/pkg/api/client.go

Source group: `group-035478-01ae55592e4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/sigstore/fulcio/pkg/api/client.go`

**Purpose**
- Implements a vendored Go HTTP client for Fulcio v1 endpoints:
  - `POST /api/v1/signingCert` to request an ephemeral signing cert.
  - `GET /api/v1/rootCert` to fetch current root/CA chain.

**Important symbols / configuration**
- `CertificateRequest`, `Key`: request payload model (public key, signed email, CSR).
- `CertificateResponse`: splits returned PEM into leaf cert (`CertPEM`) and remaining chain (`ChainPEM`), plus decoded `SCT` header.
- `RootResponse`: wraps returned root-chain PEM bytes.
- `LegacyClient` interface: `SigningCert(...)`, `RootCert()`.
- `NewClient(url, opts...)`: builds `http.Client` with functional options.
- Options:
  - `WithTimeout(time.Duration)` -> sets `http.Client.Timeout`.
  - `WithUserAgent(string)` -> wraps transport to inject `User-Agent`.
- Constants:
  - `signingCertPath`, `rootCertPath`.
  - `SigstorePublicServerURL = "https://fulcio.sigstore.dev"`.

**Dependencies**
- Standard library only in this file: `net/http`, `net/url`, `encoding/json`, `encoding/pem`, `encoding/base64`, `path`, `time`, etc.
- Depends on Fulcio API behavior/protocol:
  - `201 Created` for signing cert success.
  - `200 OK` for root cert success.
  - `SCT` response header is base64.
  - PEM-encoded cert body format.

**Integration role**
- Serves as the low-level Fulcio transport used by higher-level sigstore flows in Podman’s vendored dependency tree.
- Encapsulates request construction, auth header (`Bearer <token>`), response status checks, and cert/chain extraction.

**Risks / edge cases**
- Strict status checks (`201`/`200`) may break if server success codes evolve.
- `SCT` decode fails hard if header missing/malformed.
- `pem.Decode` only consumes first PEM block as cert; remainder is assumed chain bytes without further validation.
- `RootCert()` returns coarse errors (`errors.New(string(body))`) with limited status context.
- No per-request context injection here; timeout is client-wide and optional (zero means default no timeout).

**Study notes**
- `LegacyClient` naming suggests compatibility layer; look for newer Fulcio client APIs elsewhere.
- `path.Join(endpoint.Path, ...)` normalizes URL paths safely for base-path deployments.
- User-Agent behavior is transport-level via custom `roundTripper`, only active when option is set.

