# Research: sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/tlsconfig/certpool.go

Source group: `group-033304-be82a1008332`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/tlsconfig/certpool.go`

**Purpose**
- Provides `SystemCertPool()` wrapper in `tlsconfig` package that forwards to `x509.SystemCertPool()`.

**Important symbols / configuration**
- `func SystemCertPool() (*x509.CertPool, error)`: deprecated shim.
- `//go:fix inline`: hint for automated inlining/rewrite tooling.
- Deprecation note explicitly directs callers to `x509.SystemCertPool`.

**Dependencies**
- Standard library: `crypto/x509`.

**Integration role**
- Backward-compatibility surface for older imports/users of `tlsconfig.SystemCertPool`.
- Keeps API stable while migrating usage to stdlib directly.

**Risks**
- Minimal runtime risk (pure pass-through).
- Maintenance risk: deprecated API may linger and hide direct stdlib usage opportunities.

**Study notes**
- Treat as compatibility glue, not active TLS logic.
- When reading call-sites, prefer understanding behavior from `x509.SystemCertPool()` docs.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/tlsconfig/config.go`

**Purpose**
- Central TLS config builder for client/server with secure defaults, optional CA/cert loading, min-version enforcement, and encrypted private key rejection.

**Important symbols / configuration**
- `type Options`:
  - File inputs: `CAFile`, `CertFile`, `KeyFile`.
  - Client-only: `InsecureSkipVerify`.
  - Server-only: `ClientAuth`.
  - `ExclusiveRootPools`: when true, trust only CA(s) from `CAFile` (if provided), else use system roots.
  - `MinVersion`: optional override, validated and bounded.
  - `systemCertPool`: test hook for mocking system cert store.
- Defaults:
  - `defaultConfig()` sets `MinVersion = tls.VersionTLS12`.
  - `defaultCipherSuites` excludes weaker suites and is used by both client/server default constructors.
- TLS version validation:
  - `allTLSVersions`, `isValidMinVersion`, `adjustMinVersion`.
- Key handling:
  - `getPrivateKey()` rejects encrypted PEM via `x509.IsEncryptedPEMBlock` and returns `errEncryptedKeyDeprecated`.
- Cert/key loading:
  - `getCert()` for client path (optional if both empty).
  - Server path uses `tls.LoadX509KeyPair()` and is mandatory in practice.

**Dependencies**
- Standard library: `crypto/tls`, `crypto/x509`, `encoding/pem`, `errors`, `fmt`, `os`.
- No external runtime deps in this file; lives in vendored Docker `go-connections`.

**Integration role**
- Used by higher layers to build `*tls.Config` safely without duplicating TLS policy.
- Encodes Docker-oriented policy decisions:
  - TLS 1.2+ floor.
  - explicit cipher selection.
  - no support for legacy encrypted PEM private keys.
  - optional strict trust-root isolation with `ExclusiveRootPools`.

**Risks**
- `InsecureSkipVerify` can disable server cert verification if enabled by caller.
- Cipher suite list only affects TLS <=1.2; TLS 1.3 suites are not controlled here (Go behavior).
- Version map still allows TLS 1.0/1.1 inputs, but guard blocks lowering below default min in current flow.
- Server loads keypair directly; encrypted key error wording is heuristic, may conflate parse causes.
- `ExclusiveRootPools` with missing/incorrect `CAFile` can break trust unexpectedly.
- Uses deprecated `x509.IsEncryptedPEMBlock` intentionally (`nolint`) for explicit legacy-key rejection.

**Study notes**
- Read `Client()` and `Server()` as the main entry points; helpers (`certPool`, `getCert`, `adjustMinVersion`) are policy internals.
- Distinguish trust store behavior:
  - client: `RootCAs` set only when `CAFile` provided and verification enabled.
  - server: `ClientCAs` set only when client cert verification mode and `CAFile` are configured.
- Error messages are part of UX for TLS misconfiguration diagnosis; worth preserving in downstream refactors.

