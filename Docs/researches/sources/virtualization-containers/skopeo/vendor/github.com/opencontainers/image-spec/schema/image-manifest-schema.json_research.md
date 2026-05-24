# Research: sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/image-manifest-schema.json

Source group: `group-037369-e5952adfc98d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/LICENSE`
- **Purpose**: Declares Apache License 2.0 terms for this vendored OCI schema package.
- **Important terms**: Broad copyright/patent grant, redistribution conditions (`LICENSE` + notices + modification marking), patent-termination-on-litigation, warranty/liability disclaimer.
- **Dependencies/Integration role**: Legal dependency for downstream redistribution of `skopeo` vendor contents.
- **Risks**: Compliance risk if redistributors omit required notices or mishandle NOTICE/attribution obligations.
- **Study notes**: Track this as third-party license metadata; no runtime behavior impact.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/config-schema.json`
- **Purpose**: JSON Schema (draft-04) for OCI image config objects.
- **Important symbols/configuration**: Required `architecture`, `os`, `rootfs`; `rootfs.type` must be `"layers"`; nullable `Entrypoint`/`Cmd`/`Volumes`/`Labels`; env is string array.
- **Dependencies**: `$ref` to `defs.json` for shared numeric/map/base64 definitions.
- **Integration role**: Used by schema validator to enforce structure of OCI config blobs.
- **Risks**: `os.version`/`os.features` are literal dotted property names (intentional in OCI JSON, but easy to mishandle in typed mappings).
- **Study notes**: Compare with `v1.Image` Go struct to see what schema checks vs type-unmarshal checks.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/content-descriptor.json`
- **Purpose**: Schema for OCI content descriptors.
- **Important symbols/configuration**: Required `mediaType`, `size`, `digest`; optional `urls`, embedded `data` (base64), `artifactType`, `annotations`.
- **Dependencies**: References `defs-descriptor.json` and `defs.json`.
- **Integration role**: Reused by manifest/index schemas for config/layer/subject descriptors.
- **Risks**: Permits embedded `data`; consumers must handle trust/size implications separately.
- **Study notes**: Central contract object in OCI graphs; important for cross-file consistency.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/defs-descriptor.json`
- **Purpose**: Descriptor-specific shared definitions.
- **Important symbols/configuration**: Regex constraints for `mediaType` and `digest`; `urls` requires URI format; `annotations` maps to string-string map.
- **Dependencies**: `annotations` delegates to `defs.json#/definitions/mapStringString`.
- **Integration role**: Normalizes descriptor field validation across manifest/index/descriptor schemas.
- **Risks**: Regex/format validation strictness can reject borderline nonconformant producer output.
- **Study notes**: Good file to inspect when debugging media type/digest validation failures.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/defs.json`
- **Purpose**: Global reusable primitive definitions for OCI schemas.
- **Important symbols/configuration**: Integer ranges (`int8..int64`, `uint8..uint64`), nullable pointer-like oneOf types, `base64`, map helpers (`mapStringString`, `mapStringObject`).
- **Dependencies**: Base dependency consumed by most schema files.
- **Integration role**: Reduces duplication and enforces common numeric/map semantics.
- **Risks**: Large numeric maxima are approximated to JSON-safe bounds; behavior depends on JSON parser number handling.
- **Study notes**: `patternProperties` maps allow arbitrary non-empty keys, so higher-level semantic constraints must be external.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/doc.go`
- **Purpose**: Package doc declaration for `schema`.
- **Important symbols/configuration**: States scope: OCI media types, schema definitions, validation functions.
- **Dependencies/Integration role**: Go doc-only file; no runtime logic.
- **Risks**: None technical.
- **Study notes**: Entry point for package intent.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/error.go`
- **Purpose**: Legacy syntax-error wrapper with line/column extraction.
- **Important symbols/configuration**: `SyntaxError` struct, `WrapSyntaxError(io.Reader, error)`.
- **Dependencies**: `encoding/json` syntax error type, buffered byte scan for offset-to-line/col conversion.
- **Integration role**: Deprecated path; comments indicate validator no longer returns this type.
- **Risks**: Potential off-by-one expectations (`line` starts at 0, column logic resets to 1 on newline); deprecated API may confuse consumers.
- **Study notes**: Mostly compatibility baggage; likely safe to ignore unless maintaining older call sites.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/image-index-schema.json`
- **Purpose**: Schema for OCI image index (multi-platform manifest list).
- **Important symbols/configuration**: Required `schemaVersion=2` and `manifests`; optional `mediaType`, `artifactType`, `subject`, top-level `annotations`; per-manifest platform requires `architecture` + `os`.
- **Dependencies**: Uses `defs-descriptor.json`, `defs.json`, and `content-descriptor.json`.
- **Integration role**: Validates index documents and nested descriptor/platform objects.
- **Risks**: Platform fields like `os.version`/`os.features` again use dotted property names; client mapping must preserve exact JSON keys.
- **Study notes**: Key schema for multi-arch image resolution paths.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/image-layout-schema.json`
- **Purpose**: Schema for `oci-layout` file content.
- **Important symbols/configuration**: Requires `imageLayoutVersion` and constrains it to `"1.0.0"`.
- **Dependencies**: Standalone draft-04 schema.
- **Integration role**: Layout header validation for OCI image layout directories.
- **Risks**: Hard enum may reject future layout versions unless schema/vendor updates.
- **Study notes**: Small but version-gating critical.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/image-manifest-schema.json`
- **Purpose**: Schema for OCI image manifest.
- **Important symbols/configuration**: Required `schemaVersion=2`, `config`, `layers`; `layers` must have `minItems: 1`; optional `mediaType`, `artifactType`, `subject`, `annotations`.
- **Dependencies**: Reuses `content-descriptor.json` and descriptor defs.
- **Integration role**: Core validation for image manifests in pull/push/copy flows.
- **Risks**: Schema-level validity does not guarantee semantic pullability (e.g., reachable blobs, digest availability).
- **Study notes**: Distinguish schema checks from registry/content integrity checks.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/schema.go`
- **Purpose**: Binds OCI media types to embedded schema files and URL aliases; exposes schema FS.
- **Important symbols/configuration**: `Validator` media-type constants mapped from `specs-go/v1`; `specs` map (validator -> JSON filename); `specURLs` alias map; `//go:embed *.json`; `FileSystem()`.
- **Dependencies**: Go `embed`, `net/http`, OCI `specs-go/v1`.
- **Integration role**: Provides resources used by validator compiler and external callers needing in-memory schema files.
- **Risks**: Missing `specURLs` entry causes hard runtime error; map drift when adding new schema files is a maintenance hazard.
- **Study notes**: `specURLs` supports resolving `$ref`/IDs by multiple known URIs, not just filenames.

