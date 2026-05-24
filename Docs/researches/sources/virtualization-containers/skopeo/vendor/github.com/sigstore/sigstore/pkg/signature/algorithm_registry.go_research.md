# Research: sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/algorithm_registry.go

Source group: `group-037405-e99c4a8fcee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/algorithm_registry.go`
- **Purpose:** Central registry mapping Sigstore `v1.PublicKeyDetails` to concrete key type, hash, extra key constraints, and CLI flag string.
- **Important symbols/configuration:** `AlgorithmDetails`, `supportedAlgorithms`, `AlgorithmRegistryConfig`, `GetDefaultPublicKeyDetails`, `Format/ParseSignatureAlgorithmFlag`, `GetOptsFromAlgorithmDetails` consumers.
- **Dependencies:** Go `crypto` key types (`rsa`, `ecdsa`, `ed25519`), curves from `elliptic`, protobuf enums from `github.com/sigstore/protobuf-specs/.../common/v1`.
- **Integration role:** Drives algorithm selection/validation across `LoadDefaultSigner`, `LoadDefaultVerifier`, and service-level algorithm allowlists.
- **Risks:** Uses linear scans for lookups; `GetECDSACurve` returns `*elliptic.Curve` (pointer-to-interface, unusual); key/curve equality checks are strict object equality; error messages use `%T` on enum-like fields (type, not value).
- **Study notes:** This is the policy anchor for “which key+hash combos are recognized.” Read first when debugging algorithm mismatch errors.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/doc.go`
- **Purpose:** Package doc stub.
- **Important symbols/configuration:** `package signature` comment only.
- **Dependencies:** None.
- **Integration role:** Provides package-level documentation for tooling/godoc.
- **Risks:** None.
- **Study notes:** Skip for behavior; useful only as entrypoint description.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/ecdsa.go`
- **Purpose:** ECDSA signer/verifier implementations plus combined signer-verifier constructors.
- **Important symbols/configuration:** `ECDSASigner`, `ECDSAVerifier`, `ECDSASignerVerifier`; hash allowlists `ecdsaSupportedHashFuncs` and `ecdsaSupportedVerifyHashFuncs`; supports ASN.1 and IEEE P1363 signatures.
- **Dependencies:** `crypto/ecdsa`, `elliptic`, `asn1`, `math/big`, package digest helpers in `message.go`, option adapters in `options` package.
- **Integration role:** Selected by generic loaders in `signer.go`, `verifier.go`, `signerverifier.go` for ECDSA keys.
- **Risks:** Verification permits SHA1 (legacy compatibility); dual signature-format parsing can mask upstream encoding inconsistency; curve/public key validity checks are partial (on-curve check only).
- **Study notes:** `SignMessage` option precedence is key: digest override > signer opts hash > default hash.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/ed25519.go`
- **Purpose:** Pure Ed25519 signer/verifier and constructors.
- **Important symbols/configuration:** `ED25519Signer`, `ED25519Verifier`, `ED25519SignerVerifier`; `ed25519SupportedHashFuncs = [Hash(0)]` (raw message mode).
- **Dependencies:** `crypto/ed25519`, digest helpers (`ComputeDigestForSigning/Verifying`) used in “no-hash” mode.
- **Integration role:** Default Ed25519 path when `LoadOption` does not request prehash (`ED25519ph`).
- **Risks:** Verifier validates key non-nil but not explicit length; digest options are intentionally ignored/limited, so callers expecting generic hash override behavior may be surprised.
- **Study notes:** This path signs/verifies message bytes directly, unlike `ed25519ph.go` which requires SHA-512 prehash semantics.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/ed25519ph.go`
- **Purpose:** Ed25519ph (pre-hashed Ed25519) signer/verifier implementation and constructors.
- **Important symbols/configuration:** `ED25519phSigner`, `ED25519phVerifier`, `ed25519phSupportedHashFuncs = [SHA512]`, `ToED25519SignerVerifier` conversion helper.
- **Dependencies:** `crypto/ed25519` with `VerifyWithOptions(..., Hash: SHA512)`, digest helpers, option helper `options.WithDigest`.
- **Integration role:** Activated by `LoadOption` (`ApplyED25519ph`) and algorithm registry entries (`PKIX_ED25519_PH`).
- **Risks:** Different semantics from pure Ed25519 can cause interop failures if caller/service expects non-prehashed mode; signer loader doesn’t enforce private key length explicitly.
- **Study notes:** Important for Fulcio/cosign interoperability decisions; helper explicitly supports downgrade to pure Ed25519 signer/verifier.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/message.go`
- **Purpose:** Shared digest computation and random-source selection logic for signing/verifying flows.
- **Important symbols/configuration:** `ComputeDigestForSigning`, `ComputeDigestForVerifying`, `hashMessage`, `isSupportedAlg`, `selectRandFromOpts`.
- **Dependencies:** `crypto.Hash`, `crypto.SignerOpts`, `io`, `slices.Contains`.
- **Integration role:** Core utility layer used by RSA/ECDSA/Ed25519 implementations for consistent option precedence and validation.
- **Risks:** Accepts caller-supplied digest if length matches, so misuse can bypass expected message hashing; nil `rawMessage` errors if no digest supplied.
- **Study notes:** Signing and verifying digest paths are intentionally near-identical; review here when tracing option precedence bugs.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/options.go`
- **Purpose:** Defines option interfaces shared across loaders, signing, verification, key retrieval, and RPC-backed implementations.
- **Important symbols/configuration:** `RPCOption`, `MessageOption`, `SignOption`, `VerifyOption`, `LoadOption`, `PublicKeyOption`.
- **Dependencies:** `context`, `crypto`, `rsa`, `io`, and concrete option types in subpackage `signature/options`.
- **Integration role:** Contract layer enabling pluggable behaviors without hard dependency on specific option structs.
- **Risks:** Interface-heavy design can hide no-op options and make behavior discovery harder without tracing implementations in `pkg/signature/options`.
- **Study notes:** Read alongside concrete option constructors to understand real runtime effects.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/publickey.go`
- **Purpose:** Minimal abstraction for any type that can expose a public key.
- **Important symbols/configuration:** `PublicKeyProvider` interface.
- **Dependencies:** `crypto.PublicKey`.
- **Integration role:** Embedded by `Signer` and `Verifier` interfaces; unifies local and potentially remote-backed implementations.
- **Risks:** None significant.
- **Study notes:** This is the small common denominator used throughout type composition.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/rsapkcs1v15.go`
- **Purpose:** RSA PKCS#1 v1.5 signer/verifier implementation and constructors.
- **Important symbols/configuration:** `RSAPKCS1v15Signer`, `RSAPKCS1v15Verifier`, combined `RSAPKCS1v15SignerVerifier`; uses `rsaSupportedHashFuncs`/`rsaSupportedVerifyHashFuncs` declared in `rsapss.go`.
- **Dependencies:** `crypto/rsa`, digest helpers, option adapters.
- **Integration role:** Default RSA path in generic loaders unless PSS options are requested.
- **Risks:** PKCS#1 v1.5 is older than PSS and easier to misconfigure in mixed ecosystems; verify path allows SHA1 via shared verify allowlist.
- **Study notes:** Keep in mind cross-file dependency on RSA hash allowlists in `rsapss.go`.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/rsapss.go`
- **Purpose:** RSA-PSS signer/verifier implementation and constructors.
- **Important symbols/configuration:** `RSAPSSSigner`, `RSAPSSVerifier`, combined `RSAPSSSignerVerifier`; `rsaSupportedHashFuncs` and `rsaSupportedVerifyHashFuncs`; default salt length auto.
- **Dependencies:** `crypto/rsa`, digest helpers, option adapters.
- **Integration role:** Alternate RSA path chosen when `LoadOption` includes non-nil PSS options.
- **Risks:** Mutable `*rsa.PSSOptions` passed through loaders may be shared/reused unexpectedly; SHA1 allowed in verification for legacy signatures.
- **Study notes:** `SignMessage` sets `pssOpts.Hash = hf`; verify path notes `rsa.VerifyPSS` ignores `pssOpts.Hash`.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/signer.go`
- **Purpose:** Generic signer abstractions and factory loaders from key objects/PEM files.
- **Important symbols/configuration:** `Signer` interface, `SignerOpts`, `LoadSigner*`, `LoadDefaultSigner`, `LoadSignerFromAlgorithmDetails`.
- **Dependencies:** key parsers in `cryptoutils`, load options in `signature/options`, algorithm registry helpers.
- **Integration role:** Main entrypoint for selecting concrete signer implementation by key type + options.
- **Risks:** Default RSA route is PKCS1v1.5 unless caller explicitly requests PSS; PEM file loading relies on external passphrase callback behavior.
- **Study notes:** `LoadDefaultSigner` uses algorithm registry to choose key-type-specific defaults rather than only static SHA256 defaults.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/signerverifier.go`
- **Purpose:** Combined signer+verifier abstraction and loaders from key objects/PEM files.
- **Important symbols/configuration:** `SignerVerifier` interface and `LoadSignerVerifier*` family; default/algorithm-details variants.
- **Dependencies:** same key parsing and option plumbing as `signer.go` + `verifier.go`.
- **Integration role:** Convenience API for workflows that need both signing and immediate verification with one keypair.
- **Risks:** Same default-selection caveat as signer/verifier loaders (RSA defaults to PKCS1 unless PSS opt present).
- **Study notes:** Mirrors `signer.go` logic closely; useful to diff with `verifier.go` for parity checks.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/util.go`
- **Purpose:** Higher-level helpers for signing/verifying container image payloads and for deriving load options from algorithm details.
- **Important symbols/configuration:** `SignImage`, `VerifyImageSignature`, `GetOptsFromAlgorithmDetails`.
- **Dependencies:** `go-containerregistry/pkg/name` for digest type, `signature/payload` (`Cosign` struct), JSON marshal/unmarshal, options package.
- **Integration role:** Bridge between low-level signature primitives and cosign-style image signature payload workflows.
- **Risks:** `VerifyImageSignature` requires `SignerVerifier` (not just `Verifier`), which is stricter than necessary; JSON canonicalization assumptions matter if external systems reserialize payload.
- **Study notes:** `GetOptsFromAlgorithmDetails` force-sets hash from registry and only preserves ED25519ph/PSS-related caller opts.

### `sources/virtualization-containers/skopeo/vendor/github.com/sigstore/sigstore/pkg/signature/verifier.go`
- **Purpose:** Generic verifier abstraction and factory loaders from keys/PEM, including legacy unsafe loader.
- **Important symbols/configuration:** `Verifier` interface, `LoadVerifier*`, `LoadUnsafeVerifier`, `LoadDefaultVerifier`, `LoadVerifierFromAlgorithmDetails`.
- **Dependencies:** `cryptoutils` public key parsing, options plumbing, algorithm registry defaults.
- **Integration role:** Main verification entrypoint for algorithm auto-selection and policy-constrained loading.
- **Risks:** `LoadUnsafeVerifier` intentionally enables SHA1 for RSA/ECDSA and should be treated as legacy/compatibility only; default RSA path is PKCS1 unless PSS opted in.
- **Study notes:** If verification unexpectedly accepts SHA1, check whether caller is using `LoadUnsafeVerifier` or the broader verify hash allowlists.

