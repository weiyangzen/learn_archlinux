# Research: sources/virtualization-containers/podman/vendor/github.com/docker/go-connections/tlsconfig/certpool.go

Source group: `group-035232-ca47f252fff1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/docker/go-connections/tlsconfig/certpool.go`

**Purpose**
- Thin compatibility wrapper exposing `SystemCertPool()` in `tlsconfig`, now delegating directly to `x509.SystemCertPool()`.

**Important symbols / configuration**
- `SystemCertPool() (*x509.CertPool, error)`: deprecated shim.
- `//go:fix inline`: hint for automated refactoring/inlining.

**Dependencies**
- Standard library: `crypto/x509`.

**Integration role**
- Keeps older call sites compiling while upstream migrates to direct stdlib usage.
- Minimal logic; behavior equals Go’s system cert pool behavior.

**Risks**
- Deprecation drift: callers may keep using wrapper and miss direct stdlib migration.
- Platform-specific system pool behavior still applies (inherited from `x509.SystemCertPool`).

**Study notes**
- Safe to treat as pass-through; most meaningful TLS behavior lives in `config.go`.


### `sources/virtualization-containers/podman/vendor/github.com/docker/go-connections/tlsconfig/config.go`

**Purpose**
- Provides “secure-enough” TLS config builders for client/server usage with consistent defaults and optional CA/cert/key loading.

**Important symbols / configuration**
- `Options`:
  - Core files: `CAFile`, `CertFile`, `KeyFile`.
  - Client-only: `InsecureSkipVerify`.
  - Server-only: `ClientAuth`.
  - Trust behavior: `ExclusiveRootPools` (replace system roots vs append).
  - TLS floor: `MinVersion`.
  - Test seam: `systemCertPool` function injection.
- Defaults:
  - `defaultConfig()` sets `MinVersion = tls.VersionTLS12`.
  - Restrictive cipher list in `defaultCipherSuites` / `DefaultServerAcceptedCiphers`.
- Cert and key handling:
  - `certPool(opts)` loads system/new pool + optional CA PEM append.
  - `getPrivateKey()` rejects encrypted PEM keys (`errEncryptedKeyDeprecated`).
  - `getCert()` loads client cert/key pair when both paths set.
- Version validation:
  - `allTLSVersions`, `isValidMinVersion`, `adjustMinVersion`.
  - Rejects invalid/too-low requested min versions.
- Entrypoints:
  - `Client(options)` builds client TLS config.
  - `Server(options)` builds server TLS config and optional client-CA verification.

**Dependencies**
- Stdlib only: `crypto/tls`, `crypto/x509`, `encoding/pem`, `errors`, `fmt`, `os`.

**Integration role**
- Central TLS policy module for vendored Docker connection code in Podman stack.
- Enforces baseline TLS posture (TLS 1.2+) while allowing bounded overrides.
- Bridges file-based cert material into runtime `tls.Config` for both endpoints.

**Risks**
- `InsecureSkipVerify` can disable certificate verification if enabled.
- Min-version map still permits TLS 1.0/1.1 as user input, but guard prevents going below default baseline unless default itself changes.
- Cipher suite pinning may age over time relative to Go defaults/best practices.
- Encrypted private keys are intentionally unsupported; deployments relying on them will fail.
- CA loading errors are surfaced directly; bad PEM or missing files cause startup/connection failures.

**Study notes**
- `Client()` only sets `RootCAs` when `CAFile` is non-empty and verification is enabled; otherwise system/default trust path is used implicitly.
- `ExclusiveRootPools` only changes behavior when CA material is loaded (`CAFile`), otherwise system roots are used.
- Server path uses `tls.LoadX509KeyPair`; client path manually reads/parses to enforce encrypted-key rejection semantics.

