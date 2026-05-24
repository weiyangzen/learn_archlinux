# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore/pkg/signature/algorithm_registry.go

Source group: `group-033965-4c13ea97cca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `algorithm_registry.go`
- **Purpose:** Central registry mapping Sigstore `v1.PublicKeyDetails` enums to concrete key type, hash, extra key params (RSA bits / ECDSA curve), and CLI flag names.
- **Important symbols/config:** `AlgorithmDetails`, `supportedAlgorithms`, `AlgorithmRegistryConfig`, `GetDefaultPublicKeyDetails`, `GetDefaultAlgorithmDetails`, `Parse/FormatSignatureAlgorithmFlag`.
- **Dependencies:** Go `crypto` key types, `elliptic`, `rsa.PSSOptions`, protobuf enum package `github.com/sigstore/protobuf-specs/.../common/v1`.
- **Integration role:** Used by loader paths (`LoadDefault*`, `Load*FromAlgorithmDetails`) to consistently pick signer/verifier implementation and hash policy across services.
- **Risks:** `extraKeyParams any` relies on correct type assertions; linear scans over `supportedAlgorithms`; matching ECDSA curves by object identity; options can create ambiguity (RSA PSS vs PKCS1, Ed25519 vs Ed25519ph).
- **Study notes:** Deprecated algorithms intentionally omitted from registry list; defaults are opinionated (e.g., Ed25519 default returns `_PH` only when option set).

### `doc.go`
- **Purpose:** Package-level documentation marker for `signature`.
- **Important symbols/config:** `package signature` doc comment only.
- **Dependencies:** None beyond Go doc tooling.
- **Integration role:** Provides package summary for generated docs.
- **Risks:** None significant.
- **Study notes:** Good anchor to understand module scope before reading concrete algorithm files.

### `ecdsa.go`
- **Purpose:** ECDSA signer/verifier and combined signer-verifier implementations.
- **Important symbols/config:** `ECDSASigner`, `ECDSAVerifier`, `ECDSASignerVerifier`, supported hash lists (`ecdsaSupportedHashFuncs`, verify list includes SHA1), dual signature decoding (ASN.1 + IEEE P1363).
- **Dependencies:** `crypto/ecdsa`, `elliptic`, `asn1`, shared digest helpers in `message.go`, option helpers in `options` subpackage.
- **Integration role:** Selected by generic loaders when key type is ECDSA; supports both high-level message signing and `crypto.Signer` digest mode.
- **Risks:** SHA1 verify support is legacy/weak; curve validity check prevents panic but malformed key handling still caller-sensitive; mixed encoding acceptance broadens compatibility but increases parsing complexity.
- **Study notes:** Option precedence is explicit in comments and implemented via `ComputeDigestFor*`; `Sign` wraps `SignMessage` using `WithDigest`.

### `ed25519.go`
- **Purpose:** Pure Ed25519 signer/verifier and combined wrapper.
- **Important symbols/config:** `ED25519Signer`, `ED25519Verifier`, `ed25519SupportedHashFuncs = {Hash(0)}`; `Sign` ignores rand/opts per algorithm behavior.
- **Dependencies:** `crypto/ed25519`, shared digest helpers (`Hash(0)` path reads raw bytes).
- **Integration role:** Chosen for Ed25519 when `useED25519ph` is not requested.
- **Risks:** Verification constructor only checks non-nil pubkey (not length); raw-message signing means callers must not prehash unless using ph variant.
- **Study notes:** `LoadED25519Signer` guards private key length to avoid panic; options intentionally ignored for consistency with algorithm semantics.

### `ed25519ph.go`
- **Purpose:** Ed25519ph (pre-hash SHA-512) signer/verifier and combined wrapper.
- **Important symbols/config:** `ed25519phSupportedHashFuncs = {SHA512}`, `VerifyWithOptions(..., &ed25519.Options{Hash: SHA512})`, `ToED25519SignerVerifier`.
- **Dependencies:** `crypto/ed25519`, shared digest helpers, options helper for passing digest.
- **Integration role:** Opt-in Ed25519 mode for contexts needing pre-hash; bridge method supports fallback interoperability with systems expecting pure Ed25519.
- **Risks:** Different wire/semantics from pure Ed25519 can cause interop failures if algorithm metadata is mismatched.
- **Study notes:** `Sign` expects digest semantics; unlike pure variant, hash is fixed and enforced.

### `message.go`
- **Purpose:** Shared digest computation and randomness selection utilities for all algorithm implementations.
- **Important symbols/config:** `ComputeDigestForSigning`, `ComputeDigestForVerifying`, `hashMessage`, `selectRandFromOpts`, `isSupportedAlg`.
- **Dependencies:** `crypto`, `io`, `slices`.
- **Integration role:** Core normalization layer for option precedence (`WithDigest` / `WithCryptoSignerOpts`) and hash-policy enforcement.
- **Risks:** If digest is provided with wrong length, function returns digest plus error (caller must handle error correctly); nil message rejected unless digest option supplied.
- **Study notes:** `hashMessage` streams via `io.Copy` to avoid full in-memory buffering for hashed modes.

### `options.go`
- **Purpose:** Defines option interfaces shared across signing, verification, key loading, and RPC-aware providers.
- **Important symbols/config:** `RPCOption`, `MessageOption`, `SignOption`, `VerifyOption`, `LoadOption`.
- **Dependencies:** `context`, `crypto`, `rsa`, plus concrete option impl package `pkg/signature/options`.
- **Integration role:** Contract layer enabling polymorphic option application without coupling core logic to concrete option structs.
- **Risks:** Interface-heavy pattern can hide no-op/ignored options from callers; misuse depends on concrete option implementation correctness.
- **Study notes:** `LoadOption` includes `ApplyED25519ph` and `ApplyRSAPSS`, which drive algorithm routing in loader files.

### `publickey.go`
- **Purpose:** Minimal interface for objects that can return a `crypto.PublicKey`.
- **Important symbols/config:** `PublicKeyProvider`.
- **Dependencies:** `crypto`.
- **Integration role:** Embedded by `Signer` and `Verifier` interfaces to standardize public key retrieval.
- **Risks:** None meaningful; straightforward abstraction.
- **Study notes:** Enables uniform handling of in-memory and remote-backed signers/verifiers.

### `rsapkcs1v15.go`
- **Purpose:** RSA PKCS#1 v1.5 signer/verifier and combined wrapper.
- **Important symbols/config:** `RSAPKCS1v15Signer`, `RSAPKCS1v15Verifier`, `SignMessage`/`VerifySignature`, constructors for default and custom key sizes.
- **Dependencies:** `crypto/rsa`, shared RSA hash policy vars from `rsapss.go`, message digest helpers, options helper package.
- **Integration role:** Default RSA path in generic loaders unless PSS option is explicitly provided.
- **Risks:** PKCS1 v1.5 is legacy vs PSS; verify path allows SHA1 via shared verify hash list.
- **Study notes:** `Sign` path is digest-oriented wrapper; comments contain typo (`SHA388`) but code uses SHA384 list.

### `rsapss.go`
- **Purpose:** RSA-PSS signer/verifier and combined wrapper, plus shared RSA supported hash lists.
- **Important symbols/config:** `rsaSupportedHashFuncs`, `rsaSupportedVerifyHashFuncs` (includes SHA1), `RSAPSSSigner/Verifier`, default `PSSSaltLengthAuto`.
- **Dependencies:** `crypto/rsa`, message digest helpers, options helper package.
- **Integration role:** Activated by `LoadOption` carrying non-nil `*rsa.PSSOptions` in generic loaders.
- **Risks:** SHA1 verify compatibility is weak; signer mutates `pssOpts.Hash` before signing (shared options object could have side effects if reused concurrently).
- **Study notes:** Verifier notes that `rsa.VerifyPSS` ignores `pssOpts.Hash`, so hash comes from function argument.

### `signer.go`
- **Purpose:** Generic signer abstraction and factory/loading logic (key-type dispatch, PEM loading, default-algorithm selection).
- **Important symbols/config:** `Signer` interface, `SignerOpts`, `LoadSigner*`, `LoadDefaultSigner`, `LoadSignerFromAlgorithmDetails`.
- **Dependencies:** key packages (`rsa`/`ecdsa`/`ed25519`), `cryptoutils` PEM unmarshal, registry helpers (`GetDefaultAlgorithmDetails`, `GetOptsFromAlgorithmDetails`).
- **Integration role:** Main entrypoint for consumers wanting algorithm-agnostic signer creation.
- **Risks:** Error text says “unsupported public key type” in private-key switch; defaults may surprise if caller expects PSS or pure Ed25519 without explicit options.
- **Study notes:** `LoadDefaultSigner` requires private key implementing `crypto.Signer` to infer public key for registry mapping.

### `signerverifier.go`
- **Purpose:** Combined signer+verifier interface and factories for key-type dispatch/PEM loading/default algorithm mapping.
- **Important symbols/config:** `SignerVerifier` interface, `LoadSignerVerifier*`, `LoadDefaultSignerVerifier`, `LoadSignerVerifierFromAlgorithmDetails`.
- **Dependencies:** Same as `signer.go` plus verifier types.
- **Integration role:** Convenience API where both signing and verification are needed with one object.
- **Risks:** Same option-driven ambiguity as signer/verifier loaders; default selection behavior must align with external metadata.
- **Study notes:** Mirrors `signer.go` closely; useful to compare both for consistent behavior expectations.

### `util.go`
- **Purpose:** High-level helpers for signing/verifying container image payloads and adapting load options from algorithm metadata.
- **Important symbols/config:** `SignImage`, `VerifyImageSignature`, `GetOptsFromAlgorithmDetails`.
- **Dependencies:** `go-containerregistry/pkg/name`, `signature/payload` Cosign struct, JSON marshal/unmarshal, `options.WithHash`.
- **Integration role:** Bridges generic signature primitives to Cosign-style image payload workflow; also centralizes option filtering for algorithm-driven loaders.
- **Risks:** `GetOptsFromAlgorithmDetails` only preserves hash + ED25519ph/PSS options (drops other load-option effects); JSON payload format must remain stable for interoperability.
- **Study notes:** Verification validates signature before JSON decode, reducing exposure to malformed unsigned payloads.

### `verifier.go`
- **Purpose:** Generic verifier abstraction and factory/loading logic, including an explicit unsafe SHA1 compatibility loader.
- **Important symbols/config:** `Verifier` interface, `LoadVerifier*`, `LoadUnsafeVerifier`, `LoadDefaultVerifier`, `LoadVerifierFromAlgorithmDetails`.
- **Dependencies:** key packages, `cryptoutils` PEM parsing, options package, algorithm registry helpers.
- **Integration role:** Primary verification entrypoint for algorithm-agnostic callers; `LoadUnsafeVerifier` supports legacy artifacts.
- **Risks:** `LoadUnsafeVerifier` intentionally weakens security (SHA1 for RSA/ECDSA); same default/option ambiguity risks as other loaders.
- **Study notes:** Safe/default path uses SHA256 unless overridden; unsafe path should be tightly scoped and auditable.

