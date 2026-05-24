# Research: sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/CONTRIBUTING.md

Source group: `group-028861-dd5ee2b81664`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/.gitignore`
- **Purpose:** Ignore local build/test artifacts for the upstream `go-jose` repo.
- **Important entries:** `jose-util/jose-util` binary and `jose-util.t.err` cram test error output.
- **Dependencies:** Tied to `jose-util` CLI and cram-based test workflow.
- **Integration role:** Keeps vendored source clean when upstream tests/builds are run locally.
- **Risks:** Minimal; if paths change, ignored artifacts may start showing up in VCS.
- **Study notes:** Indicates this library ships a testable CLI utility alongside core package code.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/.golangci.yml`
- **Purpose:** Lint policy for upstream `go-jose`.
- **Important config:** `enable-all: true` with targeted disables (`funlen`, `goconst`, etc.); `modules-download-mode: readonly`; `gocyclo.min-complexity: 35`.
- **Dependencies:** `golangci-lint` toolchain; relies on path-based exclusions for `json/`, tests, `jwk.go`.
- **Integration role:** Documents expected static-analysis baseline for contributors.
- **Risks:** Broad disable/exclusion rules can mask issues in sensitive crypto parsing code.
- **Study notes:** High complexity threshold and per-path suppression suggest pragmatic tradeoffs in legacy/security-heavy code.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/.travis.yml`
- **Purpose:** Legacy CI pipeline definition.
- **Important config:** Go matrix (`1.13.x`, `1.14.x`, `tip`), lint run, per-package coverage merge, `jose-util` cram tests.
- **Dependencies:** `goveralls`, `gocovmerge`, `golangci-lint`, Python `cram`.
- **Integration role:** Historical source of upstream test/lint expectations.
- **Risks:** Travis + old Go versions likely stale; may not reflect current maintained CI/runtime constraints.
- **Study notes:** Useful for understanding test surface (`./`, `./jwt`, `./cipher`, `./cryptosigner`, forked `./json`).

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/CONTRIBUTING.md`
- **Purpose:** Lightweight contribution guidance.
- **Important guidance:** Follow style conventions, run `go test`, `go fmt`, and recommends `golint`/`errcheck`.
- **Dependencies:** Standard Go tooling.
- **Integration role:** Process doc only.
- **Risks:** Very minimal and possibly outdated versus current lint stack (`golangci-lint` config is richer).
- **Study notes:** Confirms test-first and formatting discipline upstream expects.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/LICENSE`
- **Purpose:** Apache-2.0 license text.
- **Important terms:** Patent grant, redistribution conditions, NOTICE handling, warranty disclaimer.
- **Dependencies:** Legal/compliance workflows.
- **Integration role:** Governs reuse of vendored library inside containerd tree.
- **Risks:** Compliance risk if redistribution/attribution terms are not preserved.
- **Study notes:** Standard Apache-2.0; no project-specific exceptions.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/README.md`
- **Purpose:** High-level project overview and supported JOSE/JWE/JWS/JWT features.
- **Important symbols/config:** Algorithm support matrices; key type compatibility table; versioning notes (`v4` stable, `v5` planned).
- **Dependencies:** RFC 7515/7516/7518/7519, custom forked `encoding/json` behavior (case-sensitive member matching).
- **Integration role:** Primary reference for intended API/algorithm behavior.
- **Risks:** Potential drift between README claims and vendored snapshot behavior/CI metadata.
- **Study notes:** Explicitly calls out JSON parser behavior difference as interoperability/safety choice.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/SECURITY.md`
- **Purpose:** Vulnerability reporting policy.
- **Important config:** Supported versions `>= v3`; contact via Let’s Encrypt security channel.
- **Dependencies:** External security response process.
- **Integration role:** Defines upstream disclosure path for this vendored dependency.
- **Risks:** If consumers bypass upstream channel, coordinated fixes may be delayed.
- **Study notes:** Confirms v1/v2 are unsupported; useful for dependency risk posture.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/asymmetric.go`
- **Purpose:** Asymmetric crypto primitives for JWE key management and JWS signing/verification.
- **Important symbols/config:** `rsaEncrypterVerifier`, `rsaDecrypterSigner`, `ecEncrypterVerifier`, `ecDecrypterSigner`, `ed*` variants; `newRSARecipient/newECDHRecipient/new*Signer`; ECDH-ES key derivation and AES-KW wrapping.
- **Dependencies:** Go `crypto/{rsa,ecdsa,ed25519,aes,sha1,sha256}`; internal `cipher` package (`DeriveECDHES`, `KeyWrap/Unwrap`); `rawHeader`/JWK utilities.
- **Integration role:** Backend engine used by encrypter/signer abstractions (`crypter.go`, `signing.go`).
- **Risks:** Includes legacy `RSA1_5` and SHA-1 OAEP mode support; complex error handling (panic recovery for old RSA behavior); correctness depends on strict curve/signature size checks.
- **Study notes:** Uses constant-time-safe `DecryptPKCS1v15SessionKey` pattern with dummy CEK generation to reduce oracle leakage.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/crypter.go`
- **Purpose:** Public JWE encrypt/decrypt APIs and orchestration logic.
- **Important symbols/config:** `Encrypter` interface, `Recipient`, `EncrypterOptions`, `NewEncrypter`, `NewMultiEncrypter`, `EncryptWithAuthData`, `Decrypt`, `DecryptMulti`.
- **Dependencies:** Key-specific handlers (`makeJWERecipient`, `newDecrypter`), content ciphers from `symmetric.go`, header parsing/sanitization from `shared.go`.
- **Integration role:** Main glue layer between callers and low-level crypto primitives.
- **Risks:** Multi-recipient decryption tries recipients sequentially (expected but subtle); comments on decompression limits differ from `inflate()` implementation details; caller-supplied `ExtraHeaders` can influence protected header content.
- **Study notes:** Enforces `DIRECT`/`ECDH_ES` single-recipient constraints and merges per-recipient headers into protected header for compact-friendly single-recipient flows.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/doc.go`
- **Purpose:** Package-level GoDoc summary.
- **Important symbols/config:** Declares scope: JWE/JWS plus optional JWT subpackage.
- **Dependencies:** Documentation only.
- **Integration role:** Sets reader expectations for package capabilities.
- **Risks:** None directly.
- **Study notes:** Confirms support for compact + JSON serialization and multi-recipient use cases.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/encoding.go`
- **Purpose:** Shared encoding/compression helpers (JSON marshal safety, base64url helpers, DEFLATE).
- **Important symbols/config:** `mustSerializeJSON`, `stripWhitespace`, `compress/decompress`, `inflate` size guard, `byteBuffer` marshal/unmarshal, `base64JoinWithDots`.
- **Dependencies:** stdlib `compress/flate`, `encoding/base64`, internal `json` fork.
- **Integration role:** Core utility layer for JWS/JWE parse/serialize and compression handling.
- **Risks:** `mustSerializeJSON` intentionally panics on nil-pointer serialization (`"null"`); compression handling introduces decompression-bomb defense but must stay aligned with API docs/comments.
- **Study notes:** `byteBuffer` is the canonical JOSE base64url wrapper used across raw wire structs.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/jwe.go`
- **Purpose:** JWE parse/sanitize/serialize implementation for compact and JSON forms.
- **Important symbols/config:** `rawJSONWebEncryption`, `JSONWebEncryption`, `ParseEncrypted*`, `sanitized`, `validateAlgEnc`, `CompactSerialize`, `FullSerialize`.
- **Dependencies:** `rawHeader` sanitizer/validators, `byteBuffer` helpers, stdlib base64/string parsing.
- **Integration role:** Wire-format boundary for encrypted token handling before crypto operations in `crypter.go`.
- **Risks:** Security depends on caller-provided allowed algorithm lists; unprotected nonce checks are enforced but header-merging complexity is sensitive.
- **Study notes:** Preserves original protected header bytes to avoid reserialization drift in AAD computation.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/jwk.go`
- **Purpose:** JWK/JWKS parsing, validation, serialization, thumbprints, and key selection.
- **Important symbols/config:** `JSONWebKey`, `JSONWebKeySet`, `MarshalJSON/UnmarshalJSON`, `Thumbprint`, `Public`, `Valid`, `tryJWKS`, raw key converters for RSA/EC/Ed25519/oct.
- **Dependencies:** stdlib crypto/x509/url/base64/hex; internal `byteBuffer` and curve helpers.
- **Integration role:** Key interchange and lookup layer used by JWS/JWE verification/decryption flows.
- **Risks:** Complex parsing logic (cert-chain consistency, thumbprint format ambiguity handling, strict key-shape checks) is high-value attack surface; JWKS lookup returns first matching `kid` if duplicates exist.
- **Study notes:** Enforces public-key match between embedded key and leaf certificate (`x5c`) where provided.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/jws.go`
- **Purpose:** JWS parse/sanitize/serialize implementation, including detached payload support.
- **Important symbols/config:** `JSONWebSignature`, `Signature`, `ParseSigned*`, `ParseDetached`, `computeAuthData`, `ErrUnexpectedSignatureAlgorithm`, `CompactSerialize`, `FullSerialize`.
- **Dependencies:** Header sanitizer (`shared.go`), base64 helpers, JSON raw structs.
- **Integration role:** Wire-format boundary for signed objects; output consumed by verification logic in `signing.go`.
- **Risks:** Header handling in multi-signature JSON path is subtle and easy to regress; algorithm allowlist enforcement occurs at parse time and must be set correctly by caller.
- **Study notes:** Supports RFC7797-like `b64=false` signing semantics through protected header processing.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/opaque.go`
- **Purpose:** Extension interfaces for HSM/KMS-like opaque sign/verify/encrypt/decrypt backends.
- **Important symbols/config:** `OpaqueSigner`, `OpaqueVerifier`, `OpaqueKeyEncrypter`, `OpaqueKeyDecrypter`; adapter structs `opaque*`.
- **Dependencies:** Core signer/encrypter plumbing (`recipientSigInfo`, `recipientKeyInfo`, `rawHeader`).
- **Integration role:** Allows external key custody while reusing JOSE framing logic.
- **Risks:** `OpaqueKeyEncrypter` has unexported `encryptKey` method, intentionally restricting external implementations; integration errors can bypass expected algorithm constraints if interface contracts are misused.
- **Study notes:** `newOpaque*` constructors explicitly check algorithm support advertised by the opaque backend.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/shared.go`
- **Purpose:** Shared types/constants/errors and JOSE header parsing/merging utilities.
- **Important symbols/config:** Algorithm enums (`KeyAlgorithm`, `SignatureAlgorithm`, `ContentEncryption`), error vars, header keys, `rawHeader` getters/sanitizer, critical-header policy (`supportedCritical` only includes `b64`).
- **Dependencies:** `crypto/x509`, base64, internal `json`.
- **Integration role:** Foundational contract used by all JWE/JWS/JWK/sign/encrypt modules.
- **Risks:** Header merge precedence and permissive `ExtraHeaders` unmarshalling are central correctness/security points; unsupported `crit` handling can break compatibility if extensions are needed.
- **Study notes:** `Header.Certificates()` performs x509 path validation with caller-provided verify options.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/signing.go`
- **Purpose:** Public JWS signing and verification orchestration.
- **Important symbols/config:** `Signer`, `SigningKey`, `SignerOptions` (`WithCritical`, `WithBase64`, `EmbedJWK`), `NewSigner/NewMultiSigner`, `Verify/VerifyMulti/DetachedVerify*`.
- **Dependencies:** Asymmetric/symmetric verifier/signer backends, `tryJWKS`, header critical checks, auth-data construction from `jws.go`.
- **Integration role:** Main API entrypoint for producing and verifying JWS objects.
- **Risks:** Caller-controlled headers can alter protected fields; embedded JWKs are parsed but trust must come from caller policy; multi-signature verification returns first successful signature.
- **Study notes:** Properly enforces RFC critical-header rule (`crit` must be protected) during verification.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/symmetric.go`
- **Purpose:** Symmetric crypto support for JWE (content encryption + key wrap/PBES2) and JWS HMAC.
- **Important symbols/config:** `RandReader`, `defaultP2C=600000`, `newAESGCM/newAESCBC`, `symmetricKeyCipher.encryptKey/decryptKey`, `symmetricMac.hmac`, key generators.
- **Dependencies:** stdlib `crypto/{aes,cipher,hmac,pbkdf2,sha256,sha512,subtle}` and internal `cipher` primitives (AES-KW, CBC-HMAC).
- **Integration role:** Supplies both content ciphers and symmetric key management/signature primitives used by `crypter.go` and `signing.go`.
- **Risks:** PBES2 iteration cost can be CPU-heavy; explicit P2C upper bound mitigates attacker-driven DoS; key-size validation is critical for HMAC and wrapping correctness.
- **Study notes:** Uses constant-time MAC compare and separate CEK-wrapping modes (`dir`, AES-KW, AES-GCM-KW, PBES2).

