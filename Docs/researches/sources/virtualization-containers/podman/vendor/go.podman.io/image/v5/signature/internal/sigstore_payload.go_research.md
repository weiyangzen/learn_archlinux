# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/sigstore_payload.go

Source group: `group-035721-42ecefea1e0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/errors.go`
- **Purpose**: Defines the internal-to-public error normalization path for signature parsing failures.
- **Important symbols/configuration**:
  - `InvalidSignatureError { msg string }`: structured error type exposed upstream as `signature.InvalidSignatureError`.
  - `NewInvalidSignatureError(msg string)`: constructor.
  - `JSONFormatToInvalidSignatureError(err error)`: converts `JSONFormatError` into `InvalidSignatureError`; leaves other error types untouched.
- **Dependencies**: Only depends on sibling error type `JSONFormatError` from `json.go`.
- **Integration role**: Used by strict JSON unmarshaling code to ensure malformed signature payloads are surfaced consistently as signature-invalid, not generic decode errors.
- **Risks**:
  - Type assertion checks concrete `JSONFormatError` value type; wrapped errors won’t be converted unless passed directly.
- **Study notes**:
  - This file is a policy boundary: it maps low-level parse failures to semantically meaningful verification failures.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/json.go`
- **Purpose**: Provides strict/paranoid JSON object decoders used for signature-related untrusted inputs.
- **Important symbols/configuration**:
  - `JSONFormatError string`: dedicated “format mismatch” error type.
  - `ParanoidUnmarshalJSONObject(...)`: rejects duplicate keys, unknown keys, wrong top-level token, trailing data.
  - `ParanoidUnmarshalJSONObjectExactFields(...)`: enforces exact field set (all required once, no extras).
- **Dependencies**:
  - stdlib: `encoding/json`, `bytes`, `io`, `fmt`.
  - internal: `go.podman.io/image/v5/internal/set` for duplicate/missing-key tracking.
- **Integration role**: Core strict-decoding utility reused by Rekor SET and sigstore payload unmarshaling paths.
- **Risks**:
  - Strictness may reject producer variations that are technically valid JSON but unexpected in schema.
  - `fieldResolver` design requires careful caller implementation; mistakes can accidentally permit/ignore fields.
- **Study notes**:
  - This is a hardening layer against ambiguous JSON parsing behavior and schema drift attacks.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/rekor_api_types.go`
- **Purpose**: Minimal Rekor hashedrekord API model types (vendored-style local copy) with custom kind validation.
- **Important symbols/configuration**:
  - `const rekorHashedrekordKind = "hashedrekord"`.
  - `RekorHashedrekord` with custom `UnmarshalJSON` validating `kind`.
  - `RekorHashedrekordV001Schema*` structs: schema for `spec` content.
  - Hash algorithm constants include `sha256`, `sha384`, `sha512`.
- **Dependencies**: stdlib `encoding/json`, `bytes`, `fmt`.
- **Integration role**: Decodes `Rekor SET payload.body` into typed hashedrekord structures used by verification logic.
- **Risks**:
  - `SetKind` is a no-op (likely generated API compatibility), which can surprise maintainers.
  - No strict unknown-field rejection in this file’s struct decode; strictness is handled elsewhere.
- **Study notes**:
  - Local type definitions intentionally avoid pulling heavier upstream Rekor packages.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/rekor_set.go`
- **Purpose**: Verifies a sigstore Rekor SET bundle against trusted Rekor public keys and expected signature/payload material.
- **Important symbols/configuration**:
  - `RekorHashedRekordV001APIVersion = "0.0.1"`: accepted API version gate.
  - `UntrustedRekorSET` and `UntrustedRekorPayload`: strict JSON-boundary types.
  - `VerifyRekorSET(...) (time.Time, error)`: end-to-end verification pipeline.
  - Uses JSON canonicalization before SET signature hash/verification.
- **Dependencies**:
  - crypto/encoding stdlib (`ecdsa`, `sha256`, `pem`, `base64`, `hex`, `json`).
  - `jsoncanonicalizer` from `github.com/cyberphone/json-canonicalization/...`.
  - sibling helpers/types from this package (`InvalidSignatureError`, strict JSON helpers, Rekor schema types).
- **Integration role**:
  - Security-critical validator tying together:
    - Rekor SET signature validity,
    - Rekor body schema/version expectations,
    - public key/cert match,
    - signature blob match,
    - payload hash match.
  - Returns Rekor `integratedTime` as trusted upload time when all checks pass.
- **Risks**:
  - Algorithm support currently enforces SHA-256 only despite constants for SHA-384/512; may fail future ecosystems.
  - PEM comparison checks decoded DER bytes only, not PEM block type/headers.
  - Some comments note potential strictness gaps (`FIXME` around deeper JSON strictness).
  - Error message includes signature byte strings on mismatch (possible noisy/log-sensitive output).
- **Study notes**:
  - Verification intentionally parses canonicalized payload post-signature-check to reduce parser inconsistency risk.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/internal/sigstore_payload.go`
- **Purpose**: Builds, strictly parses, and verifies cosign-style signature payloads and blob signatures.
- **Important symbols/configuration**:
  - `sigstoreSignatureType = "cosign container image signature"`.
  - `sigstoreHarcodedHashAlgorithm = crypto.SHA256` (note typo in constant name, behavior still clear).
  - `UntrustedSigstorePayload`: stores parsed digest/reference plus optional metadata (`creator`, integer `timestamp`).
  - `NewUntrustedSigstorePayload(...)`: emits payload with creator version and current Unix seconds.
  - `SigstorePayloadAcceptanceRules`: caller-supplied policy callbacks for digest/reference acceptance.
  - `VerifySigstorePayload(...)`: base64 decode → cryptographic verify (any trusted key) → strict payload parse → policy checks.
- **Dependencies**:
  - stdlib crypto/encoding/time packages.
  - `github.com/opencontainers/go-digest`.
  - `github.com/sigstore/sigstore/pkg/signature`.
  - local `version.Version` for creator metadata.
- **Integration role**:
  - Central path for validating cosign payload authenticity and signed identity/content constraints before acceptance.
- **Risks**:
  - Verification hardcodes SHA-256 for verifier loading; algorithm agility is limited.
  - In `optional`, unknown keys are intentionally tolerated (parsed into ignored placeholder), unlike stricter sections.
  - Errors from policy callbacks are passed through; callers must return meaningful, safe errors.
- **Study notes**:
  - Design separates cryptographic validity from policy validity via `SigstorePayloadAcceptanceRules`, which is a clean trust boundary for higher layers.

