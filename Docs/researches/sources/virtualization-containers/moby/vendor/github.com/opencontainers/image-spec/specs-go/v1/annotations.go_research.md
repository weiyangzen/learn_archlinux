# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/image-spec/specs-go/v1/annotations.go

Source group: `group-033863-f7667b73628b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `annotations.go`
**Purpose**
Defines canonical OCI annotation keys (`org.opencontainers.image.*`) as constants to avoid string duplication and typos.

**Important symbols / configuration**
- Build/provenance metadata: `AnnotationCreated`, `AnnotationAuthors`, `AnnotationSource`, `AnnotationRevision`, `AnnotationVersion`
- Documentation/discovery: `AnnotationURL`, `AnnotationDocumentation`
- Distribution metadata: `AnnotationVendor`, `AnnotationLicenses`
- Reference/layout-specific key: `AnnotationRefName` (noted as valid on descriptors in `index.json`)
- Base image lineage: `AnnotationBaseImageDigest`, `AnnotationBaseImageName`

**Dependencies**
- None (pure constants in `v1` package).

**Integration role**
Used by manifest/index/descriptor annotation maps across OCI image creation, tagging, and tooling interoperability.

**Risks**
- Misuse of `AnnotationRefName` outside layout descriptor context.
- Invalid value formats (RFC3339, SPDX, digest/reference expectations) are not enforced here.

**Study notes**
Treat this file as the vocabulary source for OCI metadata; validation must happen in calling code.

---

### `config.go`
**Purpose**
Defines OCI image config model: runtime defaults, root filesystem identity, and build history.

**Important symbols / configuration**
- `ImageConfig`: container runtime defaults (`User`, `Env`, `Entrypoint`, `Cmd`, `WorkingDir`, `Volumes`, `ExposedPorts`, `Labels`, `StopSignal`)
- Legacy compatibility: `ArgsEscaped` (deprecated for new builders)
- `RootFS`: `Type` + ordered `DiffIDs []digest.Digest`
- `History`: metadata per build step (`Created`, `CreatedBy`, `Author`, `Comment`, `EmptyLayer`)
- `Image`: top-level config object combining `Platform`, `Config`, `RootFS`, `History`, plus `Created`/`Author`

**Dependencies**
- `time.Time` for timestamps.
- `github.com/opencontainers/go-digest` for content-addressed layer IDs.
- `Platform` type from same package (`descriptor.go`).

**Integration role**
Backs OCI config blob media type (`application/vnd.oci.image.config.v1+json`) consumed by runtimes/builders to instantiate containers and verify layer chain identity.

**Risks**
- `DiffIDs` ordering is critical; wrong order breaks rootfs reproducibility.
- `Created` pointers can be nil; callers must handle absent timestamps.
- `ArgsEscaped` can cause command parsing/escaping mismatches if used incorrectly.

**Study notes**
Differentiate `RootFS.DiffIDs` (uncompressed content hashes) from manifest layer descriptors (compressed blobs).

---

### `descriptor.go`
**Purpose**
Defines the generic OCI content descriptor and platform tuple used to reference blobs/manifests.

**Important symbols / configuration**
- `Descriptor`: `MediaType`, `Digest`, `Size`, optional `URLs`, `Annotations`, inline `Data`, optional `Platform`, `ArtifactType`
- `Platform`: `Architecture`, `OS`, optional `OSVersion`, `OSFeatures`, `Variant`
- `DescriptorEmptyJSON`: canonical descriptor for `{}` blob (`MediaTypeEmptyJSON`, fixed sha256, size 2)

**Dependencies**
- `github.com/opencontainers/go-digest`
- `MediaTypeEmptyJSON` constant from `mediatype.go`

**Integration role**
Core reference object embedded in manifests/indexes and used for content resolution, verification, and multi-platform selection.

**Risks**
- `Digest`/`Size` mismatch invalidates content verification.
- Optional `Data` embedding can increase payload size and bypass expected fetch paths.
- `Platform` should only be set for manifest references; misuse may confuse platform resolution.

**Study notes**
`Descriptor` is the connective tissue of OCI objects; most validation pipelines start here.

---

### `index.go`
**Purpose**
Defines OCI image index (manifest list) structure for multi-platform images and artifact aggregation.

**Important symbols / configuration**
- Embeds `specs.Versioned` (schema version envelope)
- `MediaType`, optional `ArtifactType`
- `Manifests []Descriptor` (platform-specific targets)
- Optional `Subject *Descriptor` for associations
- `Annotations` map

**Dependencies**
- `github.com/opencontainers/image-spec/specs-go` for `Versioned`
- Local `Descriptor`

**Integration role**
Entry object for selecting per-platform manifests and linking related artifacts in registries/layouts.

**Risks**
- Empty/incorrect `Manifests` list breaks pull resolution.
- Incorrect `MediaType` or `Versioned` values can reduce compatibility.
- `Subject` semantics depend on consumers supporting OCI referrers-style linkage.

**Study notes**
Index is the multi-arch dispatch layer; descriptors must be platform-accurate.

---

### `layout.go`
**Purpose**
Defines OCI image layout filesystem constants and `oci-layout` file schema.

**Important symbols / configuration**
- Path/name constants: `ImageLayoutFile` (`oci-layout`), `ImageIndexFile` (`index.json`), `ImageBlobsDir` (`blobs`)
- Layout version constant: `ImageLayoutVersion = "1.0.0"`
- `ImageLayout` struct with `imageLayoutVersion` JSON field

**Dependencies**
- None.

**Integration role**
Used by on-disk OCI layout tooling (archive/export/import) to locate index and blob store.

**Risks**
- Hardcoded version/path assumptions can break compatibility with alternate layout versions or malformed archives.
- Callers must enforce actual directory/file presence; this file only defines names.

**Study notes**
This is the layout contract, not parser/validator logic.

---

### `manifest.go`
**Purpose**
Defines OCI image manifest structure that binds config and layer descriptors.

**Important symbols / configuration**
- Embeds `specs.Versioned`
- `MediaType`, optional `ArtifactType`
- `Config Descriptor` (config blob)
- `Layers []Descriptor` (ordered filesystem layers)
- Optional `Subject *Descriptor`
- `Annotations` map

**Dependencies**
- `github.com/opencontainers/image-spec/specs-go`
- Local `Descriptor`

**Integration role**
Primary pull/push document for container images and OCI artifacts; drives runtime layer download and config fetch.

**Risks**
- Layer order errors change final filesystem semantics.
- `Config` descriptor mismatch causes runtime setup failures.
- Artifact vs image semantics (`ArtifactType`, `Config` expectations) can be misapplied.

**Study notes**
Manifest is the executable assembly plan; descriptor correctness is critical.

---

### `mediatype.go`
**Purpose**
Central registry of OCI media type constants for descriptors, manifests, indexes, configs, and layer compression variants.

**Important symbols / configuration**
- Core document types: `MediaTypeDescriptor`, `MediaTypeImageIndex`, `MediaTypeImageManifest`, `MediaTypeImageConfig`, `MediaTypeLayoutHeader`, `MediaTypeEmptyJSON`
- Layer types: uncompressed/gzip/zstd (`MediaTypeImageLayer*`)
- Deprecated non-distributable layer types (`MediaTypeImageLayerNonDistributable*`) retained for compatibility

**Dependencies**
- None.

**Integration role**
Provides canonical MIME values used during serialization, registry exchange, validation, and dispatch logic.

**Risks**
- Wrong media type causes client/server incompatibility or misinterpretation.
- Deprecated non-distributable types may still appear; producers should avoid creating new ones.

**Study notes**
Use constants exclusively instead of literal strings to reduce interoperability bugs.

