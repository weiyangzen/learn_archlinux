# Research: sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/decrypt.go

Source group: `group-037409-2c531a47dfe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/.gitignore`
- **Purpose:** Ignores Go build/test artifacts and local dev files for the vendored `pkcs7` module.
- **Important config:** Patterns for object/libs (`*.o`, `*.a`, `*.so`), Go test/build outputs (`*.test`, `*.prof`, `coverage.out`), cgo temps, and `.envrc`.
- **Dependencies:** None at runtime; only developer workflow hygiene.
- **Integration role:** Prevents noise in upstream module development; no effect on compiled behavior in `skopeo`.
- **Risks/study notes:** If vendored subtree is edited locally, these patterns can hide generated files that might still affect local debugging.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/LICENSE`
- **Purpose:** MIT license grant for the `smallstep/pkcs7` code.
- **Important symbols/config:** Standard MIT permission and warranty disclaimer text.
- **Dependencies:** Legal/compliance artifact.
- **Integration role:** Defines redistribution/usage terms for this vendored dependency in `skopeo`.
- **Risks/study notes:** Keep license text intact during vendoring/redistribution to satisfy attribution conditions.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/Makefile`
- **Purpose:** Upstream maintenance targets for static analysis and tests.
- **Important config/symbols:** `all` runs `vet`, `staticcheck`, `test`; `test` emits `coverage.out`; `gettools` installs `staticcheck` and `golint`.
- **Dependencies:** Go toolchain plus external tooling (`honnef.co/go/tools`, `golang.org/x/lint/golint`).
- **Integration role:** Developer CI/local quality workflow for this library.
- **Risks/study notes:** `go get -u` tool install style is older and may be brittle with modern module/tooling conventions.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/README.md`
- **Purpose:** High-level description and usage example for signing/verifying PKCS#7 content.
- **Important symbols/config:** `NewSignedData`, `AddSigner`, `Detach`, `Finish`, `Parse`, `Verify`.
- **Dependencies:** Go `crypto/x509`, RSA keys/certs, package APIs.
- **Integration role:** Documents core API flow and confirms fork lineage from `mozilla-services`/`fullsailor`.
- **Risks/study notes:** Example has small inconsistencies (`NewSignedData` call missing package qualifier inside sample); treat as conceptual, not copy-paste exact.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/ber.go`
- **Purpose:** BER-to-DER transcoding and ASN.1 object re-encoding for parser compatibility.
- **Important symbols/config:** `ber2der`, `readObject`, `encodeLength`, `asn1Primitive`, `asn1Structured`, indefinite-length handling via `isIndefiniteTermination`.
- **Dependencies:** `bytes`, `errors`; consumed by `Parse` in `pkcs7.go`.
- **Integration role:** Normalizes possibly BER-encoded inputs before `asn1.Unmarshal`, enabling broader PKCS#7 input acceptance.
- **Risks/study notes:**  
  - Recursion in `readObject` can be stress-sensitive on malicious deep nesting.  
  - `isIndefiniteTermination` checks for `0x00 0x00` prefix; correctness relies on current parse cursor discipline.  
  - Debug hooks are stubbed (`debugprint` no-op), so low built-in observability.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/decrypt.go`
- **Purpose:** Decrypt PKCS#7 enveloped/encrypted content (recipient-key and PSK modes).
- **Important symbols/config:** `PKCS7.Decrypt`, `DecryptUsingPSK`, `encryptedContentInfo.decrypt`, OAEP hash extraction (`getHashFuncForKeyEncryptionAlgorithm`), `unpad`.
- **Dependencies:** `crypto` primitives (RSA, AES, DES, CBC/GCM), ASN.1 structures from `encrypt.go`/`pkcs7.go`.
- **Integration role:** Runtime decryption path for parsed PKCS#7 objects.
- **Risks/study notes:**  
  - Algorithm support is limited by design (explicit errors for unsupported types).  
  - Global algorithm/OID assumptions must match counterpart encryptor metadata.  
  - CBC relies on PKCS#7 padding checks; malformed ciphertext handling paths are security-relevant.  
  - Typo in error text (`"decryptable data type"`) is confusing but non-functional.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/encrypt.go`
