# Research: sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/CONTRIBUTING.md

Source group: `group-035249-41b8feb32271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/.gitignore`
- **Purpose**: Keeps generated/test artifacts from the `jose-util` subtool out of VCS.
- **Important entries**: `jose-util/jose-util` (built binary), `jose-util.t.err` (test error output).
- **Dependencies**: Tied to `jose-util` build/test workflow.
- **Integration role**: Maintains clean vendored tree in Podman source snapshots.
- **Risks / study notes**: Minimal runtime impact; useful signal that `jose-util` has local executable + cram-style tests.

### FILE: `.../v4/.golangci.yml`
- **Purpose**: Lint policy for go-jose.
- **Important config**:
  - `enable-all: true` with explicit disables (`gochecknoglobals`, `funlen`, etc.).
  - `modules-download-mode: readonly` to avoid mutating module graph in CI.
  - `gocyclo.min-complexity: 35`.
  - Multiple `issues.exclude-rules`, notably for `json/` fork and crypto-related gosec noise.
- **Dependencies**: `golangci-lint`, project structure (`json/`, `jwk.go`).
- **Integration role**: Enforces strict static checks while documenting intentional exceptions.
- **Risks / study notes**: Exclusions can hide real issues if reused blindly; `json/` path exclusions indicate deliberate divergence from standard lint expectations.

### FILE: `.../v4/.travis.yml`
- **Purpose**: Legacy CI pipeline (Travis) for tests, lint, coverage, and `jose-util` cram tests.
- **Important config**:
  - Go versions listed: `1.13.x`, `1.14.x`, `tip` (historical).
  - Installs `goveralls`, `gocovmerge`, `golangci-lint v1.18.0`, `cram`.
  - Runs package-wise coverage then merges profiles.
- **Dependencies**: Travis CI, pip/cram, coverage tooling, `jose-util`.
- **Integration role**: Historical quality gate; useful for understanding intended test matrix and tooling.
- **Risks / study notes**: Outdated Go/tool versions vs current README requirements; treat as historical reference, not current build truth.

### FILE: `.../v4/CONTRIBUTING.md`
- **Purpose**: Contributor process and coding hygiene guidance.
- **Important guidance**: Follow style/conventions, run `go test`, `go fmt`, and recommends `golint` + `errcheck`.
- **Dependencies**: Standard Go developer toolchain.
- **Integration role**: Lightweight project norms doc.
- **Risks / study notes**: Mentions older tooling (`golint`), while repo now uses stricter `golangci-lint` config.

### FILE: `.../v4/LICENSE`
- **Purpose**: Apache 2.0 license grant and conditions.
- **Important terms**: Redistribution notice requirements, patent grant/termination, “AS IS” disclaimer.
- **Dependencies**: Legal/compliance workflows for vendored code.
- **Integration role**: Governs Podman’s reuse of this vendored library.
- **Risks / study notes**: Ensure downstream redistribution preserves required notices and license text.

### FILE: `.../v4/README.md`
- **Purpose**: High-level project scope, supported JOSE standards/algorithms, versioning, and caveats.
- **Important content**:
  - Implements JWE/JWS/JWT-related functionality.
  - Uses a forked `encoding/json` with case-sensitive matching.
  - Version policy: v4 stable, v5 forthcoming with breaking changes.
  - Algorithm and key-type support matrices.
- **Dependencies**: RFC 7515/7516/7518/7519, internal `json` fork, `jose-util`.
- **Integration role**: Canonical behavior/compatibility contract for consumers.
- **Risks / study notes**: JSON case-sensitivity is a major interoperability/security behavior choice; verify assumptions when comparing with other JOSE libs.

### FILE: `.../v4/SECURITY.md`
- **Purpose**: Vulnerability reporting process.
- **Important config**: Supported versions listed as `>= v3`; directs reports to Let’s Encrypt security contact.
- **Dependencies**: Let’s Encrypt security response process.
- **Integration role**: Security disclosure path for upstream issues affecting vendored dependency.
- **Risks / study notes**: For Podman-maintained vendored snapshots, patch latency depends on upstream + vendor update cadence.

### FILE: `.../v4/asymmetric.go`
- **Purpose**: Asymmetric crypto primitives for JWE/JWS (RSA, ECDSA/ECDH, Ed25519).
- **Important symbols**:
  - Types: `rsaEncrypterVerifier`, `rsaDecrypterSigner`, `ecEncrypterVerifier`, `ecDecrypterSigner`, `ecKeyGenerator`, `ed*` structs.
  - Constructors: `newRSARecipient`, `newRSASigner`, `newECDHRecipient`, `newECDSASigner`, `newEd25519Signer`.
  - Core ops: `encryptKey/decryptKey`, `signPayload/verifyPayload`.
