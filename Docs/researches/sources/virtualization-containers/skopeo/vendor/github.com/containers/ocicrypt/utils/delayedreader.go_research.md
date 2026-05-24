# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/utils/delayedreader.go

Source group: `group-037268-fcdc60fa4c5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/utils/delayedreader.go`

- **Purpose:** Implements `DelayedReader`, an `io.Reader` wrapper that buffers (delays) bytes so upstream read errors can be surfaced earlier while still preserving already-fetched data for subsequent reads.
- **Important symbols/configuration:** `DelayedReader` fields (`reader`, `err`, `buffer`, `bufbytes`, `bufoff`), `NewDelayedReader(reader, bufsize)`, `Read(p []byte)`, helper `min`.
- **Dependencies:** Standard `io`; relies on local `FillBuffer` from `ioutils.go`.
- **Integration role:** Stream-handling utility for crypto/image workflows where read-ahead and controlled EOF/error behavior are useful.
- **Risks:** `Read` returns `io.EOF` when internal delayed buffer is drained, which is subtle and easy to misuse in callers expecting non-EOF with final bytes; internal buffer is re-sliced/appended dynamically, so effective delay capacity can shift from initial allocation.
- **Study notes:** Trace state transitions across repeated `Read` calls (`err == nil` vs `err == io.EOF`) to understand when data comes from delay buffer vs direct temp buffer.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/utils/ioutils.go`

- **Purpose:** Small IO/command-exec helpers.
- **Important symbols/configuration:** `FillBuffer(reader, buffer)` wraps `io.ReadFull` and normalizes `io.ErrUnexpectedEOF` to `io.EOF`; `CommandExecuter` interface; `Runner.Exec(cmdName, args, input)`.
- **Dependencies:** `io`, `bytes`, `fmt`, `os/exec`.
- **Integration role:** `FillBuffer` is shared by streaming code (`DelayedReader`); `Runner` provides injectable command execution abstraction for components/tests.
- **Risks:** `Runner.Exec` has no timeout/context and can block on hanging commands; stderr is only surfaced on error, not success diagnostics.
- **Study notes:** The `CommandExecuter` interface enables mocking in tests; check call sites for trust boundaries around `cmdName`/`args`.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/utils/testing.go`

- **Purpose:** Test-oriented crypto material generation and certificate issuance helpers.
- **Important symbols/configuration:** `CreateRSAKey`, `CreateECDSAKey`, `CreateRSATestKey`, `CreateECDSATestKey`, `CreateTestCA`, `CertifyKey`, internal `certifyKey`.
- **Dependencies:** Go crypto/x509 stack, `pem`, `math/big`, `time`; uses `ParsePublicKey` from sibling utils.
- **Integration role:** Supports unit/integration tests needing ephemeral keys, PEM/DER outputs, and CA-signed certs.
- **Risks:** Uses deprecated PEM encryption APIs (`x509.EncryptPEMBlock`); fixed serial numbers (`1`) and short validity defaults are fine for tests but unsafe patterns for production if copied.
- **Study notes:** `CreateRSATestKey` can output DER or PEM; password handling only applies to PEM private key output.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/utils/utils.go`

- **Purpose:** Core parsing/type-detection utilities for decryption inputs (private/public keys, certs, GPG rings, JWK, PKCS#11 YAML) plus decryption-key classification.
- **Important symbols/configuration:** `ParsePrivateKey`, `ParsePublicKey`, `ParseCertificate`; type checks (`IsPrivateKey`, `IsPublicKey`, `IsCertificate`, `IsGPGPrivateKeyRing`, `IsPkcs11*`); `SortDecryptionKeys` output map keys (`privkeys`, `privkeys-passwords`, `x509s`, `gpg-privatekeys`).
- **Dependencies:** `crypto/x509`, `pem`, `base64`, `strings`, `errors`, `bytes`; external `github.com/go-jose/go-jose/v4`, `golang.org/x/crypto/openpgp`, `github.com/containers/ocicrypt/crypto/pkcs11`.
- **Integration role:** Normalizes heterogeneous user-supplied decryption materials into structured parameters consumed by ocicrypt decryption flows.
- **Risks:** Password-error detection is string-match based and locale/message fragile; legacy/deprecated crypto paths (PEM decrypt helpers, `openpgp` package); PEM private-key parsing path does not explicitly try `x509.ParseECPrivateKey` after PEM decode, which may reject SEC1 EC PEM keys.
- **Study notes:** `SortDecryptionKeys` expects comma-separated base64 entries with optional `:<base64 password>`; classification order is private key -> cert -> GPG ring, so ambiguous blobs follow first successful parser.

