# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/define/manifests.go

Source group: `group-027892-f6b50dc04686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/define/manifests.go`

**Purpose**
- Defines shared data structures for manifest-list/index representation in `libimage`, especially for `podman manifest inspect` output.
- Unifies fields spanning Docker manifest-list and OCI image-index/artifact conventions.

**Important symbols / configuration**
- `ManifestListDescriptor`
  - Embeds `manifest.Schema2Descriptor` (base descriptor fields from Podman image manifest package).
  - Adds `Platform`, `Annotations`, `ArtifactType`, `Data`, `Files`.
  - JSON tags drive serialized API/CLI output.
- `ManifestListData`
  - Top-level list/index shape: `SchemaVersion`, `MediaType`, `ArtifactType`, `Manifests`, optional `Subject`, `Annotations`.
  - Comment explicitly states this type exists to hold fields exclusive to Docker vs OCI formats in one output model.

**Dependencies**
- Imports `go.podman.io/image/v5/manifest`.
- Hard-coupled to types from that package: `Schema2Descriptor`, `Schema2PlatformSpec`.

**Integration role**
- Acts as a boundary/DTO layer for manifest inspection and possibly internal normalization before output.
- Supports multi-arch/image-index introspection with optional OCI artifact metadata (`artifactType`, `subject`).

**Risks**
- Embedding + additional fields can mask format differences; consumers may assume all fields are always meaningful.
- `Data []byte` in JSON can inflate payloads and may be base64-encoded when serialized.
- Vendored type coupling means upstream manifest type changes may require synchronized updates.

**Study notes**
- Compare these structs with OCI Image Index and Docker Manifest List specs to map exact field parity.
- Trace callers in `podman manifest inspect` path to confirm which fields are populated vs left empty.


### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/define/platform.go`

**Purpose**
- Defines policy levels for how platform mismatches are surfaced during image-platform matching.

**Important symbols / configuration**
- `type PlatformPolicy int`
- Constants:
  - `PlatformPolicyDefault` (`iota` 0): only debug-log mismatch.
  - `PlatformPolicyWarn` (1): emit warning on mismatch.

**Dependencies**
- No imports; pure local enum-style definition.

**Integration role**
- Provides a typed knob likely consumed by pull/resolve/run logic to control operator visibility when requested platform differs from image platform.

**Risks**
- Only two levels; no strict/error mode here, so hard-fail behavior (if needed) must exist elsewhere.
- `iota` ordinal values are implicit; external serialization/storage should use names, not raw ints, to avoid fragility.

**Study notes**
- Find call sites to see default selection and whether CLI/config can switch to `Warn`.
- Check whether mismatch handling also affects selection logic or only logging behavior.


### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libimage/define/search.go`

**Purpose**
- Centralizes supported image-search filter keys as constants and a canonical list.

**Important symbols / configuration**
- Constants:
  - `SearchFilterAutomated = "is-automated"`
  - `SearchFilterOfficial = "is-official"`
  - `SearchFilterStars = "stars"`
- `var SearchFilters = []string{...}`: authoritative allowed-filter set.

**Dependencies**
- No imports; standalone constant definitions.

**Integration role**
- Likely used for validation/parsing of user-provided search filters and for help/documentation consistency.
- Reduces string-literal drift across search-related code paths.

**Risks**
- Mutable `var` slice (`SearchFilters`) could be modified at runtime by package consumers.
- Filter semantics are backend-dependent; keys may be accepted even if remote registry behavior differs.

**Study notes**
- Check where `SearchFilters` is consulted (validation vs UI/help only).
- Consider whether `SearchFilters` should be immutable-by-convention (e.g., returned copy/helper) in future hardening.

