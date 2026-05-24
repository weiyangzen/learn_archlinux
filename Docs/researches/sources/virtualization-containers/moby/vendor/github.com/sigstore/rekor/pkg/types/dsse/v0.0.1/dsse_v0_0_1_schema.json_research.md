# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/dsse/v0.0.1/dsse_v0_0_1_schema.json

Source group: `group-033947-b74a5c366e47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/dsse/v0.0.1/dsse_v0_0_1_schema.json`

**Purpose**
- Defines Rekor DSSE entry schema (`v0.0.1`) for API validation and model generation.
- Supports two mutually exclusive states:
  1. Client submission via `proposedContent` (`envelope` + `verifiers`)
  2. Server-canonicalized form via `signatures` + `envelopeHash` + `payloadHash`.

**Important symbols/configuration**
- `$schema`: JSON Schema draft-07.
- `$id`: `http://rekor.sigstore.dev/types/dsse/dsse_v0_0_1_schema.json`.
- `oneOf` guard enforces “proposal OR canonicalized fields”, not both.
- `writeOnly`: `proposedContent` subtree (input-only).
- `readOnly`: `signatures`, `envelopeHash`, `payloadHash` (server-computed).
- Hash algorithm enums are fixed to `sha256`.
- Signature string has explicit base64 regex; verifier fields use `format: byte` (base64 bytes).

**Dependencies**
- Consumed by Rekor generated models (`models.DSSEV001Schema`) and runtime `Validate(...)`.
- Couples tightly to `entry.go` validation/canonicalization logic.

**Integration role**
- Contract between client API payloads and Rekor’s persisted/canonical DSSE representation.
- Prevents client injection of trusted fields by schema semantics plus server checks.

**Risks**
- `envelope` is a stringified JSON blob, so structural validation of envelope internals happens later in code, not schema.
- Hash `value` fields are plain `string` (no hex-length/pattern constraint).
- Strict `sha256` enum blocks future hash agility unless schema/version changes.

**Study notes**
- Track how `writeOnly`/`readOnly` are enforced by actual server path (schema alone is not sufficient).
- Compare this with newer DSSE versions for migration differences (hash algorithms, envelope typing, verifier handling).


## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/dsse/v0.0.1/entry.go`

**Purpose**
- Implements Rekor DSSE entry type `v0.0.1`: decode, validate, verify signatures, canonicalize, derive index keys, and expose verifier/artifact metadata.
- Registers factory in `init()` via `dsseType.VersionMap.SetEntryFactory`.

**Important symbols/configuration**
- `APIVERSION = "0.0.1"`.
- `type V001Entry`:
  - `DSSEObj models.DSSEV001Schema` (API/persisted representation)
  - `env *dsse.Envelope` (decoded envelope cache)
- `DecodeEntry(...)`: robust conversion from `map[string]any` / typed structs into `models.DSSEV001Schema`, including base64 decoding for verifiers.
- `Unmarshal(...)`:
  - Validates schema.
  - Enforces proposal-vs-canonical exclusivity.
  - Parses DSSE envelope JSON.
  - Requires at least one envelope signature.
  - Verifies all signatures against provided verifiers (`verifyEnvelope`).
  - Canonicalizes signatures order (lexicographic signature string).
  - Computes `payloadHash` and `envelopeHash` as SHA-256.
- `Canonicalize(...)`: emits API object with only trusted fields (`ProposedContent=nil`) and sorted signatures.
- `IndexKeys(...)`:
  - Key hash entries (`sha256:<hash(pubkey canonical bytes)>`)
  - Key subjects
  - Payload/envelope hash keys
  - For in-toto payloads, includes subject digests and (if parseable) SLSA material digests.
- `verifyEnvelope(...)`: ensures every envelope signature is matched by at least one provided key.
- `CreateFromArtifactProperties(...)`: builds proposed DSSE entry from envelope artifact and key material.
- `Insertable()`: minimal pre-insert checks for proposed content presence.

**Dependencies**
- DSSE/in-toto/sigstore stack:
  - `go-securesystemslib/dsse` (envelope verify)
  - `sigstore/pkg/signature` + `signature/dsse` adapter
  - `in-toto-golang/in_toto` (statement/provenance parsing)
- Rekor internals:
  - Generated models, type registry, PKI abstractions, x509 key parsing.
- Crypto/encoding:
  - SHA-256, hex/base64, JSON.

**Integration role**
- Core translation layer from user-submitted DSSE proposal to Rekor’s canonical log entry.
- Security boundary: verification + canonicalization happen here before persistence/indexing.
- Index enrichment enables lookup by key identity, hash, and in-toto/SLSA referenced digests.

**Risks**
- `DecodeEntry` map-path is permissive; malformed mixed types may partially populate fields before validation failures.
- `CreateFromArtifactProperties` rejects absolute paths with message mentioning HTTP(S); wording may be confusing versus actual path policy.
- `verifyEnvelope` depends on provided key set; missing keys fail whole entry even if subset verifies.
- Canonical signature sorting is by base64 signature string; deterministic, but semantics depend on this exact ordering convention.
- `IndexKeys` returns partial keys when `env` is nil, which may reduce discoverability for entries loaded without envelope context.

**Study notes**
- Verify how `strfmt.Base64` is represented in generated models and whether nil/empty cases can bypass expectations.
- Cross-check persisted canonical format against Rekor search/index consumers to ensure key derivation compatibility.
- Review newer Rekor DSSE versions for changes in verifier matching semantics and envelope/payload hash behavior.