### `sources/virtualization-containers/skopeo/vendor/github.com/opencontainers/image-spec/schema/validator.go`
- **Purpose**: Main validation pipeline: optional media-type-specific prechecks + JSON Schema validation.
- **Important symbols/configuration**:
  - `type Validator string` with `Validate(io.Reader) error`.
  - `validateByMediaType` dispatch for config/descriptor/index/manifest.
  - `validateConfig`: enforces env entries match `^[^=]+=.*$`.
  - `validateDescriptor`: validates digest; ignores `digest.ErrDigestUnsupported`.
  - `validateSchema`: loads all embedded schemas, registers filename + URL aliases, compiles selected schema, validates parsed JSON.
  - Deprecated `ValidationError` retained but unused.
- **Dependencies**: `github.com/santhosh-tekuri/jsonschema/v6`, `opencontainers/go-digest`, `opencontainers/image-spec/specs-go/v1`.
- **Integration role**: Runtime contract enforcement for OCI JSON artifacts in consumers like `skopeo`.
- **Risks**:
  - Compiles schemas on each call (potential performance cost).
  - Alias map and embedded files must stay synchronized.
  - Unsupported digest algorithms are accepted in descriptor precheck (intentional permissiveness).
- **Study notes**: Validation combines structural schema checks with Go-struct unmarshalling checks, so failures may come from either stage.

