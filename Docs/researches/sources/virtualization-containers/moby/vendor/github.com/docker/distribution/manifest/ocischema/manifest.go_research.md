# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/manifest/ocischema/manifest.go

Source group: `group-033291-944ef926ccf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/manifest/ocischema/builder.go`

**Purpose**
- Implements an OCI image manifest builder (`Builder`) that assembles config + layer descriptors and produces a `distribution.Manifest`.

**Important symbols / configuration**
- `Builder` fields:
  - `bs distribution.BlobService`: used to `Stat`/`Put` config blob.
  - `configJSON []byte`: raw image config payload.
  - `layers []distribution.Descriptor`: collected layer refs.
  - `annotations map[string]string`: OCI manifest annotations.
  - `mediaType string`: manifest media type (default `v1.MediaTypeImageManifest`).
- `NewManifestBuilder(...)`: deep-copies `configJSON`, initializes defaults.
- `SetMediaType(...)`: only accepts `""` or `application/vnd.oci.image.manifest.v1+json`.
- `Build(ctx)` flow:
  1. Create `Manifest{SchemaVersion:2, MediaType: mb.mediaType, Layers, Annotations}`.
  2. Hash config (`digest.FromBytes`), try `bs.Stat`.
  3. If missing (`ErrBlobUnknown`), upload via `bs.Put`.
  4. Force config descriptor media type to `v1.MediaTypeImageConfig` (workaround for `Put` returning octet-stream).
  5. Return `FromStruct(m)`.

**Dependencies**
- Docker Distribution interfaces (`ManifestBuilder`, `BlobService`, `Descriptor`, `Describable`).
- OCI media type constants from `opencontainers/image-spec`.
- Digest computation from `opencontainers/go-digest`.

**Integration role**
- Write-path component for constructing OCI image manifests before pushing/storing through distribution registry abstractions.

**Risks / edge cases**
- `References()` returns internal `mb.layers` slice directly; callers could mutate builder state.
- `annotations` map is not copied; external mutation after builder creation affects output.
- `SetMediaType("")` allows empty mediaType, which may reduce strictness/interoperability depending on downstream expectations.
- No explicit validation of layer descriptor media types/content consistency.

**Study notes**
- Key compatibility detail: explicit media type override after `Stat`/`Put`.
- `Build` is content-addressed on config bytes; same config avoids re-upload via `Stat`.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/manifest/ocischema/manifest.go`

**Purpose**
- Defines OCI manifest data model, (de)serialization, payload access, and schema registration for parsing OCI manifests in distribution.

**Important symbols / configuration**
- `SchemaVersion` var: `{SchemaVersion: 2, MediaType: v1.MediaTypeImageManifest}`.
- `init()`:
  - Registers parser via `distribution.RegisterManifestSchema(...)`.
  - Parser validates not-an-index (`validateManifest`), unmarshals into `DeserializedManifest`, returns descriptor (`Digest`, `Size`, media type).
- `Manifest` struct:
  - Embeds `manifest.Versioned`.
  - `Config distribution.Descriptor`, `Layers []distribution.Descriptor`, optional `Annotations`.
- `DeserializedManifest`:
  - Wraps `Manifest` + `canonical []byte`.
  - `FromStruct`: marshals using `json.MarshalIndent`.
  - `UnmarshalJSON`: stores original bytes and enforces mediaType is empty or OCI manifest type.
  - `MarshalJSON`: returns stored canonical bytes only (errors if unset).
  - `Payload`: returns OCI media type + canonical bytes.
- `validateManifest`:
  - Rejects documents containing `manifests` field (that indicates index/list, not single manifest).

**Dependencies**
- Distribution manifest registry and interfaces.
- OCI image-spec media types.
- Go JSON + digest library for payload descriptor generation.

**Integration role**
- Read-path and serialization core for OCI manifest handling in Docker Distribution:
  - Enables content-type-based dispatch.
  - Ensures OCI manifest vs OCI index distinction at decode time.

**Risks / edge cases**
- `FromStruct` uses indented JSON; byte representation may differ from other producers (affects digest/payload bytes, though self-consistent here).
- `MarshalJSON` errors if `canonical` is empty; callers must ensure initialization via unmarshal or `FromStruct`.
- `validateManifest` only checks `manifests` presence for index detection; broader semantic validation is not performed here.

**Study notes**
- Registration in `init()` is critical: without it, OCI manifest media type won’t be decoded through the distribution schema registry.
- `References()` always returns config first, then layers, matching dependency ordering expectations.

