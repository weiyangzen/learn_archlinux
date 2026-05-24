# Research: sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/verify_test_dsa.go

Source group: `group-033284-a2ec11422635`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/.gitignore`
- **Purpose:** Excludes Go build/test artifacts from the vendored `pkcs7` repo.
- **Important config:** Ignores object/libs (`*.o`, `*.a`, `*.so`), Go test/build outputs (`*.test`, `*.prof`, `*.exe`), cgo temporaries, and legacy architecture outputs (`*.[568vq]`, `[568vq].out`).
- **Dependencies:** Assumes Go toolchain/cgo naming conventions.
- **Integration role:** Hygiene only; no runtime behavior impact.
- **Risks:** Pattern set is old-style Go-centric; may miss newer tool artifacts.
- **Study notes:** Confirms this subtree was maintained as an independent Go module before vendoring.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/LICENSE`
- **Purpose:** MIT license grant for the vendored package.
- **Important config/symbols:** Copyright holder `Andrew Smith` (2015), broad reuse rights, warranty disclaimer.
- **Dependencies:** Legal dependency for redistribution.
- **Integration role:** Permits Moby to vendor/redistribute with attribution.
- **Risks:** Compliance risk if notice is removed from distributions.
- **Study notes:** Standard MIT; low legal friction.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/Makefile`
- **Purpose:** Developer workflow shortcuts (`vet`, `staticcheck`, `test`, coverage).
- **Important config:** `GODEBUG=x509sha1=1` in tests enables SHA-1 behavior needed for legacy PKCS7 fixtures.
- **Dependencies:** `go`, `go vet`, `staticcheck`, `golint`.
- **Integration role:** Upstream quality gate; not used at runtime in Moby.
- **Risks:** `go get -u` tool install is non-reproducible and outdated for modern module workflows.
- **Study notes:** SHA-1 toggle is a strong signal this package targets legacy interoperability.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/README.md`
- **Purpose:** Describes package capability: parse/create PKCS#7 signed/enveloped messages.
- **Important symbols:** Example path is `NewSignedData` → `AddSigner` → `Detach` → `Finish` → `Parse` → `Verify`.
- **Dependencies:** Go crypto/x509/rsa + package APIs.
- **Integration role:** Operational usage guidance for callers.
- **Risks:** Example import path (`go.mozilla.org/pkcs7`) reflects fork lineage and may differ from vendored module path.
- **Study notes:** Emphasizes detached signatures and post-parse `p7.Content` reattachment workflow.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/ber.go`
- **Purpose:** BER-to-DER normalization and low-level ASN.1 object parsing/encoding.
- **Important symbols/config:** `ber2der`, `readObject`, `encodeLength`, `isIndefiniteTermination`, `asn1Primitive`, `asn1Structured`.
- **Dependencies:** `bytes`, `errors`; consumed by `Parse` in `pkcs7.go`.
- **Integration role:** Defensive parser layer allowing BER inputs before standard `encoding/asn1` unmarshal.
- **Risks:** Complex offset/length handling is security-sensitive; malformed BER could stress recursion/pathological inputs. `isIndefiniteTermination` checks prefix `0x00 0x00` only at current offset.
- **Study notes:** Contains explicit guards for overlong/negative/leading-zero lengths and indefinite-form constraints.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/decrypt.go`
- **Purpose:** Decrypts `EnvelopedData` (cert/private key) and `EncryptedData` (PSK) payloads.
- **Important symbols/config:** `PKCS7.Decrypt`, `DecryptUsingPSK`, `encryptedContentInfo.decrypt`, `ErrUnsupportedAlgorithm`, `unpad`.
- **Dependencies:** `crypto/rsa`, `aes`, `des`, `cipher`, `x509`, ASN.1 parsing.
- **Integration role:** Runtime decryption endpoint after `Parse`.
- **Risks:**  
  - Supports legacy DES/3DES/CBC alongside GCM.  
  - RSA key unwrap is PKCS#1 v1.5 (`rsa.DecryptPKCS1v15`), not OAEP.  
  - `unpad` does not validate `padlen` bounds before slicing, so malformed plaintext can panic.  
  - Error string for `ErrNotEncryptedContent` is semantically confusing.
