# Research: sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/encrypt.go

Source group: `group-028975-3a559aea6a46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/.gitignore`
- **Purpose:** Excludes Go build artifacts, test binaries/profiles, cgo-generated files, and local dev files from version control.
- **Important config:** Patterns cover object/libs (`*.o`, `*.a`, `*.so`), Go test outputs (`*.test`, `*.prof`, `coverage.out`), cgo temp outputs, and local env (`.envrc`).
- **Dependencies:** Implicitly tied to Go toolchain output conventions.
- **Integration role:** Keeps vendored module clean/reproducible when edited upstream or locally.
- **Risks:** No direct runtime risk; only repo hygiene impact.
- **Study notes:** Useful for understanding expected local workflows (`go test`, coverage, lint tooling).

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/LICENSE`
- **Purpose:** MIT license grant and disclaimer for the vendored `smallstep/pkcs7` code.
- **Important config/symbols:** Standard MIT terms; requires preserving copyright and permission notice.
- **Dependencies:** Legal dependency for redistribution/compliance.
- **Integration role:** Enables containerd vendor redistribution under permissive terms.
- **Risks:** Compliance risk if notice is removed in downstream packaging.
- **Study notes:** No code behavior impact; track in SBOM/license reporting.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/Makefile`
- **Purpose:** Defines upstream developer tasks (`vet`, `staticcheck`, `test`, coverage view, tool install).
- **Important config:** `all` target chains `vet staticcheck test`; tests run with `-covermode=count`.
- **Dependencies:** `go`, `staticcheck`, `golint`, and network access for `go get -u` tool bootstrap.
- **Integration role:** Documents intended quality gates for this module.
- **Risks:** `go get -u` is non-reproducible over time; `golint` is legacy/deprecated in modern Go workflows.
- **Study notes:** Useful baseline when reproducing upstream checks during vendor updates.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/README.md`
- **Purpose:** High-level module description and example for signed+detached PKCS#7 flow.
- **Important symbols/config:** Shows `NewSignedData`, `AddSigner`, `Detach`, `Finish`, `Parse`, and `Verify` lifecycle.
- **Dependencies:** Go crypto/x509/rsa and this package API.
- **Integration role:** Primary usage contract for consuming code in vendor tree.
- **Risks:** Example has small inconsistencies (e.g., unqualified `NewSignedData` call) and should be treated conceptually, not copy-paste authoritative.
- **Study notes:** Confirms package scope: signed and enveloped PKCS#7 parsing/creation.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/ber.go`
- **Purpose:** BER-to-DER transcoding and low-level ASN.1 object parsing/encoding helpers.
- **Important symbols/config:** `ber2der`, `readObject`, `encodeLength`, `asn1Primitive`, `asn1Structured`, indefinite-length handling via `isIndefiniteTermination`.
- **Dependencies:** `bytes`, `errors`; consumed by `Parse` in `pkcs7.go`.
- **Integration role:** Normalizes BER inputs so Go ASN.1 DER unmarshal paths can parse more real-world PKCS#7 payloads.
- **Risks:** Parser correctness/security surface (offset math, indefinite-length/object recursion); limited diagnostics due to disabled `debugprint`.
- **Study notes:** Good fuzz target; review edge cases around large/indefinite lengths and malformed tags.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/decrypt.go`
- **Purpose:** Decrypts PKCS#7 enveloped/encrypted content using recipient private key or PSK.
- **Important symbols/config:** `PKCS7.Decrypt`, `DecryptUsingPSK`, `encryptedContentInfo.decrypt`, OAEP parameter parsing (`getHashFuncForKeyEncryptionAlgorithm`), `unpad`, algorithm support errors.
- **Dependencies:** `crypto` stack (`rsa`, `aes`, `des`, `cipher`, `x509`, ASN.1).
- **Integration role:** Runtime decryption counterpart to `encrypt.go`; supports RSA key transport + symmetric content ciphers.
- **Risks:**  
  - `unpad` lacks explicit `padlen` bounds checks (`padlen==0` or `padlen>len(data)` can misbehave/panic).  
  - DES/3DES/CBC support remains for compatibility but is weak/legacy cryptography.  
  - Cipher support mismatch with message text can mislead operators.
- **Study notes:** Prioritize hardening padding validation and narrowing allowed algorithms in security-sensitive deployments.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/encrypt.go`
- **Purpose:** Creates PKCS#7 EnvelopedData or EncryptedData structures and encrypts content/keys.
- **Important symbols/config:**  
  - Data models: `envelopedData`, `recipientInfo`, `encryptedContentInfo`.  
  - Global knobs: `ContentEncryptionAlgorithm`, `KeyEncryptionAlgorithm`, `KeyEncryptionHash`.  
  - Entrypoints: `Encrypt`, `EncryptUsingPSK`.  
  - Helpers: `encryptAESCBC`, `encryptAESGCM`, `encryptDESCBC`, `encryptKey`.
