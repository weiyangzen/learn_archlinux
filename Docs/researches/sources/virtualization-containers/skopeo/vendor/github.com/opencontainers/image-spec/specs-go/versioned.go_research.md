# Research: sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/versioned.go

Source group: `group-037370-089ef27304f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/version.go`

**Purpose**
Defines the vendored OCI image-spec package version metadata and exposes a canonical version string for consumers of `specs-go` types.

**Important symbols / configuration**
- `VersionMajor = 1`: indicates API-incompatible changes boundary.
- `VersionMinor = 1`: backward-compatible feature increments.
- `VersionPatch = 1`: backward-compatible fixes.
- `VersionDev = "+dev"`: marks development builds; intended to be empty for release builds.
- `var Version = fmt.Sprintf(...)`: assembled semantic-style version string (`1.1.1+dev` with current constants).

**Dependencies**
- Standard library only: `fmt` for string formatting.

**Integration role**
- Central version constant surface for all code importing `github.com/opencontainers/image-spec/specs-go`.
- Likely used for diagnostics, compatibility reporting, or embedding spec support metadata in tooling behavior.

**Risks**
- `Version` is a mutable `var` (not `const`), so downstream code could alter it at runtime.
- Vendored copy can drift from upstream OCI image-spec version, causing confusing compatibility expectations.
- `VersionDev` must be cleared for release tagging; if not, release artifacts may appear as dev builds.

**Study notes**
- This file describes package/spec support version, not per-document manifest `schemaVersion`.
- Compare with `versioned.go`: one is library version metadata, the other is on-wire JSON schema indicator.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/specs-go/versioned.go`

**Purpose**
Provides a minimal struct for decoding/inspecting manifest schema version from incoming JSON content.

**Important symbols / configuration**
- `type Versioned struct { SchemaVersion int \`json:"schemaVersion"\` }`
- `SchemaVersion` is the key compatibility discriminator for OCI/Docker-style manifest parsing.

**Dependencies**
- No imports; relies on Go JSON tag conventions when used with `encoding/json` by callers.

**Integration role**
- Acts as a lightweight pre-parse envelope: callers can unmarshal unknown payloads into `Versioned` first, then route to schema-specific structs/logic.
- Supports safe version-gating before full decode of complex manifest/config objects.

**Risks**
- Struct only models `schemaVersion`; comment mentions `mediaType`, but field is absent in this vendored snapshot, so media-type-based dispatch must happen elsewhere.
- `int` accepts any integer; validation of allowed schema values is external and easy to miss.
- Missing/zero `schemaVersion` can be ambiguous without strict caller-side checks.

**Study notes**
- This is intentionally small and foundational for compatibility checks.
- Good place to trace call sites that perform early unmarshal and schema branching in higher-level image handling code.