- **Study notes:** Handles compound OCTET STRING ciphertext assembly; validates GCM nonce/tag-length parameters.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/encrypt.go`
- **Purpose:** Builds PKCS#7 encrypted payloads (`EnvelopedData` and PSK `EncryptedData`).
- **Important symbols/config:**  
  - Global `ContentEncryptionAlgorithm` selector (default `DES-CBC`).  
  - `Encrypt`, `EncryptUsingPSK`, `encryptDESCBC`, `encryptAESCBC`, `encryptAESGCM`, `encryptKey`.
- **Dependencies:** `crypto/rand`, `rsa`, `x509`, `aes/des/cipher`, ASN.1/PKIX structs.
- **Integration role:** Outbound message generation path.
- **Risks:**  
  - Global mutable algorithm setting is process-wide and not concurrency-safe for mixed callers.  
  - Default DES is weak unless caller overrides.  
  - `encryptKey` does type assertion `recipient.PublicKey.(*rsa.PublicKey)` without type-check guard; non-RSA cert can panic.
- **Study notes:** RSA key transport is PKCS#1 v1.5; PSK mode intentionally restricts algorithms (DES and AES-GCM path in switch).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/pkcs7.go`
- **Purpose:** Core types/OIDs plus top-level `Parse` dispatch for Signed/Enveloped/Encrypted data.
- **Important symbols/config:** `PKCS7` struct, OID constants, `Parse`, `getHashForOID`, `GetDigestOIDForSignatureAlgorithm`, attribute sorting helpers.
- **Dependencies:** Go `crypto` primitives, `encoding/asn1`, `x509/pkix`, BER transcoder in `ber.go`.
- **Integration role:** Central entrypoint and shared protocol constants for all sign/verify/encrypt/decrypt modules.
- **Risks:** SHA-1 is still mapped/supported for compatibility; unsupported OID paths return generic unsupported errors.
- **Study notes:** Attribute marshalling intentionally DER-sorts encoded attributes for canonical signed-attribute behavior.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/sign.go`
- **Purpose:** Constructs PKCS#7 SignedData, signer infos, attributes, and certificate bundles.
- **Important symbols/config:** `SignedData`, `NewSignedData`, `AddSignerChain`, `SignWithoutAttr`, `Finish`, `Detach`, `SetDigestAlgorithm`, `SetEncryptionAlgorithm`.
- **Dependencies:** `crypto.Signer` ecosystem (`rsa/ecdsa/ed25519`), DSA special-case, ASN.1/PKIX.
- **Integration role:** Outbound signing path and certificate packaging utility (`DegenerateCertificate`).
- **Risks:**  
  - Default digest in `NewSignedData` is SHA-1 (legacy).  
  - `time.Now().UTC()` auto-inserts signing time; reproducibility varies.  
  - DSA compatibility retained for legacy but weaker modern posture.
- **Study notes:** Supports both CMS-style authenticated attributes and legacy “no attrs” mode for old Android APK compatibility.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/verify.go`
- **Purpose:** Signature and optional certificate-chain verification for signed PKCS#7.
- **Important symbols/config:** `Verify`, `VerifyWithChain`, `VerifyWithChainAtTime`, `VerifyWithOpts`, `verifySignature`, `getSignatureAlgorithm`, `MessageDigestMismatchError`.
- **Dependencies:** `x509` verification APIs, signer/cert matching helpers, attribute unmarshal.
- **Integration role:** Runtime authenticity/integrity validation path.
- **Risks:**  
  - `Verify()` with nil truststore validates cryptographic signature but does not enforce trust roots.  
  - Uses `asn1.Unmarshal` in `parseSignedData` without checking returned error in one spot (`asn1.Unmarshal(data, &sd)`), which may mask malformed input.
- **Study notes:** If signing-time attribute exists, chain validation time is pinned to signing time (unless explicit `VerifyWithChainAtTime`).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/digitorus/pkcs7/verify_test_dsa.go`
- **Purpose:** Legacy DSA verification coverage and OpenSSL interoperability tests.
- **Important symbols/config:** Build tags `go1.11`..`go1.15`, fixtures (`EC2IdentityDocumentFixture`), `TestVerifyEC2`, `TestDSASignWithOpenSSLAndVerify`.
- **Dependencies:** External `openssl` binary at test runtime; PEM/DER parsing; DSA keys/certs in-file.
- **Integration role:** Confirms real-world DSA-signed PKCS7 compatibility and signer verification behavior.
- **Risks:**  
  - Skipped on newer Go versions due to restrictive build tags.  
  - Uses deprecated `ioutil` and temp-file cleanup patterns.  
  - Test success depends on local OpenSSL availability.
- **Study notes:** Demonstrates expected parse/verify flow for PKCS7 PEM blocks and cert extraction from mixed PEM fixtures.

