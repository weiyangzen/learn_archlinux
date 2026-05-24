# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/manifest/schema2/manifest.go

Source group: `group-033292-c7a6914cc851`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/manifest/schema2/builder.go`

**Purpose**
- Implements a schema2 manifest builder that assembles config + layer descriptors into a final Docker v2 manifest.
- Ensures the config blob exists in the backing `BlobService` before returning a manifest object.

**Important symbols / configuration**
- `type builder`
  - `bs distribution.BlobService`: registry blob backend used for `Stat`/`Put`.
  - `configMediaType string`: expected config mediatype (explicitly re-applied after blob ops).
  - `configJSON []byte`: raw config bytes copied on builder creation.
  - `dependencies []distribution.Descriptor`: appended references (typically layers).
- `NewManifestBuilder(...)`
  - Defensive copy of `configJSON` to avoid caller-side mutation.
- `Build(ctx)`
  - Creates `Manifest{Versioned: SchemaVersion, Layers: ...}`.
  - Computes `configDigest := digest.FromBytes(configJSON)`.
  - `bs.Stat` fast-path if blob already exists.
  - On `ErrBlobUnknown`, uploads via `bs.Put`.
  - Rewrites `m.Config.MediaType` after both `Stat` and `Put` due to `Put` returning `application/octet-stream`.
  - Returns `FromStruct(m)` (`DeserializedManifest`).
- `AppendReference(d distribution.Describable)` adds layer/reference descriptor.
- `References()` returns current dependency slice.

**Dependencies**
- `context` for cancellation/deadline propagation.
- `github.com/docker/distribution` interfaces/types (`BlobService`, `Descriptor`, errors, builder/manifest interfaces).
- `github.com/opencontainers/go-digest` for deterministic digest from config bytes.
- Relies on local `Manifest`, `SchemaVersion`, `FromStruct` from `schema2`.

**Integration role**
- Writer-side path in registry/image tooling: used when publishing schema2 manifests.
- Bridges manifest assembly with blob persistence so registry can resolve config digest reference.

**Risks / edge cases**
- `References()` returns internal slice directly (caller could mutate underlying data).
- `Build` always sets config media type manually; correctness depends on this workaround remaining aligned with blob service behavior.
- No validation of dependency media types/order; assumes caller correctness.
- Canonical output digest sensitivity is delegated to `FromStruct` JSON form.

**Study notes**
- Compare with OCI manifest builder behavior for media type handling and canonicalization.
- Check whether callers treat `builder` as single-use; concurrent use would race on `dependencies`.
- Inspect `BlobService.Put/Stat` contracts to confirm descriptor normalization behavior.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/manifest/schema2/manifest.go`

**Purpose**
- Defines Docker distribution schema2 manifest model, (de)serialization wrapper, and schema registration hook for manifest parsing.
- Provides canonical payload access used for digest/content-addressing workflows.

**Important symbols / configuration**
- Media type constants:
  - `MediaTypeManifest`, `MediaTypeImageConfig`, `MediaTypePluginConfig`,
  - `MediaTypeLayer`, `MediaTypeForeignLayer`, `MediaTypeUncompressedLayer`.
- `SchemaVersion` preset (`schemaVersion: 2`, `mediaType: MediaTypeManifest`).
- `init()`
  - Registers parser with `distribution.RegisterManifestSchema`.
  - Parses bytes into `DeserializedManifest`, computes descriptor digest/size/mediaType.
  - Panics on registration failure (startup-fail-fast).
- `type Manifest`
  - Embeds `manifest.Versioned`.
  - `Config distribution.Descriptor`, `Layers []distribution.Descriptor`.
  - `References()` returns config + layers.
  - `Target()` returns config descriptor.
- `type DeserializedManifest`
  - Wraps `Manifest` and stores `canonical []byte`.
  - `FromStruct` marshals JSON (indented) and stores canonical bytes.
  - `UnmarshalJSON` copies original bytes, unmarshals, validates `mediaType`.
  - `MarshalJSON` returns stored canonical bytes or error if missing.
  - `Payload()` returns `(mediaType, canonicalBytes, nil)`.

**Dependencies**
- Stdlib: `encoding/json`, `errors`, `fmt`.
- Distribution packages:
  - `distribution` interfaces + schema registration.
  - `manifest.Versioned`.
- `go-digest` for digest-from-payload in registration function.

**Integration role**
- Central schema2 type used by registry/client components for parse/validate/reference traversal.
- Registration enables content-type-driven manifest decoding in shared distribution machinery.
- `Payload()` and canonical storage support reproducible hashing/signature-related flows.

**Risks / edge cases**
- `FromStruct` uses `json.MarshalIndent`; byte representation may differ from compact encoders, affecting digest if not consistently used.
- `MarshalJSON` errors when `canonical` uninitialized (object built improperly or partially initialized).
- Validation checks only top-level `mediaType`; does not enforce deeper descriptor/media-type constraints.
- `init()` panic can terminate process if duplicate/failed registration occurs.

**Study notes**
- Verify where digest is computed in call chain: raw uploaded bytes vs `FromStruct` output.
- Review how strictly downstream code validates `Config`/`Layers` descriptors (size, digest format, media types).
- Compare schema2 registration and canonicalization with OCI manifest handling for interoperability nuances.

