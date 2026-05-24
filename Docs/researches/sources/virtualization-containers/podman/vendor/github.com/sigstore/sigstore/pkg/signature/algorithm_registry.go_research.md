# Research: sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/algorithm_registry.go

Source group: `group-035486-d46ad59c630e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/algorithm_registry.go`
- **Purpose:** Central registry mapping Sigstore `v1.PublicKeyDetails` enums to concrete key type, hash, extra params (RSA bits / ECDSA curve), and CLI flag string.
- **Important symbols/config:** `AlgorithmDetails`, `supportedAlgorithms`, `AlgorithmRegistryConfig`, `GetDefaultPublicKeyDetails`, `Parse/FormatSignatureAlgorithmFlag`.
- **Dependencies:** Go `crypto` key types, `elliptic` curves, Sigstore protobuf enums (`common/v1`).
- **Integration role:** Bridges ecosystem-level algorithm identifiers with runtime signer/verifier selection and policy checks (`IsAlgorithmPermitted`).
- **Risks:** Linear scans on every lookup; runtime type assertions on `extraKeyParams`; error messages use `%T` on enum-like fields (less readable than `%v`); algorithm list must stay aligned with protobuf enum evolution.
- **Study notes:** `LoadOption` ambiguity resolution is explicit for RSA PSS vs PKCS1v1.5 and Ed25519 vs Ed25519ph; default ED25519 is `ED25519_PH` unless opted out.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/doc.go`
- **Purpose:** Package doc stub.
- **Important symbols/config:** `package signature` comment only.
- **Dependencies:** None beyond Go doc system.
- **Integration role:** Declares package scope for generated docs.
- **Risks:** None.
- **Study notes:** No behavior.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/ecdsa.go`
- **Purpose:** ECDSA signer/verifier + combined signer-verifier constructors.
- **Important symbols/config:** `ECDSASigner`, `ECDSAVerifier`, `ecdsaSupportedHashFuncs`, `ecdsaSupportedVerifyHashFuncs`, dual-format verify (ASN.1 and IEEE P1363).
- **Dependencies:** `crypto/ecdsa`, `elliptic`, `asn1`, shared digest helpers in `message.go`, options package.
- **Integration role:** Algorithm-specific implementation used by generic loaders (`LoadSigner*`, `LoadVerifier*`).
- **Risks:** Verification allows SHA1 via verify-only list (legacy compatibility); accepts two signature encodings (interoperability gain, parsing complexity); rejects invalid curve points to avoid panic.
- **Study notes:** `Sign` path wraps into `SignMessage` via `WithDigest`; option precedence is digest/rand/signer opts.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/ed25519.go`
- **Purpose:** Pure Ed25519 signer/verifier implementation.
- **Important symbols/config:** `ED25519Signer`, `ED25519Verifier`, `ed25519SupportedHashFuncs = {Hash(0)}`.
- **Dependencies:** `crypto/ed25519`, shared digest helpers.
- **Integration role:** Default Ed25519 path when `ED25519ph` load option is not enabled.
- **Risks:** Options are mostly ignored by design; `Sign` semantics use message bytes (not digest), unlike RSA/ECDSA digest-style mental model.
- **Study notes:** Key length check in `LoadED25519Signer` prevents panics; verification reads full signature into memory (small in practice).

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/ed25519ph.go`
- **Purpose:** Ed25519ph (pre-hashed SHA-512) signer/verifier implementation.
- **Important symbols/config:** `ED25519phSigner`, `ED25519phVerifier`, `ed25519phSupportedHashFuncs = {SHA512}`, `ToED25519SignerVerifier`.
- **Dependencies:** `ed25519.VerifyWithOptions`, options helper for digest injection.
- **Integration role:** Optional Ed25519 mode selected by `LoadOption` for systems requiring pre-hash variant.
- **Risks:** Behavioral mismatch risk when peers expect pure Ed25519; `Sign` expects digest-style input and forwards via `WithDigest`.
- **Study notes:** Includes explicit conversion helper to pure Ed25519 for compatibility scenarios (e.g., Fulcio noted in comments).

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/message.go`
- **Purpose:** Shared digest/hash selection and message hashing utilities for sign/verify flows.
- **Important symbols/config:** `ComputeDigestForSigning`, `ComputeDigestForVerifying`, `hashMessage`, `selectRandFromOpts`.
- **Dependencies:** `crypto.SignerOpts`, `slices.Contains`, `io.Copy`.
- **Integration role:** Normalizes option precedence and hash validation across all algorithms.
- **Risks:** Nil message errors unless digest provided; callers can pass digest with wrong provenance if size matches (cannot detect semantic mismatch).
- **Study notes:** Streaming hash avoids loading full payload for hashed modes; `Hash(0)` means raw message passthrough.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/options.go`
- **Purpose:** Core option interfaces shared across signing, verifying, loading, RPC/public-key retrieval.
- **Important symbols/config:** `RPCOption`, `MessageOption`, `SignOption`, `VerifyOption`, `LoadOption`.
- **Dependencies:** `context`, `crypto`, `rsa`, external `signature/options` auth struct.
- **Integration role:** Contract layer enabling composable options without hard-coupling implementations.
- **Risks:** Interface-based options can silently no-op if implementations forget to apply fields.
- **Study notes:** `LoadOption` controls three axes: hash, Ed25519ph toggle, RSA-PSS opts.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/publickey.go`
- **Purpose:** Minimal interface for exposing public keys.
- **Important symbols/config:** `PublicKeyProvider`.
- **Dependencies:** `crypto.PublicKey`.
- **Integration role:** Shared base for `Signer`, `Verifier`, and composite abstractions.
- **Risks:** None.
- **Study notes:** Small but foundational for polymorphic APIs.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/rsapkcs1v15.go`
- **Purpose:** RSA PKCS#1 v1.5 signer/verifier + combined type.
- **Important symbols/config:** `RSAPKCS1v15Signer`, `RSAPKCS1v15Verifier`, constructors and default keygen helper.
- **Dependencies:** `crypto/rsa`, shared RSA hash support lists from `rsapss.go`, digest helpers, options package.
- **Integration role:** Default RSA path in generic loaders unless RSA-PSS option is provided.
- **Risks:** PKCS1v1.5 is legacy relative to PSS; verify path allows SHA1 (through verify hash list) for backward compatibility.
- **Study notes:** `Sign` wrapper maps `crypto.Signer` call style into package `SignOption` pipeline.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/rsapss.go`
- **Purpose:** RSA-PSS signer/verifier + combined type; defines RSA hash allowlists.
- **Important symbols/config:** `rsaSupportedHashFuncs`, `rsaSupportedVerifyHashFuncs`, `RSAPSSSigner/Verifier`, `pssOpts` handling.
- **Dependencies:** `crypto/rsa`, options package, shared digest helpers.
- **Integration role:** Secure RSA alternative selected via load options or explicit constructors.
- **Risks:** Verify path still permits SHA1; mutable `pssOpts` hash field is set during signing (shared pointer reuse could surprise callers).
- **Study notes:** `VerifyPSS` ignores `pssOpts.Hash`, so hash is passed explicitly as `hf`.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/signer.go`
- **Purpose:** Generic signer abstraction and factory logic from key material/PEM.
- **Important symbols/config:** `Signer` interface, `SignerOpts`, `LoadSignerWithOpts`, `LoadDefaultSigner`, `LoadSignerFromAlgorithmDetails`.
- **Dependencies:** algorithm-specific loaders, `cryptoutils` PEM parsing, algorithm registry helpers.
- **Integration role:** Main entry for callers who have private keys and want algorithm-appropriate signer objects.
- **Risks:** Default RSA branch is PKCS1v1.5 unless PSS option supplied; unsupported key types fail at runtime.
- **Study notes:** `LoadDefaultSigner` derives algorithm from public key + options, then filters options via `GetOptsFromAlgorithmDetails`.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/signerverifier.go`
- **Purpose:** Generic combined signer+verifier abstraction and factories.
- **Important symbols/config:** `SignerVerifier` interface, `LoadSignerVerifierWithOpts`, PEM loaders, default-algorithm loader.
- **Dependencies:** per-algorithm combined constructors, `cryptoutils`, algorithm registry.
- **Integration role:** Convenience for workflows needing both operations from same key (testing, local validation, image signing).
- **Risks:** Same default-selection caveats as signer/verifier loaders (RSA default PKCS1v1.5).
- **Study notes:** Closely mirrors `signer.go`/`verifier.go`; useful for consistent algorithm selection.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/util.go`
- **Purpose:** Higher-level helpers for container image payload signing/verification and option filtering by algorithm details.
- **Important symbols/config:** `SignImage`, `VerifyImageSignature`, `GetOptsFromAlgorithmDetails`.
- **Dependencies:** `go-containerregistry/name.Digest`, `signature/payload` Cosign struct, JSON marshal/unmarshal.
- **Integration role:** Connects generic cryptographic primitives to Sigstore Cosign payload format.
- **Risks:** JSON payload structure must remain stable for interoperability; annotation type is `map[string]any` (weak typing).
- **Study notes:** `GetOptsFromAlgorithmDetails` always forces hash from registry and only keeps ED25519ph/RSA-PSS-relevant extra options.

### `sources/virtualization-containers/podman/vendor/github.com/sigstore/sigstore/pkg/signature/verifier.go`
- **Purpose:** Generic verifier abstraction and factory logic from public keys/PEM.
- **Important symbols/config:** `Verifier` interface, `LoadVerifierWithOpts`, `LoadUnsafeVerifier`, default/algorithm-detail loaders.
- **Dependencies:** algorithm-specific verifiers, `cryptoutils` for PEM public keys, algorithm registry helpers.
- **Integration role:** Main verification entry point for callers with public keys and optional algorithm preferences.
- **Risks:** `LoadUnsafeVerifier` intentionally sets SHA1 for RSA/ECDSA (legacy compatibility, weak security); default RSA is PKCS1v1.5 unless PSS specified.
- **Study notes:** Option parsing pattern is consistent with signer and signer-verifier loaders, reducing API surprise across entry points.

