# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/sigstore_payload.go

Source group: `group-037529-dfb74092f7f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/errors.go`
**Purpose**
- Defines internal signature-parsing error normalization so JSON-shape failures are surfaced as a public-facing invalid-signature error type.

**Important symbols / configuration**
- `type InvalidSignatureError struct { msg string }`: concrete error used for invalid signature content.
- `NewInvalidSignatureError(msg string)`: constructor.
- `JSONFormatToInvalidSignatureError(err error)`: converts `JSONFormatError` to `InvalidSignatureError`; passes all other errors through unchanged.

**Dependencies**
- Depends on sibling type `JSONFormatError` (from `json.go`).

**Integration role**
- Used by unmarshalling/verification code to map strict JSON format violations into a semantic “invalid signature” class.

**Risks**
- Uses concrete type assertion `err.(JSONFormatError)` (not `errors.As`), so wrapped `JSONFormatError` values would not be converted.

**Study notes**
- Pattern indicates explicit boundary between internal parser diagnostics and external API error semantics.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/json.go`
**Purpose**
- Provides strict JSON object decoding helpers that reject unknown keys, duplicate keys, missing required keys, type mismatches, and trailing data.

**Important symbols / configuration**
- `type JSONFormatError string`: marker for structural JSON failures.
- `ParanoidUnmarshalJSONObject(data, fieldResolver)`: token-level strict object parser with duplicate-key detection and resolver-based field allowlist.
- `ParanoidUnmarshalJSONObjectExactFields(data, exactFields)`: wrapper requiring exact field presence (each exactly once).

**Dependencies**
- `encoding/json`, `bytes`, `io`, `fmt`.
- `go.podman.io/image/v5/internal/set` for seen-key tracking.

**Integration role**
- Core strict-decoding primitive used by sigstore/rekor payload types to harden parsing against loose JSON acceptance.

**Risks**
- `fieldResolver` design is flexible but manual; callers can accidentally allow/ignore fields.
- Exactness enforcement is per object; nested schema strictness depends on callers invoking strict helpers recursively.

**Study notes**
- This is stricter than Go default `json.Unmarshal` behavior and is a key security posture element.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/rekor_api_types.go`
**Purpose**
- Defines Rekor hashedrekord API-compatible model types and custom (un)marshal behavior around `kind`.

**Important symbols / configuration**
- `const rekorHashedrekordKind = "hashedrekord"`.
- `type RekorHashedrekord { APIVersion *string; Spec json.RawMessage }` with custom `UnmarshalJSON` validating `kind`.
- `MarshalJSON` always emits `kind`.
- Schema structs for v0.0.1 spec:
  - `RekorHashedrekordV001Schema`
  - nested `Data/Hash`, `Signature/PublicKey`
- Hash algorithm constants: `sha256`, `sha384`, `sha512`.

**Dependencies**
- `encoding/json`, `bytes`, `fmt`.

**Integration role**
- Enables decoding Rekor SET `body` and typed inspection of hashedrekord fields in verification path.

**Risks**
- `SetKind` is a no-op (likely interface compatibility); could confuse maintainers.
- Struct fields are mostly pointers; nil checks are mandatory and handled elsewhere.
- This file defines allowed algorithm constants broader than current verifier acceptance in `rekor_set.go`.

