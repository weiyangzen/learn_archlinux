# Research: sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/decrypt.go

Source group: `group-027835-4b695eb86f47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/.gitignore`
- **Purpose:** Ignore Go build/test artifacts and local dev files for the vendored `pkcs7` module.
- **Important symbols/configuration:** Patterns for object/libs (`*.o`, `*.a`, `*.so`), Go test/prof outputs (`*.test`, `*.prof`, `coverage.out`), cgo temps, and `.envrc`.
- **Dependencies:** None (tooling metadata only).
- **Integration role:** Keeps upstream module clean; no runtime effect in Buildah.
- **Risks:** Minimal; stale patterns can miss newer tool outputs.
- **Study notes:** Confirms module is standard Go library with cgo/test workflows.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/LICENSE`
- **Purpose:** MIT license grant for the upstream `smallstep/pkcs7` code.
- **Important symbols/configuration:** Standard MIT permission + warranty disclaimer.
- **Dependencies:** Legal metadata only.
- **Integration role:** Governs redistribution/compliance for vendored dependency.
- **Risks:** Must preserve copyright/license text in redistributions.
- **Study notes:** Low-friction permissive license, compatible with most OSS/commercial use.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/Makefile`
- **Purpose:** Developer convenience targets for quality checks and tests.
- **Important symbols/configuration:** `all: vet staticcheck test`; `test` with coverage profile; `gettools` installs `staticcheck` and `golint`.
- **Dependencies:** Go toolchain, `staticcheck`, `golint`.
- **Integration role:** Upstream maintenance workflow, not used at Buildah runtime.
- **Risks:** `go get -u` in `gettools` is non-reproducible over time.
- **Study notes:** Indicates expected static-analysis baseline for upstream changes.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/README.md`
- **Purpose:** High-level usage for parsing/creating signed/enveloped PKCS#7 messages.
- **Important symbols/configuration:** Demonstrates `NewSignedData`, `AddSigner`, `Detach`, `Finish`, `Parse`, `Verify`.
- **Dependencies:** Go crypto/x509/rsa and this package.
- **Integration role:** Documentation for consumers integrating signing/verification.
- **Risks:** Sample appears slightly inconsistent (unqualified `NewSignedData`, return-type mismatch snippets); treat as conceptual not copy-paste safe.
- **Study notes:** Fork lineage: `mozilla-services/pkcs7` -> `fullsailor/pkcs7`.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/ber.go`
- **Purpose:** BER-to-DER normalization and ASN.1 object re-encoding used before PKCS#7 parse.
- **Important symbols/configuration:** `ber2der`, `readObject`, `asn1Primitive`, `asn1Structured`, `encodeLength`, indefinite-length handling (`0x80` + `0x00 0x00` terminator).
- **Dependencies:** `bytes`, `errors`; local debug stub `debugprint`.
- **Integration role:** Front-door parser hardening so `asn1.Unmarshal` gets DER-like input.
- **Risks:** Complex BER edge handling is attack surface; indefinite-length parsing/termination logic is subtle and should be fuzz-tested.
- **Study notes:** Supports constructed OCTET STRING and long-form lengths; rejects overly long/negative/leading-zero length encodings.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/decrypt.go`
- **Purpose:** Decrypt PKCS#7 `EnvelopedData` and `EncryptedData`.
- **Important symbols/configuration:** `PKCS7.Decrypt`, `DecryptUsingPSK`, `encryptedContentInfo.decrypt`, OAEP hash extraction (`getHashFuncForKeyEncryptionAlgorithm`), supported alg checks.
- **Dependencies:** Go crypto (`rsa`, `aes`, `des`, `cipher`, `x509`), ASN.1, OID constants from package.
- **Integration role:** Runtime decryption path for recipient-key and PSK modes.
- **Risks:** CBC modes are legacy and padding-sensitive; `unpad` lacks explicit `padlen` bounds check before slicing (possible panic on malformed plaintext); RSA-only key transport.
- **Study notes:** Supports RSA PKCS#1 v1.5 and RSA-OAEP key unwrap; supports AES-GCM with nonce/ICV parameter validation.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/encrypt.go`
- **Purpose:** Build PKCS#7 `EnvelopedData`/`EncryptedData` and encrypt content/CEK.
- **Important symbols/configuration:** Structs (`envelopedData`, `recipientInfo`, `encryptedContentInfo`), `Encrypt`, `EncryptUsingPSK`, `encryptKey`, global knobs `ContentEncryptionAlgorithm`, `KeyEncryptionAlgorithm`, `KeyEncryptionHash`.
- **Dependencies:** Go crypto (`aes`, `des`, `rsa`, `x509`), ASN.1/pkix.
- **Integration role:** Outbound message generation and recipient key wrapping.
- **Risks:** Global mutable algorithm settings are process-wide and race-prone in concurrent callers; default content cipher is DES-CBC (weak, legacy) unless overridden.
- **Study notes:** AES-GCM path uses explicit parameter sequence (`nonce`, `ICVLen`); OAEP parameters are encoded when selected.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/pkcs7.go`
- **Purpose:** Core types/constants/parser dispatch and shared helpers for PKCS#7 package.
- **Important symbols/configuration:** `PKCS7` struct, OID registry, `Parse`, `ErrUnsupportedContentType`, hash/OID mapping helpers, attribute sorting/marshalling helpers, legacy x509 parser toggle.
- **Dependencies:** Go crypto/x509/ASN.1; internal fallback parser `internal/legacy/x509`.
- **Integration role:** Central API entrypoint and shared protocol vocabulary for sign/encrypt/verify modules.
- **Risks:** Broad algorithm/OID compatibility matrix can drift; legacy parser fallback changes certificate acceptance behavior and should be explicitly controlled.
- **Study notes:** `Parse` always runs `ber2der` first; supports signed, enveloped, encrypted data content types.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/sign.go`
- **Purpose:** Construct PKCS#7 `SignedData`, add signers/certs, and finalize encoded payload.
- **Important symbols/configuration:** `SignedData`, `NewSignedData`, `AddSigner/AddSignerChain`, `SignWithoutAttr`, `Detach`, `Finish`, attribute handling, `verifyPartialChain`.
- **Dependencies:** Go crypto signers (`rsa/ecdsa/dsa via crypto.Signer`), x509, ASN.1, time.
- **Integration role:** Outbound signing path and certificate embedding.
- **Risks:** Default digest is SHA-1 unless caller changes via `SetDigestAlgorithm`; misuse can produce weak signatures for modern policy environments.
- **Study notes:** Handles DSA special-case signing; preserves issuer DN raw bytes to avoid RDN reordering issues.

## `sources/virtualization-containers/buildah/vendor/github.com/smallstep/pkcs7/verify.go`
- **Purpose:** Verify PKCS#7 signatures, digest attributes, signing-time validity, and optional trust chain.
- **Important symbols/configuration:** `Verify`, `VerifyWithChain`, `VerifyWithChainAtTime`, `verifySignature*`, `SigningTimeNotValidError`, `MessageDigestMismatchError`, `getSignatureAlgorithm`.
- **Dependencies:** Go `x509` verification APIs, ASN.1, constant-time compare.
- **Integration role:** Inbound authenticity/integrity checks for signed payloads.
- **Risks:** `Verify()` with nil truststore validates cryptographic signature but not signer trust; SHA-1/legacy alg support may pass where stricter policy is desired.
- **Study notes:** If authenticated attributes exist, verification is over DER-encoded attributes (CMS behavior), not raw content bytes directly.

