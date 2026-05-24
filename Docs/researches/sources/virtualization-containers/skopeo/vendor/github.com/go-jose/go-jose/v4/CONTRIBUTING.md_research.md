# Research: sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/CONTRIBUTING.md

Source group: `group-037300-3cd255f99f86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/.gitignore`
- **Purpose:** Ignore local artifacts from the `jose-util` helper CLI and its cram test error file.
- **Important symbols/config:** `jose-util/jose-util`, `jose-util.t.err`.
- **Dependencies/integration:** Affects only repo hygiene for this vendored module.
- **Risks/study notes:** If `jose-util` build output path changes, ignore rules may miss new artifacts.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/.golangci.yml`
- **Purpose:** Lint policy for go-jose.
- **Important symbols/config:** `enable-all: true` with selective disables (`gochecknoglobals`, `funlen`, etc.); `modules-download-mode: readonly`; complexity threshold `gocyclo.min-complexity: 35`; multiple `exclude-rules` for `json/`, tests, and specific warnings.
- **Dependencies:** `golangci-lint`, Go modules in readonly mode.
- **Integration role:** Defines code quality constraints upstream; useful when updating vendored code.
- **Risks/study notes:** Broad excludes can hide real issues in sensitive crypto code paths.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/.travis.yml`
- **Purpose:** Legacy CI pipeline definition.
- **Important symbols/config:** Tests per package, lint run, `jose-util` cram tests, coverage merge via `gocovmerge`, upload via `goveralls`.
- **Dependencies:** Travis CI, `golangci-lint` install script, Python `cram`, coveralls tools.
- **Integration role:** Historical signal of intended validation breadth.
- **Risks/study notes:** Uses old Go targets (`1.13/1.14/tip`), so current behavior may diverge from this CI config.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/CONTRIBUTING.md`
- **Purpose:** Minimal contributor guidance.
- **Important symbols/config:** Run `go test`, format with `go fmt`, recommended `golint` and `errcheck`.
- **Integration role:** Upstream process expectations for patches.
- **Risks/study notes:** Guidance is brief and may lag current lint/tooling policy.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/LICENSE`
- **Purpose:** Apache-2.0 license text.
- **Important symbols/config:** Patent grant, redistribution terms, NOTICE handling, warranty disclaimer.
- **Integration role:** Governs reuse of vendored dependency.
- **Risks/study notes:** Keep attribution/notice obligations intact when redistributing binaries/sources.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/README.md`
- **Purpose:** High-level project overview, supported JOSE/JWT standards, algorithms, key types, versioning.
- **Important symbols/config:** RFC references (7515/7516/7518/7519), note about case-sensitive forked `encoding/json`, v4 import path.
- **Dependencies:** Go crypto primitives + internal `json` fork behavior.
- **Integration role:** Primary compatibility map for consumers of this vendored package.
- **Risks/study notes:** Version/runtime requirements and algorithm support statements are key when upgrading vendor snapshots.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/SECURITY.md`
- **Purpose:** Vulnerability reporting process.
- **Important symbols/config:** Reports route to Let’s Encrypt security contact; support table says `>= v3` supported.
- **Integration role:** Upstream security disclosure path.
- **Risks/study notes:** For vendored code, local patch cadence may not match upstream support status.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/asymmetric.go`
- **Purpose:** Asymmetric crypto implementations for JWE key management and JWS signing/verification (RSA, ECDSA, Ed25519, ECDH-ES).
- **Important symbols/config:** `newRSARecipient`, `newRSASigner`, `newECDHRecipient`, `ecKeyGenerator.genKey`, `rsaDecrypterSigner.decrypt`, `ecDecrypterSigner.decryptKey`, `signPayload`/`verifyPayload` variants.
- **Dependencies:** `crypto/rsa`, `crypto/ecdsa`, `crypto/ed25519`, `aes`, `sha1/sha256`, internal `cipher` + `json`.
- **Integration role:** Core asymmetric engine invoked by higher-level encrypter/signer APIs.
- **Risks:** Security-sensitive branches (PKCS#1 v1.5 handling, OAEP hash choice, curve validation, ECDSA signature formatting). Legacy panic-recover path for old Go behavior still present.
- **Study notes:** ECDH-ES uses ephemeral public key (`epk`) headers; direct vs KW modes split is critical.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/crypter.go`
- **Purpose:** JWE construction/decryption orchestration (single and multi-recipient).
- **Important symbols/config:** `Encrypter` interface, `Recipient`, `EncrypterOptions`, `NewEncrypter`, `NewMultiEncrypter`, `EncryptWithAuthData`, `Decrypt`, `DecryptMulti`, `makeJWERecipient`, `newDecrypter`.
- **Dependencies:** Key handlers from asymmetric/symmetric/opaque code; header serialization via internal `json`.
- **Integration role:** Main entry point for JOSE encryption/decryption flows.
- **Risks:** Correct key type ↔ algorithm pairing is enforced but easy to misconfigure by callers; multi-recipient paths increase header/recipient complexity.
- **Study notes:** Handles protected/unprotected header merging, optional compression, and CEK generation strategy per algorithm (`dir`, `ECDH-ES`, wrapped modes).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/doc.go`
- **Purpose:** Package-level Go doc summary.
- **Important symbols/config:** Declares scope: JWE/JWS + optional JWT subpackage, compact and JSON serializations, multi-recipient support.
- **Integration role:** API discovery/documentation anchor.
- **Risks/study notes:** No runtime logic; keep as orientation only.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/encoding.go`
- **Purpose:** Shared encoding/compression utilities (base64url helpers, JSON serialization guardrails, DEFLATE).
- **Important symbols/config:** `mustSerializeJSON` (panics on top-level `null`), `stripWhitespace`, `deflate`/`inflate`, `byteBuffer`, `base64JoinWithDots`.
- **Dependencies:** `compress/flate`, `encoding/base64`, internal `json`.
- **Integration role:** Used by both JWE and JWS parsing/serialization/auth-data computation.
- **Risks:** `inflate` limit enforcement is security-relevant for decompression amplification defense; `mustSerializeJSON` panic behavior assumes trusted internal call sites.
- **Study notes:** `byteBuffer` centralizes JOSE base64url field handling.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/jwe.go`
- **Purpose:** JWE parse/sanitize/serialize layer for compact and JSON forms.
- **Important symbols/config:** `JSONWebEncryption`, `ParseEncrypted*`, `rawJSONWebEncryption.sanitized`, `validateAlgEnc`, `computeAuthData`, `CompactSerialize`, `FullSerialize`.
- **Dependencies:** `encoding/base64`, internal `json`, shared header utilities.
- **Integration role:** Translates wire format ↔ internal JWE structure with algorithm allowlist enforcement.
- **Risks:** Header-merging correctness and nonce placement checks are security-critical; recipients and `alg`/`enc` validation must remain strict.
- **Study notes:** Preserves original protected-header bytes for auth-data fidelity.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/jwk.go`
- **Purpose:** JWK/JWKS serialization, parsing, validation, thumbprint computation, and key conversion.
- **Important symbols/config:** `JSONWebKey`, `JSONWebKeySet`, `MarshalJSON`/`UnmarshalJSON`, `Thumbprint`, `Public`, `Valid`, `tryJWKS`, raw key conversion helpers (`rsa*`, `ec*`, `ed*`, `symmetric*`).
- **Dependencies:** `crypto/*`, `x509`, `url`, `encoding/base64`, internal `json`.
- **Integration role:** Key material interchange for JWS/JWE and header-embedded keys/certs.
- **Risks:** Complex parsing paths (x5c/x5t/x5u consistency, curve/size checks) are error-prone and security-sensitive.
- **Study notes:** JWKS resolution requires `kid`; otherwise decryption/verification via set intentionally fails (`ErrJWKSKidNotFound`).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/jws.go`
- **Purpose:** JWS parse/sanitize/serialize for compact, detached, and JSON serializations.
- **Important symbols/config:** `JSONWebSignature`, `Signature`, `ParseSigned*`, `ParseDetached`, `rawJSONWebSignature.sanitized`, `computeAuthData`, `ErrUnexpectedSignatureAlgorithm`, `CompactSerialize`/`DetachedCompactSerialize`/`FullSerialize`.
- **Dependencies:** `encoding/base64`, internal `json`, shared header handling.
- **Integration role:** Wire-level handling before cryptographic verification in `signing.go`.
- **Risks:** Protected vs unprotected header semantics are subtle; incorrect handling can weaken validation expectations.
- **Study notes:** Keeps original protected bytes to avoid lossy round-trip affecting signature input.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/opaque.go`
- **Purpose:** Extension interfaces for external/opaque key backends (HSM/KMS-like).
- **Important symbols/config:** `OpaqueSigner`, `OpaqueVerifier`, `OpaqueKeyEncrypter`, `OpaqueKeyDecrypter`, wrapper types and `newOpaque*` constructors.
- **Dependencies:** Internal signer/encrypter abstractions.
- **Integration role:** Allows plugging non-exported key operations into JWS/JWE flows.
- **Risks:** `OpaqueKeyEncrypter` includes an unexported method, so practical implementation is constrained outside package.
- **Study notes:** Algorithm capability negotiation (`Algs`) is enforced before use.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/shared.go`
- **Purpose:** Shared JOSE types/constants/errors/header parsing and validation helpers.
- **Important symbols/config:** Algorithm constants (`KeyAlgorithm`, `SignatureAlgorithm`, `ContentEncryption`), header keys, `rawHeader`/`Header`, critical-header checks, `curveName`, `curveSize`, `parseCertificateChain`.
- **Dependencies:** `x509`, `elliptic`, internal `json`.
- **Integration role:** Central contract layer used by all JWE/JWS/JWK logic.
- **Risks:** Header sanitization and merge semantics directly affect security boundaries (protected/unprotected behavior).
- **Study notes:** `supportedCritical` currently only includes `b64`; unsupported `crit` entries are rejected.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/signing.go`
- **Purpose:** High-level signing and verification orchestration for JWS.
- **Important symbols/config:** `Signer`, `SigningKey`, `SignerOptions` (`EmbedJWK`, nonce, critical/b64 helpers), `NewSigner`/`NewMultiSigner`, `Sign`, `Verify`, `VerifyMulti`, detached verify paths.
- **Dependencies:** Asymmetric/symmetric/opaque signer/verifier implementations; internal `json`.
- **Integration role:** Primary API surface for producing and validating signatures.
- **Risks:** Header option combinations (`b64`, `crit`, embedded JWK vs `kid`) materially affect interoperability and trust model.
- **Study notes:** Verification intentionally returns `ErrCryptoFailure` on signature mismatch to avoid leaking detail.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/symmetric.go`
- **Purpose:** Symmetric crypto primitives for JWE/JWS (AES-GCM, AES-CBC-HMAC, key wrap, PBES2, HMAC signing).
- **Important symbols/config:** `RandReader`, `defaultP2C=600000`, `symmetricKeyCipher`, `symmetricMac`, `aeadContentCipher`, `getContentCipher`, `encryptKey`/`decryptKey`, `hmac`.
- **Dependencies:** `crypto/aes/cipher/hmac/pbkdf2/rand/subtle`, internal `cipher` package.
- **Integration role:** Core symmetric backend for both content encryption and MAC-based signatures.
- **Risks:** PBES2 parameters are attacker-influenced on decrypt; code enforces `p2c <= 1,000,000` to cap DoS cost. Correct key-size checks are critical.
- **Study notes:** `DIRECT` mode bypasses CEK wrapping; CEK equals pre-shared key, so key length must match content cipher exactly.