- **Dependencies**: Go `crypto/*`, `josecipher` (ECDH derivation, key wrap), local `json` for EPK header marshaling.
- **Integration role**: Backend for `signing.go` and `crypter.go` algorithm-specific operations.
- **Risks / study notes**:
  - Explicit mitigations for RSA1_5 chosen-ciphertext handling and historical panic recovery.
  - Curve/bit-size checks are strict; malformed or mismatched keys fail early.
  - Ed25519 only in signatures, not encryption.

### FILE: `.../v4/crypter.go`
- **Purpose**: JWE construction/decryption orchestration and recipient handling.
- **Important symbols**:
  - Interfaces: `Encrypter`, `contentCipher`, `keyGenerator`, `keyEncrypter`, `keyDecrypter`.
  - Types: `genericEncrypter`, `Recipient`, `EncrypterOptions`.
  - Entry points: `NewEncrypter`, `NewMultiEncrypter`, `EncryptWithAuthData`, `Decrypt`, `DecryptMulti`.
- **Dependencies**: `asymmetric.go`, `symmetric.go`, `jwk.go` (`tryJWKS`), header/parsing utilities.
- **Integration role**: Central JWE control path; wires algorithms, headers, CEK lifecycle, AAD, compression, multi-recipient behavior.
- **Risks / study notes**:
  - `DIRECT` and `ECDH_ES` restricted in multi-recipient mode.
  - Compression/decompression safety limits are security-sensitive.
  - Header merging rules and recipient-specific handling are critical for correctness.

### FILE: `.../v4/doc.go`
- **Purpose**: Package-level GoDoc summary for `jose`.
- **Important content**: Declares JWE/JWS support, optional JWT subpackage, compact/JSON serializations, multi-recipient support.
- **Dependencies**: Documentation only.
- **Integration role**: Public API discoverability in `pkg.go.dev`.
- **Risks / study notes**: No runtime risk; use as concise scope statement.

### FILE: `.../v4/encoding.go`
- **Purpose**: Shared encoding/compression utilities and JOSE-specific base64 helpers.
- **Important symbols**:
  - `mustSerializeJSON` (panics on marshal error or top-level `null` safeguard).
  - `compress/decompress`, `deflate/inflate` with decompression size cap.
  - `byteBuffer` type with custom JSON base64url marshal/unmarshal.
  - `base64JoinWithDots` for compact JOSE serialization.
- **Dependencies**: `compress/flate`, base64, local `json`.
- **Integration role**: Used by JWE/JWS parse/serialize paths and header field encoding.
- **Risks / study notes**:
  - Panic behavior in `mustSerializeJSON` requires callers to provide “known-good” values.
  - Inflate cap (max of 250KB or 10x input) is anti-zip-bomb control.

### FILE: `.../v4/jwe.go`
- **Purpose**: JWE parse/sanitize/serialize logic for compact + JSON forms.
- **Important symbols**:
  - Data types: `rawJSONWebEncryption`, `JSONWebEncryption`, `recipientInfo`.
  - Entry points: `ParseEncrypted`, `ParseEncryptedJSON`, `ParseEncryptedCompact`.
  - Validation: `sanitized`, `validateAlgEnc`.
  - Serialization: `CompactSerialize`, `FullSerialize`.
- **Dependencies**: `encoding.go` (`stripWhitespace`, base64 helpers), `shared.go` header logic, local `json`.
- **Integration role**: Converts wire format into validated internal object used by `crypter.go` decrypt flows.
- **Risks / study notes**:
  - Enforces non-empty allowlists for `alg` and `enc`.
  - Rejects nonce in unprotected headers.
  - Preserves original protected header bytes for auth-data fidelity.

### FILE: `.../v4/jwk.go`
- **Purpose**: JWK/JWKS parse, validation, thumbprints, and key conversion between Go types and RFC forms.
- **Important symbols**:
  - Types: `rawJSONWebKey`, `JSONWebKey`, `JSONWebKeySet`.
  - Core methods: `MarshalJSON`, `UnmarshalJSON`, `Thumbprint`, `Valid`, `Public`, `IsPublic`, `Key(kid)`.
  - Helpers: RSA/EC/Ed25519 conversion routines, `tryJWKS`.
- **Dependencies**: `crypto/*`, `x509`, local `json`, shared curve helpers.
- **Integration role**: Key material ingestion and selection across signing/encryption verification/decryption APIs.
- **Risks / study notes**:
  - Strong consistency checks between JWK fields and x5c/x5t/x5t#S256.
  - Strict curve/coordinate length checks reduce malformed-key risk.
  - `tryJWKS` requires `kid`; absent/mismatched `kid` causes lookup failure.

