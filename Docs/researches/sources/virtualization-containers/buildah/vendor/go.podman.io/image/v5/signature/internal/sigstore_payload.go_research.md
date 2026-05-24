# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/internal/sigstore_payload.go

Source group: `group-027995-7f430af18053`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/internal/errors.go`
- **Purpose:** Defines signature-parsing error normalization for this internal package.
- **Important symbols:**
  - `InvalidSignatureError` (publicly surfaced as `signature.InvalidSignatureError` per comment).
  - `NewInvalidSignatureError(msg string)`.
  - `JSONFormatToInvalidSignatureError(err error)` converts internal `JSONFormatError` to `InvalidSignatureError`.
- **Dependencies:** none beyond stdlib `error` interfaces.
- **Integration role:** Used by custom `UnmarshalJSON` paths to ensure strict JSON-format failures become user-facing “invalid signature” errors instead of leaking internal error types.
- **Risks / edge cases:** Conversion only happens for concrete `JSONFormatError`; other error types pass through unchanged (intentional, but behavior differs by source error type).
- **Study notes:** This file is the boundary between internal parsing strictness and external error semantics.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/internal/json.go`
- **Purpose:** Provides strict/paranoid JSON object decoding helpers.
- **Important symbols:**
  - `JSONFormatError string`.
  - `ParanoidUnmarshalJSONObject(data, fieldResolver)`:
    - rejects non-object top-level JSON
    - rejects duplicate keys
    - rejects unknown keys (`fieldResolver` returns `nil`)
    - rejects trailing bytes after object
  - `ParanoidUnmarshalJSONObjectExactFields(data, exactFields)`:
    - requires each listed field exactly once
    - rejects any extra fields
- **Dependencies:**
  - stdlib: `encoding/json`, `bytes`, `io`, `fmt`
  - internal set helper: `go.podman.io/image/v5/internal/set`
- **Integration role:** Core strict-decoding primitive reused by sigstore/rekor parsing code to reduce permissive JSON parsing behavior.
- **Risks / edge cases:** Strictness may break compatibility with producers that add fields or use alternate representations.
- **Study notes:** This is the key hardening layer; many higher-level validators depend on its exact behavior.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/internal/rekor_api_types.go`
- **Purpose:** Local Rekor type definitions for `hashedrekord` payloads without importing heavier Rekor type packages.
- **Important symbols:**
  - `RekorHashedrekord` with custom `UnmarshalJSON` validating `"kind":"hashedrekord"`.
  - `RekorHashedrekordV001Schema` and nested `Data/Hash/Signature/PublicKey` structs.
  - Hash algorithm constants: `sha256`, `sha384`, `sha512`.
- **Dependencies:** stdlib `encoding/json`, `bytes`, `fmt`.
- **Integration role:** Typed decode target for Rekor SET payload body parsing in verification flow.
- **Risks / edge cases:**
  - `SetKind` is a no-op; behavior assumes `Kind()` always supplies canonical value during marshal.
  - Struct fields are mostly pointers; missing/null handling is deferred to callers (must validate nils).
- **Study notes:** This file models schema shape; semantic validation is mostly done in `rekor_set.go`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/internal/rekor_set.go`
- **Purpose:** Verifies sigstore Rekor SET bundle content and matches it against expected signature/key/payload inputs.
- **Important symbols/config:**
  - `RekorHashedRekordV001APIVersion = "0.0.1"`.
  - `UntrustedRekorSET` and `UntrustedRekorPayload` with strict `UnmarshalJSON` + `MarshalJSON`.
  - `VerifyRekorSET(...) (time.Time, error)` main verifier.
- **Dependencies:**
  - Crypto: `ecdsa`, `sha256`
  - Encoding/parsing: `json`, `base64`, `hex`, `pem`
  - Canonical JSON: `github.com/cyberphone/json-canonicalization/.../jsoncanonicalizer`
  - Time: `time`
- **Integration role:** Enforces end-to-end Rekor bundle checks:
  - SET JSON parse
  - canonicalized payload hash + ECDSA SET signature check against provided Rekor public keys
  - Rekor payload/body schema decode
  - API version check
  - embedded public key/cert match
  - embedded signature match
  - embedded payload hash match
  - returns Rekor `integratedTime` as upload time
- **Risks / edge cases:**
  - Hard-coded SHA-256 for payload hash acceptance (comment notes newer Rekor supports more).
  - Uses permissive `json.Unmarshal` for `hashedRekord.Spec` schema (not paranoid helper there).
  - PEM equality compares DER payload bytes, not PEM type/headers.
  - Error message typos/comments (`hashedrekod`, `hashedrecord`) indicate minor maintenance rough edges.
- **Study notes:** This is the highest-security path in this group; comments explicitly acknowledge trust-boundary compromises and future hardening TODOs.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/internal/sigstore_payload.go`
- **Purpose:** Build, parse, and verify Cosign-style payload signatures for container image signatures.
- **Important symbols/config:**
  - `sigstoreSignatureType = "cosign container image signature"`.
  - `sigstoreHarcodedHashAlgorithm = crypto.SHA256` (note misspelling in identifier).
  - `UntrustedSigstorePayload` stores parsed fields (`digest`, `reference`, optional creator/timestamp).
  - `NewUntrustedSigstorePayload(...)` injects creator/version and current Unix timestamp.
  - `SigstorePayloadAcceptanceRules` policy callbacks for digest/reference validation.
  - `VerifySigstorePayload(...)` main API.
- **Dependencies:**
  - stdlib crypto/json/base64/time/errors/fmt/strings/bytes
  - OCI digest: `github.com/opencontainers/go-digest`
  - Sigstore verifier API: `github.com/sigstore/sigstore/pkg/signature`
  - local version: `go.podman.io/image/v5/version`
- **Integration role:** Verification pipeline:
  - decode base64 signature
  - cryptographically verify payload with any provided public key (`LoadVerifier` + `VerifySignature`)
  - strict-parse payload structure
  - enforce expected digest/reference via caller-provided policy functions
- **Risks / edge cases:**
  - Optional block parser accepts unknown keys (stores into ignored `any`), so strictness is intentionally relaxed there.
  - Timestamp parsed via `float64` then integer check; rejects fractional values but still depends on JSON number decoding path.
  - If any provided key is malformed, verification aborts early even if other keys might validate (intentional fail-fast for key hygiene).
- **Study notes:** Clean separation of cryptographic verification and policy validation via callbacks makes this reusable across transport/reference policies.