**Study notes**
- Custom unmarshal avoids recursion by decoding into local alias struct; validates discriminant early.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/rekor_set.go`
**Purpose**
- Verifies sigstore Rekor SET bundles end-to-end: SET signature, Rekor payload/body shape, key/signature match, and payload hash match.

**Important symbols / configuration**
- `const RekorHashedRekordV001APIVersion = "0.0.1"`.
- `UntrustedRekorSET` (`SignedEntryTimestamp`, `Payload`) with strict JSON unmarshal.
- `UntrustedRekorPayload` (`body`, `integratedTime`, `logIndex`, `logID`) with strict unmarshal.
- `VerifyRekorSET(...) (time.Time, error)`:
  1. Parse SET JSON.
  2. Canonicalize payload JSON (`jsoncanonicalizer.Transform`), SHA-256 hash, verify ASN.1 ECDSA against any provided Rekor pubkey.
  3. Parse canonical payload; decode `body` as `RekorHashedrekord`.
  4. Require API version `0.0.1`, decode `spec`.
  5. Match embedded PEM public key/cert bytes to provided key/cert bytes (payload bytes compare).
  6. Match embedded signature bytes to provided base64 signature.
  7. Require `data.hash.algorithm == sha256`; decode hex hash and match SHA-256 of supplied payload.
  8. Return `integratedTime` as `time.Unix`.

**Dependencies**
- Crypto/libs: `crypto/ecdsa`, `crypto/sha256`, `encoding/base64`, `encoding/hex`, `encoding/pem`.
- JSON canonicalization: `github.com/cyberphone/json-canonicalization/...`.
- Local types from `errors.go`, `json.go`, `rekor_api_types.go`.

**Integration role**
- Critical trust gate for Rekor transparency-log evidence binding signature, key/cert, and payload content.

**Risks**
- Algorithm support currently enforced to SHA-256 only despite comments noting Rekor/Cosign ecosystem evolution.
- PEM comparison checks only decoded DER bytes, not PEM type/headers (explicitly noted).
- Initial parse of untrusted SET occurs before cryptographic verification (comment acknowledges unavoidable exposure).
- Error string includes raw signature bytes as strings on mismatch; mostly diagnostic but noisy.

**Study notes**
- Strong fail-closed behavior with many explicit nil/format checks.
- Uses canonicalized payload for post-signature parsing consistency.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/internal/sigstore_payload.go`
**Purpose**
- Builds, strictly parses, cryptographically verifies, and policy-validates cosign payloads (not full OCI object, payload+signature path).

**Important symbols / configuration**
- `sigstoreSignatureType = "cosign container image signature"`.
- `sigstoreHarcodedHashAlgorithm = crypto.SHA256` (note typo in constant name: “Harcoded”).
- `UntrustedSigstorePayload` holds:
  - digest (`docker-manifest-digest`)
  - reference (`docker-reference`)
  - optional creator/timestamp metadata.
- `NewUntrustedSigstorePayload(...)`: sets creator to `containers/image <version>` and timestamp `time.Now().Unix()`.
- Strict `UnmarshalJSON`:
  - exact top-level `critical` and `optional`.
  - `optional` may be `null`; only `creator`/`timestamp` captured, other keys ignored deliberately.
  - `timestamp` must be integer-valued.
  - `critical.type` must match cosign type string.
  - parses OCI digest via `go-digest`.
- `SigstorePayloadAcceptanceRules`:
  - callbacks for reference and digest policy checks.
- `verifySigstorePayloadBlobSignature(...)`:
  - loads verifier for every key first (fail fast on bad key config),
  - verifies with any key,
  - aggregates failures into `InvalidSignatureError`.
- `VerifySigstorePayload(...)`:
  - base64 decode signature,
  - cryptographic verify,
  - strict payload parse,
  - run acceptance-rule callbacks.

**Dependencies**
- `github.com/sigstore/sigstore/pkg/signature` verifier API.
- `github.com/opencontainers/go-digest`.
- Local version metadata (`go.podman.io/image/v5/version`) and strict JSON/error helpers.

**Integration role**
- Main verification path for cosign payload claims before accepting signed image identity/digest assertions.

**Risks**
- Optional section allows unknown keys (intentionally ignored), reducing strictness for extensibility but allowing unnoticed metadata drift.
- Timestamp parsed as `float64` then integer-check; robust for intended values but still JSON-number-path dependent.
- Signature verification errors are concatenated strings; can be verbose and leak key-specific diagnostics.

**Study notes**
- Separation of cryptographic validation and policy validation is explicit and clean (`SigstorePayloadAcceptanceRules`).
- Compile-time interface assertions enforce marshaler/unmarshaler expectations across value/pointer receivers.