### FILE: `.../v4/jws.go`
- **Purpose**: JWS parse/sanitize/serialize for compact/JSON/detached forms.
- **Important symbols**:
  - Types: `rawJSONWebSignature`, `JSONWebSignature`, `Signature`.
  - Entry points: `ParseSigned`, `ParseSignedCompact`, `ParseDetached`, `ParseSignedJSON`.
  - Validation helpers: `ErrUnexpectedSignatureAlgorithm`, `sanitized`.
  - Serialization: `CompactSerialize`, `DetachedCompactSerialize`, `FullSerialize`.
- **Dependencies**: local `json`, base64 helpers, header sanitization.
- **Integration role**: Produces normalized signature objects consumed by verification in `signing.go`.
- **Risks / study notes**:
  - Enforces caller-supplied allowed signature algorithms.
  - Rejects unprotected nonce.
  - Preserves raw protected header bytes to avoid reserialization drift in signing input.

### FILE: `.../v4/opaque.go`
- **Purpose**: Extension interfaces for external/HSM-like key operations.
- **Important symbols**:
  - Interfaces: `OpaqueSigner`, `OpaqueVerifier`, `OpaqueKeyEncrypter`, `OpaqueKeyDecrypter`.
  - Adapters: `opaqueSigner`, `opaqueVerifier`, `opaqueKeyEncrypter`, `opaqueKeyDecrypter`.
  - Constructors: `newOpaqueSigner`, `newOpaqueKeyEncrypter`.
- **Dependencies**: Internal signer/encrypter abstractions.
- **Integration role**: Allows opaque key management while preserving JOSE API surface.
- **Risks / study notes**:
  - `OpaqueKeyEncrypter` includes unexported method, effectively package-scoped for full implementation.
  - Security guarantees depend on external implementation correctness.

### FILE: `.../v4/shared.go`
- **Purpose**: Shared types/constants/errors/header parsing utilities across JWE/JWS/JWK modules.
- **Important symbols**:
  - Algorithm enums: `KeyAlgorithm`, `SignatureAlgorithm`, `ContentEncryption`, `CompressionAlgorithm`.
  - Error vars: `ErrCryptoFailure`, `ErrUnsupportedAlgorithm`, etc.
  - Header machinery: `rawHeader`, `Header`, `sanitized`, `merge`, `checkNoCritical`, `checkSupportedCritical`.
  - Curve helpers: `curveName`, `curveSize`.
- **Dependencies**: `x509`, base64, local `json`.
- **Integration role**: Core schema contract and validation substrate used everywhere.
- **Risks / study notes**:
  - Header merge precedence and “isSet” semantics affect security-sensitive interpretation.
  - Critical header handling is intentionally strict (unsupported critical => reject).

### FILE: `.../v4/signing.go`
- **Purpose**: JWS signing and verification orchestration on top of algorithm-specific primitives.
- **Important symbols**:
  - Public APIs: `Signer`, `SigningKey`, `SignerOptions`, `NewSigner`, `NewMultiSigner`.
  - Verification APIs: `Verify`, `DetachedVerify`, `VerifyMulti`, `DetachedVerifyMulti`.
  - Options helpers: `WithHeader`, `WithCritical`, `WithBase64`, `WithType`, `WithContentType`.
  - Internal glue: `genericSigner`, `makeJWSRecipient`, `newVerifier`.
- **Dependencies**: `asymmetric.go`, `symmetric.go`, `opaque.go`, `jwk.go` (`tryJWKS`), header utilities.
- **Integration role**: Main JWS execution path, including protected-header construction and policy checks.
- **Risks / study notes**:
  - Handles RFC critical header rules (`crit` must be protected).
  - Supports unencoded payload (`b64=false`) and marks it critical.
  - Embedding JWK vs using `kid` is mutually exclusive by design to avoid ambiguity.

### FILE: `.../v4/symmetric.go`
- **Purpose**: Symmetric crypto for JWE/JWS: content ciphers, key wrapping, PBES2, and HMAC signatures.
- **Important symbols**:
  - `RandReader` injection point for tests.
  - Types: `symmetricKeyCipher`, `symmetricMac`, `aeadContentCipher`, `randomKeyGenerator`, `staticKeyGenerator`.
  - Core funcs: `getContentCipher`, `encryptKey/decryptKey`, `hmac`, `newSymmetricRecipient`, `newSymmetricSigner`.
  - PBES2 config: `defaultP2C = 600000`, `defaultP2SSize = 16`.
- **Dependencies**: Go crypto libs, `crypto/pbkdf2`, `josecipher` (AES-KW, CBC-HMAC).
- **Integration role**: Implements symmetric branch used by `crypter.go` and `signing.go`.
- **Risks / study notes**:
  - PBES2 `p2c` upper-bound check (`<= 1,000,000`) is explicit DoS mitigation.
  - HMAC key length enforcement aligns with RFC 7518.
  - In PBES2 encrypt path, `pbkdf2.Key` error branch returns `nil` error (likely bug: `return recipientInfo{}, nil` on failure).

