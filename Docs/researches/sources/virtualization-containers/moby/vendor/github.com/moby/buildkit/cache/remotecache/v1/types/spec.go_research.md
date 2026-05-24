# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/v1/types/spec.go

Source group: `group-033544-46725e124999`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/v1/types/doc.go`

**Purpose**
- Package-level format documentation for BuildKit remote/distributable cache import metadata (`cacheimporttypes`).
- Defines the conceptual wire format: OCI image index + one cache config blob (`application/vnd.buildkit.cacheconfig.v0`) + cache layer descriptors.

**Important symbols / configuration**
- Declares expected manifest composition and annotation requirements:
  - Layer descriptors should carry uncompressed digest annotation for dedupe during extraction.
  - Optional `buildkit/createdat` annotation preserves original timestamps.
- Documents cache config JSON layout:
  - `layers`: blob digests + parent linkage (`parent: -1` root sentinel).
  - `records`: cache-key graph with optional direct layer results, chained layer lists, and dependency links (`inputs`).

**Dependencies**
- No code-level imports; this is specification commentary consumed by humans and maintainers.
- References OCI image-index spec externally.

**Integration role**
- Serves as the normative guide for how `spec.go` structs map onto serialized cache config and how importers/exporters should interpret relationships.

**Risks / caveats**
- This is prose-only; drift risk if implementation changes but comments are not updated.
- Annotation key spelling/casing in prose (`buildkit/createdat`) must stay consistent with producer/consumer behavior elsewhere.

**Study notes**
- Treat this as the schema contract overview before reading parser/serializer code.
- Key mental model: records form a DAG of cache keys; layers form either parent-walked trees or explicit ordered chains.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/v1/types/spec.go`

**Purpose**
- Defines the Go data model for cache config v0 used in BuildKit remote cache import/export.

**Important symbols / configuration**
- `const CacheConfigMediaTypeV0 = "application/vnd.buildkit.cacheconfig.v0"`: media-type discriminator for cache config blobs.
- Core structs:
  - `CacheConfig { Layers, Records }`
  - `CacheLayer { Blob, ParentIndex, Annotations }`
  - `LayerAnnotations { MediaType, DiffID, Size, CreatedAt }`
  - `CacheRecord { Results, ChainedResults, Digest, Inputs }`
  - `CacheResult { LayerIndex, CreatedAt }`
  - `ChainedResult { LayerIndexes, CreatedAt }`
  - `CacheInput { Selector, LinkIndex }`
- JSON tags align with documented schema (`layers`, `chains`, `inputs`, etc.).

**Dependencies**
- `github.com/opencontainers/go-digest` for content-addressable digests.
- `time` for timestamp fields.

**Integration role**
- Typed schema boundary for marshaling/unmarshaling cache config payloads attached to OCI index manifests.
- Enables link resolution:
  - `ParentIndex` for parent-chain reconstruction.
  - `Inputs` + `LinkIndex` for record dependency graph.
  - `Results`/`ChainedResults` for layer materialization modes.

**Risks / caveats**
- Index-based references (`ParentIndex`, `LayerIndex`, `LayerIndexes`, `LinkIndex`) are fragile if arrays are reordered or malformed.
- `time.Time` fields without `omitempty` (`CreatedAt`) may serialize zero timestamps, which can create ambiguity if not validated.
- `omitempty` on slices can hide empty-vs-missing distinctions.

**Study notes**
- Verify importer validation paths for bounds-checking all indices.
- Compare JSON field naming/casing against producers to avoid subtle compatibility issues.
- Follow call sites that consume `CacheConfigMediaTypeV0` to see end-to-end negotiation and fallback behavior.

