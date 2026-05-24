# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/intoto/intoto_schema.json

Source group: `group-033950-ad06a01c846d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/intoto/README.md`

**Purpose**
- Defines field semantics for Rekor `intoto` type data that are not fully covered by the JSON schema.
- Clarifies expected encoding/interpretation of attestation payloads.

**Important symbols / configuration**
- **Attestation**: expected to be Base64-encoded JSON object.
- **AttestationType**: identifies attestation class; may look like URL but is not guaranteed to resolve.
- Identification rule: object is treated as in-toto when `"Body"` contains `"IntotoObj"`.

**Dependencies**
- Conceptual dependency on in-toto attestation spec and SLSA terminology (linked docs).
- Complements schema definitions rather than replacing them.

**Integration role**
- Human-facing contract for producers/consumers of Rekor in-toto entries.
- Bridges gaps between strict schema validation and practical parsing expectations.

**Risks**
- Base64 + JSON dual-encoding can cause parsing/normalization mistakes.
- Treating `AttestationType` as dereferenceable URL could cause incorrect logic.
- Identification via field presence (`IntotoObj`) may be brittle if upstream formats evolve.

**Study notes**
- Read alongside versioned schemas (`v0.0.1`, `v0.0.2`) to distinguish structural validation vs semantic expectations.
- Pay attention to decoding order and canonical JSON handling in downstream verification code.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/intoto/intoto.go`

**Purpose**
- Registers and implements Rekor type plumbing for `intoto` entries, including version dispatch, default versioning, and proposed-entry creation.

**Important symbols / configuration**
- `KIND = "intoto"`: type identifier.
- `init()` + `types.TypeMap.Store(KIND, New)`: global registration hook.
- `BaseIntotoType`: embeds `types.RekorType`.
- `VersionMap = types.NewSemVerEntryFactoryMap()`: semver-based entry factory map.
- `DefaultVersion() -> "0.0.2"`.
- `SupportedVersions() -> []{"0.0.2","0.0.1"}` (preference order).
- `IsSupportedVersion()` uses `slices.Contains`.
- `UnmarshalEntry()` enforces non-nil and `*models.Intoto` type assertion.
- `CreateProposedEntry(...)`:
  - If version empty: builds iterator starting with default version and appends other supported versions.
  - If version set: returns single version-specific proposed entry.
- `ProposedIntotoEntryIterator`: linked-list style wrapper implementing `HasNext/GetNext/Get`.

**Dependencies**
- Standard libs: `context`, `errors`, `fmt`, `slices`.
- Rekor internals: `models`, `log`, `types`.
- Relies on `VersionedUnmarshal` and `CreateFromArtifactProperties` implementations in version-specific code (not shown here).

**Integration role**
- Core adapter between API model (`models.Intoto`/`models.ProposedEntry`) and versioned Rekor type implementations.
- Enables fallback/multi-version proposal generation for clients when version unspecified.

**Risks**
- Error text says `"cannot unmarshal non-Rekord types"` inside `intoto` package; likely copy/paste wording that may confuse debugging.
- `UnmarshalEntry` dereferences `*in.APIVersion` without nil-check; malformed input could panic if `APIVersion` is nil.
- When generating all versions, failures for non-default versions are logged and skipped, which may hide compatibility gaps from callers.
- Iterator uses interface-typed `next`; misuse by consumers could cause type assertion assumptions.

**Study notes**
- Trace `VersionedUnmarshal` and `VersionMap` population in version subpackages to understand full resolution flow.
- Confirm how callers consume `ProposedIntotoEntryIterator` versus plain `models.ProposedEntry`.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/intoto/intoto_schema.json`

**Purpose**
- Top-level JSON Schema selector for Rekor `intoto` objects across supported versions.

**Important symbols / configuration**
- Draft: `draft-07`.
- Schema ID: `http://rekor.sigstore.dev/types/intoto/intoto_schema.json`.
- `oneOf` references:
  - `v0.0.1/intoto_v0_0_1_schema.json`
  - `v0.0.2/intoto_v0_0_2_schema.json`

**Dependencies**
- Depends on presence and correctness of both referenced versioned schema files.
- Tied to version support policy reflected in Go code (`0.0.1`, `0.0.2`).

**Integration role**
- Validation entrypoint allowing either supported schema version during object validation.
- Keeps schema-layer compatibility aligned with runtime versioned unmarshal flow.

**Risks**
- `oneOf` can create ambiguous validation failures if schemas overlap heavily.
- Any drift between this schema list and `SupportedVersions()` in code can cause accept/reject inconsistencies.

**Study notes**
- Compare constraints in both referenced versioned schemas to identify behavioral differences.
- Verify release/update process keeps schema references and Go version list synchronized.

