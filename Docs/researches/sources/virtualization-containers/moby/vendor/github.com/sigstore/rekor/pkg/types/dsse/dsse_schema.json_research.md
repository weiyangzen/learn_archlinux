# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/dsse/dsse_schema.json

Source group: `group-033946-e24980357741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/dsse/README.md`

**Purpose**
- Defines DSSE-specific semantics not fully captured by JSON schema, especially identification and storage behavior in Rekor.

**Important symbols / configuration**
- DSSE object identification rule: `Body` must contain `dsseObj`.
- Recognized content type: in-toto Statement; subject hashes are parsed and indexed for search.
- Storage policy: Rekor stores payload hash, full-envelope hash, signatures, and verification materials (public keys/certs), not the full envelope.

**Dependencies**
- Conceptual dependency on DSSE envelope format and in-toto attestation spec.
- Ties to Rekor configuration concept (“attestation storage”) but clarifies DSSE envelope still not fully persisted.

**Integration role**
- Serves as authoritative behavior contract for DSSE ingestion/indexing/storage expectations across API/schema/implementation.

**Risks**
- Terminology ambiguity (`Body`/`dsseObj`) could be misread without matching versioned schema examples.
- Users may incorrectly assume attestation storage implies raw envelope retention.
- Indexing only recognized content types may create discoverability gaps for other DSSE payloads.

**Study notes**
- Cross-check with versioned schema (`v0.0.1`) and parser/indexing logic for in-toto subject extraction.
- Verify how “hash of payload” and “hash of entire envelope” are computed and exposed in APIs.


## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/dsse/dsse.go`

**Purpose**
- Registers DSSE as a Rekor entry type and provides base type plumbing for versioned unmarshal + proposed-entry creation.

**Important symbols / configuration**
- `KIND = "dsse"`: canonical type key used in type registry.
- `BaseDSSEType` embeds `types.RekorType`.
- `init()`: `types.TypeMap.Store(KIND, New)` registers constructor globally.
- `New()`: sets `Kind` and `VersionMap`.
- `VersionMap = types.NewSemVerEntryFactoryMap()`: semver dispatch table for DSSE versions.
- `UnmarshalEntry(...)`: type-checks `*models.DSSE`, rejects nil/wrong type, dispatches by `APIVersion`.
- `CreateProposedEntry(...)`: defaults version via `DefaultVersion()` then constructs version-specific entry from artifact properties.
- `DefaultVersion() -> "0.0.1"`: current fallback API version.

**Dependencies**
- Internal Rekor packages: `generated/models`, `types`.
- Go stdlib: `context`, `errors`, `fmt`.

**Integration role**
- Core entry point connecting Rekor’s generic type system to DSSE version implementations.
- Enables API proposal flow (`ArtifactProperties` -> versioned entry) and log-entry unmarshalling by version.

**Risks**
- `UnmarshalEntry` dereferences `*in.APIVersion`; nil `APIVersion` would panic if upstream validation misses it.
- Hardcoded default `"0.0.1"` can lag if newer versions are added but default not updated.
- Runtime registration via `init()` depends on package import side effects.

**Study notes**
- Inspect where DSSE version factories are inserted into `VersionMap`.
- Validate defensive handling of missing `APIVersion` in model validation path.
- Trace `CreateFromArtifactProperties` in `v0.0.1` implementation for artifact-to-entry mapping details.


## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/dsse/dsse_schema.json`

**Purpose**
- Top-level DSSE JSON Schema dispatcher that delegates to versioned schemas.

**Important symbols / configuration**
- Draft: `"$schema": "http://json-schema.org/draft-07/schema#"`
- Stable ID: `"$id": "http://rekor.sigstore.dev/types/dsse/dsse_schema.json"`
- `oneOf` currently references only `v0.0.1/dsse_v0_0_1_schema.json`.

**Dependencies**
- Depends on presence and correctness of referenced versioned schema file.
- Consumed by validation tooling/API layers expecting draft-07 behavior.

**Integration role**
- Compatibility layer allowing schema evolution by adding new version refs without replacing the top-level schema path.

**Risks**
- `oneOf` with a single entry is structurally future-ready but currently no multi-version disambiguation.
- If additional versions overlap too broadly, `oneOf` validation can become ambiguous/failing.
- External URL `$id` may imply canonical location; mismatch with vendored copies can confuse tooling.

**Study notes**
- Compare schema-version list here against code-level `VersionMap` registration and `DefaultVersion()`.
- When adding versions, ensure schema refs, version factories, and API defaults are updated together.

