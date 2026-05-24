# Research: sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/algorithm_registry.go

Source group: `group-027831-732fa547e9f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/algorithm_registry.go`
- **Purpose:** Central registry mapping Sigstore `v1.PublicKeyDetails` enums to concrete key type, hash, and CLI flag metadata; also resolves defaults from runtime keys.
- **Important symbols/configuration:** `AlgorithmDetails`, `supportedAlgorithms`, `AlgorithmRegistryConfig`, `GetAlgorithmDetails`, `FormatSignatureAlgorithmFlag`/`ParseSignatureAlgorithmFlag`, `GetDefaultPublicKeyDetails`, `GetDefaultAlgorithmDetails`.
- **Dependencies:** Go `crypto` key types (`rsa`, `ecdsa`, `ed25519`), `elliptic` curves, Sigstore protobuf `common/v1`.
- **Integration role:** Shared policy/normalization layer used by signer/verifier loaders to choose compatible algorithm+hash settings and enforce permitted algorithm subsets.
- **Risks:** Linear scans over `supportedAlgorithms`; type-assertion usage in `extraKeyParams`; potential confusion from `GetECDSACurve` returning `*elliptic.Curve` (pointer to interface); strict key-size/curve matching may reject unusual-but-valid keys.
- **Study notes:** Key ambiguity resolution is option-driven (`RSAPSS`, `ED25519ph`), and hash option is intentionally ignored in default-detail resolution.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/doc.go`
- **Purpose:** Package-level documentation anchor for `signature`.
- **Important symbols/configuration:** Only package comment.
- **Dependencies:** None beyond package declaration.
- **Integration role:** Enables Go doc output and package summary.
- **Risks:** None.
- **Study notes:** No behavior here.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/ecdsa.go`
- **Purpose:** ECDSA signer/verifier implementations plus combined `SignerVerifier` constructors.
- **Important symbols/configuration:** `ECDSASigner`, `ECDSAVerifier`, `ECDSASignerVerifier`; `ecdsaSupportedHashFuncs`; `ecdsaSupportedVerifyHashFuncs` (includes SHA1 for verify-only compatibility); `SignMessage`/`VerifySignature`.
- **Dependencies:** Go `crypto/ecdsa`, `elliptic`, ASN.1 parsing, shared digest helpers from `message.go`, option adapters in `options` subpackage.
- **Integration role:** Concrete backend selected by generic loaders in `signer.go`/`verifier.go`/`signerverifier.go`.
- **Risks:** Verify path accepts both ASN.1 and IEEE P1363 encodings (good interoperability, larger parsing surface); SHA1 verify support is legacy-compat and weak; curve-point check prevents panic on malformed keys.
- **Study notes:** `Sign` wraps `SignMessage` via `WithDigest`/`WithCryptoSignerOpts`, so caller-provided digest/hash consistency is enforced by helper logic.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/ed25519.go`
- **Purpose:** Pure Ed25519 signer/verifier and combined constructor.
- **Important symbols/configuration:** `ED25519Signer`, `ED25519Verifier`, `ED25519SignerVerifier`, `ed25519SupportedHashFuncs = {crypto.Hash(0)}`.
- **Dependencies:** Go `crypto/ed25519`; shared digest helpers.
- **Integration role:** Default Ed25519 path when `ED25519ph` option is not enabled.
- **Risks:** `Sign` ignores `rand`/`SignerOpts` by design; options are mostly ignored, which can surprise callers expecting digest override behavior.
- **Study notes:** `SignMessage` uses `ComputeDigestForSigning(..., Hash(0))`, meaning raw message bytes are passed into Ed25519 as intended.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/ed25519ph.go`
- **Purpose:** Ed25519ph (pre-hash SHA-512) signer/verifier variant and converters.
- **Important symbols/configuration:** `ED25519phSigner`, `ED25519phVerifier`, `ED25519phSignerVerifier`, `ed25519phSupportedHashFuncs = {SHA512}`, `ToED25519SignerVerifier`.
- **Dependencies:** Go `crypto/ed25519` with `VerifyWithOptions`, shared digest helpers, options helper for passing digest.
- **Integration role:** Alternate Ed25519 mode enabled via load options; keeps same key material with different signing semantics.
- **Risks:** Mode mismatch (pure vs ph) will fail verification; caller must coordinate algorithm details across systems (notably Fulcio note in code).
- **Study notes:** `Sign` expects a digest and routes it via `WithDigest`; verification enforces `Hash: SHA512` in options.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/message.go`
- **Purpose:** Shared digest/rand utility layer for all sign/verify implementations.
- **Important symbols/configuration:** `ComputeDigestForSigning`, `ComputeDigestForVerifying`, `hashMessage`, `isSupportedAlg`, `selectRandFromOpts`.
- **Dependencies:** Go `crypto`, `io`, `slices`.
- **Integration role:** Enforces consistent option precedence and supported-hash checks across RSA/ECDSA/Ed25519 variants.
- **Risks:** If caller provides digest with wrong length, function returns digest plus error (caller must stop on error); nil message errors unless digest option supplied.
- **Study notes:** Option precedence is digest override first, then hash from `crypto.SignerOpts`, then default hash.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/options.go`
- **Purpose:** Core option interfaces defining extension points for RPC, signing, verifying, and loader behavior.
- **Important symbols/configuration:** `RPCOption`, `MessageOption`, `SignOption`, `VerifyOption`, `LoadOption`.
- **Dependencies:** Go `context`, `crypto`, `rsa`, `io`; concrete option types live in `pkg/signature/options`.
- **Integration role:** Decouples call sites from concrete option structs and enables cross-cutting behavior injection.
- **Risks:** Interface-based option plumbing can silently ignore options unsupported by a specific implementation.
- **Study notes:** `LoadOption` is key for algorithm ambiguity toggles (`ApplyED25519ph`, `ApplyRSAPSS`) and hash defaults.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/publickey.go`
- **Purpose:** Minimal interface for exposing verifier/signer public keys.
- **Important symbols/configuration:** `PublicKeyProvider`.
- **Dependencies:** Go `crypto`.
- **Integration role:** Embedded by `Signer` and `Verifier` interfaces to unify key retrieval.
- **Risks:** None directly.
- **Study notes:** Keeps algorithm-specific implementations interchangeable at interface level.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/rsapkcs1v15.go`
- **Purpose:** RSA PKCS#1 v1.5 signer/verifier implementation plus combined constructor.
- **Important symbols/configuration:** `RSAPKCS1v15Signer`, `RSAPKCS1v15Verifier`, `RSAPKCS1v15SignerVerifier`, uses shared RSA hash allowlists from `rsapss.go`.
- **Dependencies:** Go `crypto/rsa`, digest helpers, option wrappers.
- **Integration role:** Default RSA backend chosen by generic loaders unless PSS option is explicitly set.
- **Risks:** PKCS#1 v1.5 is legacy compared with PSS; verify path includes SHA1 via shared verify allowlist for compatibility.
- **Study notes:** `Sign` path is digest-centric and relies on helper validation for hash/digest consistency.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/rsapss.go`
- **Purpose:** RSA-PSS signer/verifier implementation and RSA hash policy definitions.
- **Important symbols/configuration:** `rsaSupportedHashFuncs`, `rsaSupportedVerifyHashFuncs` (includes SHA1 for verify), `RSAPSSSigner`, `RSAPSSVerifier`, `PSSOptions` handling.
- **Dependencies:** Go `crypto/rsa`, digest helpers, option wrappers.
- **Integration role:** Preferred modern RSA mode when enabled through load options or explicit constructor usage.
- **Risks:** `pssOpts` object is reused/mutated (`Hash` set during signing); shared pointer across goroutines could be unsafe without external synchronization.
- **Study notes:** Verifier intentionally does not set `pssOpts.Hash` because `rsa.VerifyPSS` ignores it.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/signer.go`
- **Purpose:** Algorithm-agnostic signer interface and factory/loading functions (in-memory keys and PEM files).
- **Important symbols/configuration:** `Signer`, `SignerOpts`, `LoadSigner*`, `LoadDefaultSigner`, `LoadSignerFromAlgorithmDetails`.
- **Dependencies:** Go key types, `cryptoutils` PEM parsing, package `options`, algorithm registry helpers.
- **Integration role:** Main entrypoint that routes private keys + options to concrete signer implementations.
- **Risks:** Default RSA path is PKCS1v15 unless caller sets PSS option; unsupported key types fail at runtime.
- **Study notes:** `LoadDefaultSigner` uses registry inference from public key then reapplies normalized options via `GetOptsFromAlgorithmDetails`.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/signerverifier.go`
- **Purpose:** Combined signer+verifier interface and factories mirroring `signer.go`.
- **Important symbols/configuration:** `SignerVerifier`, `LoadSignerVerifier*`, `LoadDefaultSignerVerifier`, `LoadSignerVerifierFromAlgorithmDetails`.
- **Dependencies:** Same key/PEM/option stack as signer and verifier loaders.
- **Integration role:** Convenience path when both signing and verification are needed with one keypair object.
- **Risks:** Same algorithm-selection pitfalls as signer loader (RSA default mode, option-dependent Ed25519ph).
- **Study notes:** Behavior is intentionally parallel to separate signer/verifier factories for consistency.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/util.go`
- **Purpose:** Higher-level utilities: container image payload signing/verification and load-option filtering from algorithm details.
- **Important symbols/configuration:** `SignImage`, `VerifyImageSignature`, `GetOptsFromAlgorithmDetails`.
- **Dependencies:** `go-containerregistry/name.Digest`, JSON, Sigstore payload model, options package.
- **Integration role:** Bridges low-level crypto interfaces to cosign-style image signature workflows.
- **Risks:** `VerifyImageSignature` trusts payload structure after signature checks but does not enforce additional semantic policy on annotations; JSON payload compatibility is contract-sensitive.
- **Study notes:** `GetOptsFromAlgorithmDetails` always injects hash from registry and only forwards ED25519ph/PSS-related options.

### `sources/virtualization-containers/buildah/vendor/github.com/sigstore/sigstore/pkg/signature/verifier.go`
- **Purpose:** Algorithm-agnostic verifier interface and factory/loading functions (including unsafe legacy mode).
- **Important symbols/configuration:** `Verifier`, `LoadVerifier*`, `LoadUnsafeVerifier`, `LoadDefaultVerifier`, `LoadVerifierFromAlgorithmDetails`.
- **Dependencies:** Go key types, PEM parsing via `cryptoutils`, options, algorithm registry.
- **Integration role:** Main public verification entrypoint selecting concrete verifier implementation by key type and options.
- **Risks:** `LoadUnsafeVerifier` intentionally enables SHA1 for RSA/ECDSA and should be restricted to legacy compatibility contexts.
- **Study notes:** Default verifier selection aligns with algorithm registry inference to reduce caller misconfiguration.