- **Dependencies:** Go crypto primitives, ASN.1, x509 cert public keys.
- **Integration role:** Produces PKCS#7 payloads consumed by `Parse` + `Decrypt` and external PKCS#7 tooling.
- **Risks:**  
  - Default `ContentEncryptionAlgorithm` is DES-CBC (legacy/insecure default).  
  - Package-global mutable algorithm settings can cause race/config bleed across goroutines.  
  - `EncryptUsingPSK` only supports DES and AES-GCM (not AES-CBC), which can surprise callers.
- **Study notes:** Strong candidate for API redesign toward per-call options instead of globals.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/pkcs7.go`
- **Purpose:** Core package definitions, OIDs, parser entrypoint, hash/OID mapping, and cert parsing behavior.
- **Important symbols/config:** `PKCS7` struct, OID constants, `Parse`, `ErrUnsupportedContentType`, legacy parser toggle `SetFallbackLegacyX509CertificateParserEnabled`.
- **Dependencies:** `encoding/asn1`, `crypto/x509`, and internal `legacy/x509` fallback parser.
- **Integration role:** Central hub coordinating BER normalization, content-type dispatch, and shared algorithm/cert utilities.
- **Risks:**  
  - Legacy parser toggle is global process state; behavior can differ by caller order/concurrency.  
  - `getHashForOID` maps raw RSA OID to SHA1, which is compatibility-driven but cryptographically dated.
- **Study notes:** Understand this file first; it defines type/algorithm vocabulary used by all other module files.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/sign.go`
- **Purpose:** Constructs SignedData payloads, signer infos, attributes, and certificate bundles.
- **Important symbols/config:** `SignedData`, `NewSignedData`, `AddSignerChain`, `SignWithoutAttr`, `Finish`, attribute handling (`attributes.ForMarshalling`), chain check (`verifyPartialChain`).
- **Dependencies:** `crypto.Signer`, DSA special casing, ASN.1 marshaling, x509 cert structures.
- **Integration role:** Primary signing API used by callers generating PKCS#7 signatures/certificate-only bundles.
- **Risks:**  
  - Default digest starts at SHA1 unless caller overrides.  
  - Includes legacy compatibility path (`SignWithoutAttr`) that weakens signed-attribute protections.  
  - Caller can inject extra signed/unsigned attributes; misuse may reduce interoperability.
- **Study notes:** Attribute sorting/DER canonicalization is critical for signature validity; keep this behavior stable.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/smallstep/pkcs7/verify.go`
- **Purpose:** Verifies PKCS#7 signatures, optional cert chain trust, and signed-attribute digest/signing-time checks.
- **Important symbols/config:** `Verify`, `VerifyWithChain`, `VerifyWithChainAtTime`, `verifySignature`, `MessageDigestMismatchError`, `SigningTimeNotValidError`, `getSignatureAlgorithm`.
- **Dependencies:** `crypto/x509` verification APIs, ASN.1 attribute parsing, constant-time digest compare.
- **Integration role:** Runtime validation endpoint for signed PKCS#7 produced internally or received externally.
- **Risks:**  
  - `Verify()` intentionally skips trust validation when `truststore=nil`; easy to misuse as “signature-only” check.  
  - `parseSignedData` calls `asn1.Unmarshal(data, &sd)` without checking returned error (possible malformed input handling gap).  
  - Broad algorithm support includes legacy SHA1/DSA/RSA modes for compatibility.
- **Study notes:** Callers should prefer `VerifyWithChain`/`VerifyWithChainAtTime` with explicit trust roots and policy constraints.

