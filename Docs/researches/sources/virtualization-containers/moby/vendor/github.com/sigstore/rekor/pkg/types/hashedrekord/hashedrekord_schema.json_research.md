# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/hashedrekord/hashedrekord_schema.json

Source group: `group-033948-482f00fd2b5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/hashedrekord/hashedrekord.go`

- **Purpose**
  - Defines and registers Rekor type metadata/entry plumbing for kind `hashedrekord`.
  - Provides factory creation, proposed-entry unmarshalling, and proposed-entry creation from artifact properties.

- **Important symbols / configuration**
  - `const KIND = "hashedrekord"`: canonical type key.
  - `type BaseRekordType struct { types.RekorType }`: embeds common Rekor type behavior.
  - `init()`: registers this type into global `types.TypeMap` via `types.TypeMap.Store(KIND, New)`.
  - `New()`: returns initialized `BaseRekordType` with `Kind` and `VersionMap`.
  - `var VersionMap = types.NewSemVerEntryFactoryMap()`: semantic-version factory map used by versioned dispatch.
  - `UnmarshalEntry(pe models.ProposedEntry)`: validates input and dispatches with `VersionedUnmarshal(rekord, *rekord.APIVersion)`.
  - `CreateProposedEntry(...)`: defaults version if empty, resolves version impl, then calls `CreateFromArtifactProperties`.
  - `DefaultVersion() string`: hardcoded default `0.0.1`.

- **Dependencies**
  - Stdlib: `context`, `errors`, `fmt`.
  - Rekor internals: `github.com/sigstore/rekor/pkg/generated/models`, `github.com/sigstore/rekor/pkg/types`.

- **Integration role**
  - Acts as the top-level type adapter for hashedrekord entries in Rekor’s type system.
  - Connects wire/model objects (`models.Hashedrekord`) to version-specific implementations through `VersionMap` + `VersionedUnmarshal`.
  - Enables artifact-driven creation flow used by higher-level APIs.

- **Risks / edge cases**
  - `*rekord.APIVersion` is dereferenced without nil check; malformed input with nil API version could panic.
  - Global registration in `init()` relies on package side effects; missing import can silently disable type availability.
  - Default version pinned to `0.0.1`; if newer versions are introduced, callers omitting version may not get latest behavior.
  - Error message typo/context: `"cannot unmarshal non-hashed Rekord types"` may be slightly ambiguous.

- **Study notes**
  - Follow where `VersionMap` is populated (likely version subpackages under `hashedrekord/v*`) to see concrete validation/signature logic.
  - Trace `types.RekorType.VersionedUnmarshal` to understand semver matching/fallback behavior.
  - Review `CreateFromArtifactProperties` implementations for artifact hashing/signature materialization details.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/hashedrekord/hashedrekord_schema.json`

- **Purpose**
  - Root JSON Schema selector for `hashedrekord` type versions.
  - Uses `oneOf` to point to versioned schema(s), currently only `v0.0.1`.

- **Important symbols / configuration**
  - `"$schema": "http://json-schema.org/draft-07/schema#"`: schema dialect.
  - `"$id": "http://rekor.sigstore.dev/types/hashedrekord/hasehedrekord_schema.json"`: canonical ID string.
  - `"oneOf": [{"$ref": "v0.0.1/hashedrekord_v0_0_1_schema.json"}]`: version routing.

- **Dependencies**
  - External dependency on referenced schema file: `v0.0.1/hashedrekord_v0_0_1_schema.json`.
  - Tooling must support Draft-07 and local `$ref` resolution.

- **Integration role**
  - Serves as stable top-level schema entrypoint while allowing version expansion through additional `oneOf` refs.
  - Likely consumed by validation/generation tooling in Rekor ecosystem.

- **Risks / edge cases**
  - `$id` appears misspelled (`hasehedrekord_schema.json`), which can break strict schema identity/caching tooling.
  - With only one `oneOf` branch, versioning flexibility exists but no runtime guard against unsupported future versions unless updated.
  - Relative `$ref` assumes expected directory layout; vendoring/path changes can break resolution.

- **Study notes**
  - Compare `$id` with other Rekor type schemas to confirm typo and compatibility impact.
  - Inspect referenced `v0.0.1` schema for required fields and cryptographic constraints.
  - Check how Rekor validates entries: schema-only, code-only, or both, to assess defense-in-depth.

