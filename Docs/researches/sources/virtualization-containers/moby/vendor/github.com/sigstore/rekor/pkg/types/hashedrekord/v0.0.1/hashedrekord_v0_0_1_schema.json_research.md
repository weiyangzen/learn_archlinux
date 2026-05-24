# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/hashedrekord/v0.0.1/hashedrekord_v0_0_1_schema.json

Source group: `group-033949-5f9cf0eb4f82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [entry.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/hashedrekord/v0.0.1/entry.go)
**Purpose**
- Implements Rekor `hashedrekord` type version `0.0.1` entry behavior: decode/unmarshal, cross-field validation, canonicalization, index key derivation, creation from artifact properties, and insertion readiness checks.
- Registers this version in `init()` via `hashedrekord.VersionMap.SetEntryFactory(APIVERSION, NewEntry)`.

**Important symbols / configuration**
- `const APIVERSION = "0.0.1"`.
- `type V001Entry` wrapping `models.HashedrekordV001Schema`.
- `DecodeEntry(input, output)` supports `map[string]any`, pointer/value schema inputs; manually base64-decodes `signature.content` and `signature.publicKey.content`.
- `validate()` is core integrity logic:
  - Requires signature, public key, data hash.
  - Parses signature/public key through x509 helpers.
  - Selects hash algorithm (`sha256` default, plus `sha384`, `sha512`).
  - Verifies detached signature against provided digest (`options.WithDigest(decoded)` and signer opts).
- `Canonicalize()` rewrites entry with canonical signature/key bytes and hash metadata only (omits key URL and artifact body intentionally).
- `CreateFromArtifactProperties()` builds an entry from detached signature + single public key + artifact hash; enforces `PKIFormat == "x509"`.

**Dependencies**
- Rekor internals: `models`, `types`, `util`, version map.
- PKI/signature: `pkg/pki/x509`, `pkitypes`, `sigstore/signature/options`.
- Hash/encoding: `crypto`, `sha256`, `hex`, `base64`, `json`.

**Integration role**
- This is the concrete adapter between external `hashedrekord` API payloads and Rekor’s internal typed-entry pipeline.
- Provides search/index material via `IndexKeys()`:
  - SHA-256 hash of public key bytes.
  - Public key subjects.
  - `algorithm:value` artifact-hash key.
- Exposes verification material (`Verifiers`) and normalized artifact hash string (`ArtifactHash`).

**Risks / edge cases**
- `validate()` dereferences `*hash.Value` when checking lengths; if schema validation is bypassed and `Value` is nil, panic risk exists.
- Hash algorithm defaults to SHA-256 on unknown/empty algorithm; this is permissive behavior.
- No explicit lowercase enforcement for hash value at runtime (schema says lowercase; code only length + `hex.DecodeString`).
- `DecodeEntry()` only decodes expected map shapes; malformed dynamic inputs may silently drop fields until later validation.

**Study notes**
- `DecodeEntry` is optimized to avoid JSON roundtrips and minimize mutation-on-error.
- Signature verification is digest-based (artifact content is not embedded), matching hashedrekord’s detached model.
- Canonicalization intentionally strips non-essential/transient fields to produce stable log representation.

## [hashedrekord_v0_0_1_schema.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/hashedrekord/v0.0.1/hashedrekord_v0_0_1_schema.json)
**Purpose**
- JSON Schema contract for `hashedrekord` v0.0.1 payload structure consumed by generated models and validation paths.

**Important symbols / configuration**
- Top-level required fields: `signature`, `data`.
- `signature.content` and `signature.publicKey.content` are `"format": "byte"` (base64-encoded in JSON).
- `data.hash` requires:
  - `algorithm` enum: `sha256 | sha384 | sha512`.
  - `value` string (documented as lowercase hex).

**Dependencies**
- Draft-07 JSON Schema semantics (`$schema`).
- Referenced by generated Rekor model validation (`Validate(strfmt.Default)` in Go layer).

**Integration role**
- Defines shape and minimum required fields before deeper cryptographic cross-field checks in `entry.go`.
- Works as first-line structural validation; code-level `validate()` enforces semantic/crypto correctness.

**Risks / edge cases**
- Schema describes lowercase hex but does not enforce pattern; enforcement is delegated or implicit.
- No strict `required` on nested `signature.publicKey` object itself in this file; runtime insertability/validation logic closes that gap.

**Study notes**
- Schema is intentionally minimal: structure + basic enums/formats, with stronger guarantees implemented in Go validation logic.

