# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/intoto/v0.0.2/intoto_v0_0_2_schema.json

Source group: `group-033951-89d0511ff213`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/intoto/v0.0.2/entry.go`

**Purpose**
- Implements Rekor `intoto` entry type version `0.0.2`: decode, validate, verify DSSE signatures, canonicalize for log inclusion, derive index keys, and expose artifact/attestation accessors.
- Registers itself at init via `intoto.VersionMap.SetEntryFactory(APIVERSION, NewEntry)`.

**Important symbols/configuration**
- `APIVERSION = "0.0.2"`.
- `V002Entry` holds parsed OpenAPI model (`IntotoObj`) plus verified DSSE envelope cache (`env`).
- `maxAttestationSize` + `SetMaxAttestationSize(limit int)`: global size gate for payload persistence.
- `DecodeEntry(...)`: custom tolerant decode from `map[string]any` / typed schema; base64-decodes payload/signature/publicKey fields.
- `Unmarshal(...)`: validates schema, constructs DSSE envelope, verifies signatures, computes `payloadHash` (`sha256` of decoded payload).
- `Canonicalize(...)`: emits canonical JSON object with payload omitted, retaining envelope metadata/signatures and hashes.
- `CreateFromArtifactProperties(...)`: builds proposed entry from DSSE artifact bytes/path + key material, verifies, injects canonicalized public keys, computes full envelope `hash`.
- `verifyEnvelope(...)`: enforces that every envelope signature is verified by at least one provided key.
- `IndexKeys()`: emits searchable keys from signer key hashes/subjects, payload hash, in-toto subject digests, and SLSA material digests (when parseable).
- `Insertable()`: strict readiness checks, including that internal `v.env` is populated and valid.

**Dependencies**
- DSSE/in-toto: `go-securesystemslib/dsse`, `in-toto-golang`.
- Rekor internals: generated models, type interfaces, logging, PKI wrappers.
- Sigstore signature APIs: verifier loading and signature verification.
- Go stdlib: crypto/hash/base64/json/path/file utilities.

**Integration role**
- Acts as the concrete adapter between Rekor’s generic entry pipeline and in-toto DSSE payloads for v0.0.2.
- Bridges schema-layer objects and cryptographic verification logic; also provides index material for transparency log search and optional attestation storage.

**Risks / edge cases**
- `Unmarshal`: `slices.Delete(..., i, i)` is a no-op; intended nil-signature removal likely ineffective.
- Verification relies on a DSSE `Public() == nil` workaround to bypass key-id matching behavior; fragile if DSSE internals change.
- `DecodeEntry` is permissive and partially typed; malformed mixed inputs can fail late at validation/verification.
- `AttestationKeyValue()` silently skips storage on oversize/decoding failure (logs only), which can surprise downstream consumers.
- `Insertable()` depends on `v.env` being set (typically via `Unmarshal`); constructing `IntotoObj` alone is insufficient.

**Study notes**
- Distinguish two hashes: `hash` = whole envelope bytes; `payloadHash` = decoded DSSE payload bytes.
- Canonicalization intentionally excludes raw payload for stable log body while retaining verification-relevant metadata.
- Index extraction intentionally skips envelope hash indexing due to nondeterminism around inline/canonicalized public keys.

---

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/intoto/v0.0.2/intoto_v0_0_2_schema.json`

**Purpose**
- JSON Schema contract for Rekor in-toto entry spec `v0.0.2`, defining required object structure and field semantics.

**Important symbols/configuration**
- Root requires `content`.
- `content.envelope` requires `payloadType` and at least one signature (`signatures.minItems = 1`).
- Signature item requires `sig` and `publicKey`; optional `keyid`.
- `payload`, `sig`, and `publicKey` use `"format": "byte"` (base64-encoded in JSON transport).
- `hash` and `payloadHash` objects define `algorithm` enum (`sha256`) + `value`, marked `readOnly`.

**Dependencies**
- Draft-07 JSON Schema.
- Consumed by Rekor’s OpenAPI/generated model layer (used in `entry.go` validation and types).

**Integration role**
- Serves as the formal API/spec boundary for clients submitting intoto entries and for server-side model validation.

**Risks / edge cases**
- Schema marks `payload` as optional (`writeOnly`), while runtime logic often expects payload for verification/indexing; this can create “schema-valid but operationally unusable” cases.
- `hash`/`payloadHash` are read-only and not required at top-level `content`, aligning with server-populated behavior but requiring runtime population before canonicalization/insertability flows.

**Study notes**
- Treat schema validity as necessary but not sufficient: runtime cryptographic checks in `entry.go` are the real gate for acceptance.
- The enum restriction to `sha256` simplifies interoperability and indexing consistency.

