# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/define/manifests.go

Source group: `group-035598-646b930103be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/define/manifests.go`

**Purpose**
Defines normalized manifest-list/index data structures used by libimage, especially for `podman manifest inspect`, combining Docker and OCI-relevant fields into one output shape.

**Important symbols / configuration**
- `ManifestListDescriptor`
  - Embeds `manifest.Schema2Descriptor` (digest/size/media-type style descriptor core from imported manifest package).
  - Adds cross-format and OCI-specific metadata:
    - `Platform manifest.Schema2PlatformSpec`
    - `Annotations map[string]string`
    - `ArtifactType string`
    - `Data []byte`
    - `Files []string`
- `ManifestListData`
  - Top-level manifest list/index view:
    - `SchemaVersion int`
    - `MediaType string`
    - `ArtifactType string`
    - `Manifests []ManifestListDescriptor`
    - `Subject *ManifestListDescriptor`
    - `Annotations map[string]string`
- JSON tags are the compatibility contract; many fields are `omitempty`.

**Dependencies**
- External import: `go.podman.io/image/v5/manifest`.
- Relies on manifest package descriptor/platform types for schema alignment.

**Integration role**
- Acts as API/data-transfer definitions for manifest inspection and likely serialization to CLI/API consumers.
- Bridges OCI image index and Docker manifest list differences by carrying superset fields in one struct set.

**Risks**
- Embedded external type changes in `manifest.Schema2Descriptor` could affect serialized output shape indirectly.
- `Data []byte` JSON-encodes as base64; consumers may misinterpret unless expected.
- Mixed-format superset can produce partially populated objects; downstream code must not assume all fields exist.
- Vendored path means divergence risk from upstream `go.podman.io/common` if local updates lag.

**Study notes**
- Trace where `ManifestListData` is marshaled for `podman manifest inspect` to confirm exact user-facing schema.
- Check whether `Files` and `Data` are OCI-artifact related and when they are populated.
- Verify how `Subject` is used (OCI referrers/subject linkage semantics).

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/define/platform.go`

**Purpose**
Defines policy enum for handling image-platform mismatch behavior.

**Important symbols / configuration**
- `type PlatformPolicy int`
- Constants:
  - `PlatformPolicyDefault` (`iota` 0): debug-log only on mismatch.
  - `PlatformPolicyWarn` (1): emit warning on mismatch.

**Dependencies**
- No imports; pure local type/const definitions.

**Integration role**
- Provides a shared option type likely consumed by image pull/run/resolve logic in libimage callers to control observability severity for platform mismatch events.

**Risks**
- Enum is open-ended; adding new values later requires switch-default safety in consumers.
- Integer-backed policy can be mis-set if deserialized from unchecked numeric config.
- “Default” behavior is logging-only; operationally easy to miss mismatch without explicit warn policy.

**Study notes**
- Find call sites using `PlatformPolicy` to confirm whether policy affects only logging or any decision logic.
- Verify default policy selection path in higher-level Podman config/CLI flags.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libimage/define/search.go`

**Purpose**
Centralizes supported image search filter keys as constants plus an allowlist slice.

**Important symbols / configuration**
- Filter key constants:
  - `SearchFilterAutomated = "is-automated"`
  - `SearchFilterOfficial = "is-official"`
  - `SearchFilterStars = "stars"`
- `var SearchFilters = []string{...}` listing all supported filters.

**Dependencies**
- No imports; static string definitions.

**Integration role**
- Supplies canonical filter names for parsing/validation in search-related code paths, reducing string duplication and typo risk.

**Risks**
- `SearchFilters` is a mutable `var` slice; accidental runtime mutation could alter validation behavior.
- String-key contract must match CLI/API docs and backend registry search semantics; drift causes silent filter failures.
- Adding new filter constants without updating `SearchFilters` can create partial support bugs.

**Study notes**
- Inspect parser/validator usage to see whether it trusts `SearchFilters` order or content.
- Consider immutability hardening pattern (e.g., unexported backing + accessor copy) if mutation risk is relevant.

