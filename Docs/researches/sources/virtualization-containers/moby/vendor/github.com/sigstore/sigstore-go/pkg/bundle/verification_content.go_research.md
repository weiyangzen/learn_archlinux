# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/bundle/verification_content.go

Source group: `group-033956-43d4b94b2b9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/bundle/bundle.go`

- **Purpose**: Core wrapper around Sigstore protobuf bundle (`protobundle.Bundle`) with validation, version/media-type handling, JSON I/O, and extraction of verification/signature/tlog/timestamp data for downstream verification.
- **Important symbols/configuration**:
  - Error taxonomy: `ErrValidation`, `ErrUnsupportedMediaType`, `ErrMissingVerificationMaterial`, `ErrInvalidAttestation`, etc., used to classify parse/validation failures.
  - `mediaTypeBase = "application/vnd.dev.sigstore.bundle"` and `MediaTypeString()/getBundleVersion()` encode compatibility rules for `v0.1`–`v0.3`.
  - `Bundle` embeds protobuf bundle and tracks `hasInclusionPromise` / `hasInclusionProof`.
  - `validate()` enforces version-specific rules:
    - `< v0.1` rejected.
    - `v0.1` requires inclusion promise (if tlog entries exist).
    - `>= v0.2` requires inclusion proof (if tlog entries exist).
    - `>= v0.3` forbids x509 *chain* material (single cert/public key expected).
    - `>= v0.4` explicitly unsupported.
- **Dependencies**:
  - Protobuf models (`bundle/common/dsse`), `protojson`, `semver`.
  - `tlog.ParseTransparencyLogEntry` for Rekor entry parsing and inclusion metadata.
  - `verify` interfaces for returning `VerificationContent` / `SignatureContent`.
  - `go-securesystemslib/dsse` + `base64` for DSSE envelope conversion.
- **Integration role**:
  - Entry point for loading (`LoadJSONFromPath`, `UnmarshalJSON`) and normalizing bundle artifacts before verification.
  - Bridges protobuf wire types into internal abstractions (`Certificate`, `PublicKey`, `Envelope`, `MessageSignature`) used by verifier logic.
- **Risks / sharp edges**:
  - `TlogEntries()` mutates `hasInclusion*` flags; validation correctness depends on this parse pass.
  - `SignatureContent()`/`Envelope()` return `ErrMissingVerificationMaterial` even when the issue is content type mismatch; error semantics can be misleading.
  - `parseEnvelope()` base64-encodes payload/signatures into DSSE struct; misuse assumptions about already-encoded data would break signatures.
  - Version gating is strict and future versions (`v0.4+`) hard-fail.
- **Study notes**:
  - Trace call flow: `UnmarshalJSON -> validate -> TlogEntries -> VerificationContent/SignatureContent`.
  - Compare this logic with Sigstore bundle spec versions to confirm migration behavior for `v0.1`/`v0.2`/`v0.3`.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/bundle/signature_content.go`

- **Purpose**: Implements signature-side abstractions for two bundle content modes: detached message signature (`MessageSignature`) and DSSE envelope (`Envelope`).
- **Important symbols/configuration**:
  - `IntotoMediaType = "application/vnd.in-toto+json"` gates statement parsing.
  - `Envelope.Statement()` decodes payload from base64 and unmarshals to `in_toto.Statement`.
  - Interface-shaping methods (`EnvelopeContent()`, `MessageSignatureContent()`, `Signature()`) support polymorphic verifier use.
- **Dependencies**:
  - `in-toto` protobuf Go model for statement payload.
  - `go-securesystemslib/dsse` envelope structure.
  - `protojson` for payload decode.
  - `verify` package interfaces.
- **Integration role**:
  - Consumed by `bundle.go` (`parseEnvelope`, `NewMessageSignature`) to expose normalized signature material to verification pipelines.
- **Risks / sharp edges**:
  - `Envelope.Signature()` uses only first signature entry; multi-signature DSSE cases are effectively reduced.
  - Decode failures in `Signature()` return empty bytes silently (no error), which may hide malformed bundles.
  - `Statement()` strictly requires in-toto payload type; non-in-toto DSSE content is rejected.
- **Study notes**:
  - Check how callers interpret empty `[]byte` from `Envelope.Signature()` and whether they distinguish “no signature” vs decode error.
  - Confirm whether multi-signature handling is intentionally first-signature-only in higher-level verify logic.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/bundle/verification_content.go`

- **Purpose**: Implements verification identity material wrappers: x509 certificate-backed identity (`Certificate`) and trusted-root key reference (`PublicKey`).
- **Important symbols/configuration**:
  - `Certificate.CompareKey` requires `*x509.Certificate` and compares with `Equal`.
  - `Certificate.ValidAtTime` checks cert validity window only.
  - `PublicKey` stores `hint` and resolves verifier via `root.TrustedMaterial.PublicKeyVerifier(hint)`.
  - `PublicKey.CompareKey` depends on provided `key` implementing `Equal(x crypto.PublicKey) bool`.
- **Dependencies**:
  - Go crypto/x509/time primitives.
  - Sigstore `root.TrustedMaterial` for key resolution and temporal validity.
  - `verify` interface contracts (`PublicKeyProvider`, verification content behavior).
- **Integration role**:
  - Returned by `Bundle.VerificationContent()` and used to match signer identity/key and validate time constraints against trusted root material.
- **Risks / sharp edges**:
  - `Certificate.PublicKey()` intentionally returns `nil`; callers must branch correctly by concrete content type.
  - `PublicKey.CompareKey` fails closed if `key` lacks expected `Equal` method signature.
  - Trust lookup is hint-based; incorrect/ambiguous hints can cause false negatives.
- **Study notes**:
  - Review verifier call sites to ensure both certificate and key-hint modes are handled symmetrically.
  - Confirm trusted material implementation semantics for key rotation and `ValidAtTime` behavior.

