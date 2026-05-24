# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/utils/delayedreader.go

Source group: `group-028826-fb13f9ac256e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/utils/delayedreader.go`
- **Purpose**: Implements `DelayedReader`, an `io.Reader` wrapper that keeps a rolling delayed buffer so upstream read errors can surface before all buffered bytes are drained.
- **Important symbols/config**:
  - `DelayedReader{reader, err, buffer, bufbytes, bufoff}` manages delayed-window state.
  - `NewDelayedReader(reader, bufsize)` sets delay window size (`bufsize`).
  - `Read(p)` does two-stage reads: serve delayed bytes first, then refill delay from newly read bytes.
- **Dependencies**:
  - `io`
  - Internal `FillBuffer` helper from `ioutils.go`.
- **Integration role**: Stream-processing utility for crypto/container pipelines where early error visibility is preferred over “drain everything then error”.
- **Risks**:
  - If `bufsize == 0`, `Read` can return `io.EOF` too early even when source is not exhausted.
  - Non-EOF source errors are returned immediately, potentially dropping still-buffered data by design.
  - Not concurrency-safe.
- **Study notes**: Track invariants around `bufbytes/bufoff` and the slice reshaping+`append` path that maintains the delay window.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/utils/ioutils.go`
- **Purpose**: Small IO/command-exec helpers.
- **Important symbols/config**:
  - `FillBuffer(reader, buffer)` wraps `io.ReadFull`; normalizes `io.ErrUnexpectedEOF` to `io.EOF`.
  - `CommandExecuter` interface enables mocking command execution.
  - `Runner.Exec(cmdName, args, input)` runs commands with stdin bytes, captures stdout/stderr.
- **Dependencies**:
  - `io`, `bytes`, `os/exec`, `fmt`.
- **Integration role**: Shared primitive layer used by stream readers and components needing shell command delegation with testable abstraction.
- **Risks**:
  - `ReadFull` behavior may block until buffer full/EOF; can be undesirable for incremental streams.
  - No timeout/context in `Runner.Exec`; hung subprocesses can block caller.
  - Error text includes stderr (useful, but may leak sensitive output).
- **Study notes**: Interface-based injection (`CommandExecuter`) is the key seam for unit tests.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/utils/testing.go`
- **Purpose**: Test-only crypto material generation (RSA/ECDSA keys, CA, cert issuance).
- **Important symbols/config**:
  - `CreateRSAKey`, `CreateECDSAKey` generate private keys.
  - `CreateRSATestKey(bits, password, pemencode)` emits DER or PEM; PEM private key may be password-encrypted.
  - `CreateECDSATestKey(curve)` emits DER pub/priv.
  - `CreateTestCA()` returns RSA key + self-signed CA cert.
  - `CertifyKey` / `certifyKey` signs certs using CA material; default template if nil.
- **Dependencies**:
  - Go crypto/x509 stack, `pem`, `time`, `math/big`.
  - Internal dependency: `ParsePublicKey` from `utils.go`.
- **Integration role**: Provides deterministic helper APIs for ocicrypt tests needing generated cert/key fixtures.
- **Risks**:
  - Uses deprecated PEM encryption API (`x509.EncryptPEMBlock`) intentionally for compatibility.
  - Default serial numbers are fixed (`1`), fine for tests but unsafe for real PKI semantics.
  - Time-based validity windows (`time.Now`) can create edge-case flakiness.
- **Study notes**: Distinguish DER-vs-PEM pathways; password handling only exists in RSA PEM helper.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/utils/utils.go`
- **Purpose**: Key/certificate parsing, key-type detection, and decryption-key list classification.
- **Important symbols/config**:
  - Parsers with fallback chains:
    - `ParsePrivateKey`: DER (`PKCS8/PKCS1/EC`) -> PEM (decrypt optional) -> JWK -> PKCS11 YAML.
    - `ParsePublicKey`: DER -> PEM -> JWK -> PKCS11 YAML.
    - `ParseCertificate`: DER -> PEM.
  - Type checks: `IsPrivateKey`, `IsPublicKey`, `IsCertificate`, `IsGPGPrivateKeyRing`, PKCS11 predicates.
  - `SortDecryptionKeys(b64ItemList)` input format: comma-separated base64 items, optional `:base64(password)`.
  - Output map keys include `"privkeys"`, `"privkeys-passwords"`, `"x509s"`, `"gpg-privatekeys"`.
- **Dependencies**:
  - Stdlib crypto/encoding packages.
  - External: `github.com/go-jose/go-jose/v4` (JWK), `golang.org/x/crypto/openpgp`, `github.com/containers/ocicrypt/crypto/pkcs11`.
- **Integration role**: Central normalization layer for mixed key material accepted by higher-level ocicrypt decryption logic.
- **Risks**:
  - `IsPasswordError` relies on substring matching in error text (brittle).
  - PEM private-key fallback path does not attempt `x509.ParseECPrivateKey` after PEM decode/decrypt (possible EC PEM parse gap).
  - Generic stringly-typed map keys in `SortDecryptionKeys` are easy to misuse across call sites.
  - OpenPGP package is legacy/deprecated in modern Go ecosystems.
- **Study notes**: Main behavior is in parser fallback order and error semantics; study callers to confirm expectations for partial/malformed key lists and password alignment with `"privkeys-passwords"`.