- **Purpose:** Build PKCS#7 `EnvelopedData` / `EncryptedData` with symmetric content encryption and recipient key wrapping.
- **Important symbols/config:**  
  - Globals: `ContentEncryptionAlgorithm`, `KeyEncryptionAlgorithm`, `KeyEncryptionHash`.  
  - Core APIs: `Encrypt`, `EncryptUsingPSK`.  
  - Helpers: `encryptDESCBC`, `encryptAESCBC`, `encryptAESGCM`, `encryptKey`, `pad`.
- **Dependencies:** Go crypto (`aes`, `des`, `rsa`, `rand`), X.509 certs, ASN.1 OIDs from `pkcs7.go`.
- **Integration role:** Producer side of PKCS#7 messages consumed by compatible recipients.
- **Risks/study notes:**  
  - **Global mutable package variables** can create race/config bleed across callers.  
  - Default content algorithm is DES-CBC (legacy/insecure by modern standards) unless caller overrides.  
  - PSK mode only supports subset of algorithms.  
  - OAEP parameter serialization must stay aligned with decrypt-side parser expectations.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/pkcs7.go`
- **Purpose:** Core types, OID constants, parser entrypoint, algorithm mapping, and certificate parser fallback controls.
- **Important symbols/config:** `PKCS7`, `Parse`, content-type OIDs, digest/signature/asymmetric/symmetric OIDs, `SetFallbackLegacyX509CertificateParserEnabled`.
- **Dependencies:** `encoding/asn1`, `crypto/x509`, internal `legacy/x509` fallback package.
- **Integration role:** Central glue that dispatches to signed/enveloped/encrypted parsing and shared OID logic used across sign/verify/encrypt/decrypt.
- **Risks/study notes:**  
  - Fallback parser toggle is global shared state (mutex-protected but process-wide behavior).  
  - Unsupported content types fail with `ErrUnsupportedContentType`.  
  - `Parse` relies on `ber2der`, so BER transcoder correctness impacts all entry paths.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/sign.go`
- **Purpose:** Construct and serialize PKCS#7 `SignedData`, including signer/cert chains and optional attributes.
- **Important symbols/config:** `SignedData`, `NewSignedData`, `AddSigner`, `AddSignerChain`, `SignWithoutAttr`, `Finish`, attribute helpers, `verifyPartialChain`.
- **Dependencies:** Digest/OID helpers from `pkcs7.go`, `crypto.Signer`/DSA special-case logic, ASN.1 marshaling.
- **Integration role:** Signing pipeline complement to `verify.go`; produces PKCS#7 signed payloads and detached signatures.
- **Risks/study notes:**  
  - Default digest starts at SHA-1 unless changed (`SetDigestAlgorithm`).  
  - Attribute handling is order-sensitive and uses DER sort rules via `ForMarshalling`.  
  - Chain verification in `AddSignerChain` validates linkage only, not trust roots (by design).

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/smallstep/pkcs7/verify.go`
- **Purpose:** Signature validation for parsed `SignedData`, optional cert-chain verification, and attribute decoding.
- **Important symbols/config:** `Verify`, `VerifyWithChain`, `VerifyWithChainAtTime`, `verifySignature*`, `SigningTimeNotValidError`, `MessageDigestMismatchError`, `getSignatureAlgorithm`.
- **Dependencies:** `crypto/x509` verification, signer/cert matching from shared types, ASN.1 attribute parsing.
- **Integration role:** Consumer-side trust and integrity validation for signed PKCS#7 messages.
- **Risks/study notes:**  
  - `Verify()` without truststore validates signature math but effectively disables trust-chain anchoring.  
  - Signing-time semantics differ between `VerifyWithChain` (uses attribute if present) and `VerifyWithChainAtTime` (forced provided time).  
  - Correct OID-to-`x509.SignatureAlgorithm` mapping is critical; unsupported combinations fail hard.

