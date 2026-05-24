# Research: sources/virtualization-containers/moby/vendor/github.com/docker/distribution/manifest/manifestlist/manifestlist.go

Source group: `group-033290-bf309a377115`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/docker/distribution/manifest/manifestlist/manifestlist.go`

**Purpose**
- Implements Docker manifest list / OCI image index parsing, validation, construction, and schema registration.
- Bridges raw JSON bytes with `distribution.Manifest` behavior plus descriptor metadata (digest/size/media type).

**Important Symbols / Configuration**
- `MediaTypeManifestList`: Docker manifest list media type constant.
- `SchemaVersion`, `OCISchemaVersion`: prefilled `manifest.Versioned` values for Docker and OCI index forms.
- `init()`:
  - Registers parsers via `distribution.RegisterManifestSchema(...)` for:
    - Docker list: `application/vnd.docker.distribution.manifest.list.v2+json`
    - OCI index: `v1.MediaTypeImageIndex`
  - Enforces media-type expectations and computes digest from original bytes.
- Data models:
  - `PlatformSpec`: platform targeting fields (`architecture`, `os`, optional variant/features).
  - `ManifestDescriptor`: descriptor + `Platform`.
  - `ManifestList`: top-level index/list (`Versioned`, `Manifests`).
  - `DeserializedManifestList`: `ManifestList` + preserved canonical JSON bytes.
- Constructors:
  - `FromDescriptors(...)`: infers output media type from first descriptor (`v1.MediaTypeImageManifest` => OCI index, else Docker list).
  - `FromDescriptorsWithMediaType(...)`: explicit media type (primarily test-oriented).
- Serialization behavior:
  - `UnmarshalJSON`: stores exact input bytes in `canonical`, then unmarshals struct.
  - `MarshalJSON`: returns preserved `canonical` only; errors if not initialized.
  - `Payload()`: returns media type (defaults empty to OCI index) and canonical bytes.
- Validation helper:
  - `validateIndex(...)`: rejects documents containing manifest-only fields (`config`, `layers`) when parsing index.

**Dependencies**
- Internal distribution stack:
  - `github.com/docker/distribution`
  - `github.com/docker/distribution/manifest`
- OCI/image types:
  - `github.com/opencontainers/image-spec/specs-go/v1`
- Content digest:
  - `github.com/opencontainers/go-digest`
- Standard libs: `encoding/json`, `errors`, `fmt`.

**Integration Role**
- Acts as vendored schema adapter in Moby: when registry/client code encounters manifest list or OCI index media types, this file provides registration and concrete implementation.
- Supplies reference extraction (`References`) so higher-level code can resolve dependent platform manifests.
- Preserves canonical bytes for digest stability and payload transmission.

**Risks / Edge Cases**
- `FromDescriptors(...)` infers media type from only the first descriptor; mixed descriptor media types may produce inconsistent output.
- `MarshalJSON` fails if `canonical` not initialized (strict canonical-first contract).
- `Payload()` treats empty `MediaType` as OCI index, which may differ from caller expectations for Docker list defaults.
- `validateIndex` only checks `config`/`layers`; malformed-but-manifest-like documents without those fields could pass this specific guard.
- `init()` panics on schema registration failure (startup-fail behavior).

**Study Notes**
- Key distinction: Docker manifest list and OCI index share structure but differ in media-type semantics and validation rules.
- Canonical-byte preservation is central: digest and emitted JSON fidelity depend on original/raw bytes, not re-marshaled struct output.
- Good follow-up reading: where `RegisterManifestSchema` dispatches parse logic and where `References()` output is consumed for pull/push resolution.

