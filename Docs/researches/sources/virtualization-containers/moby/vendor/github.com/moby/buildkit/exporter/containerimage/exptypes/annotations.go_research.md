# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/exptypes/annotations.go

Source group: `group-033567-28d78d4e741a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [annotations.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/exptypes/annotations.go)
**Purpose**
Defines a typed model for exporter annotation keys and round-trip helpers to format/parse annotation strings used for image index/manifest metadata.

**Important symbols/config**
- `AnnotationIndex`, `AnnotationIndexDescriptor`, `AnnotationManifest`, `AnnotationManifestDescriptor`: allowed annotation scopes.
- `AnnotationKey{Type, Platform, Key}`: canonical structure.
- `AnnotationKey.String()`: emits `annotation...` key form; manifest types may include `[platform]`.
- `ParseAnnotationKey(...)`: parses via `keyAnnotationRegexp`; defaults empty type to `manifest`.

**Dependencies**
- `github.com/containerd/platforms` for platform parse/format.
- OCI platform type from `opencontainers/image-spec`.
- `pkg/errors` for wrapped/typed errors.

**Integration role**
Acts as normalization boundary between raw metadata keys and typed annotation handling in container image exporter codepaths.

**Risks**
- `AnnotationKey.String()` panics on unknown `Type`; unsafe if caller passes unchecked values.
- Parsing accepts non-empty key with `(\S+)`; whitespace disallowed, but many symbols are allowed, so downstream consumers must validate semantic meaning.
- Empty type in input silently maps to `manifest`, which may hide caller intent mistakes.

**Study notes**
- Check callers for user-input exposure before `String()` to ensure no panic path.
- Verify which components expect default-to-`manifest` behavior.

---

### [keys.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/exptypes/keys.go)
**Purpose**
Central registry of supported image exporter option keys (`ImageExporterOptKey`) and their intended value types/semantics.

**Important symbols/config**
- Push/name/store behavior: `OptKeyName`, `OptKeyPush`, `OptKeyPushByDigest`, `OptKeyStore`.
- Registry/runtime behavior: `OptKeyInsecure`, `OptKeyUnpack`.
- Naming variants: `OptKeyDanglingPrefix`, `OptKeyDanglingEmptyOnly`, `OptKeyNameCanonical`.
- OCI/attestation/media behavior: `OptKeyOCITypes`, `OptKeyOCIArtifact`, `OptKeyForceInlineAttestations`, `OptKeyPreferNondistLayers`.
- Reproducibility/compression: `OptKeySourceDateEpoch`, `OptKeyLayerCompression`, `OptKeyForceCompression`, `OptKeyCompressionLevel`, `OptKeyRewriteTimestamp`.

**Dependencies**
- Reuses shared `commonexptypes.OptKeySourceDateEpoch`.

**Integration role**
Provides stable string contracts for exporter configuration parsing/validation in higher layers.

**Risks**
- String key typo: `"danging-name-empty-only"` (missing `l` in “dangling”) is API-significant; fixing would be breaking, so compatibility handling is important.
- Type expectations are comment-only here; actual runtime validation must exist elsewhere.

**Study notes**
- Confirm where each key is parsed and whether invalid combinations (e.g., `estargz` without OCI media types) are enforced.

---

### [parse.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/exptypes/parse.go)
**Purpose**
Parses platform metadata for exporter outputs and resolves platform-scoped metadata keys.

**Important symbols/config**
- `ParsePlatforms(meta)`:
  - Primary path: parse `refs.platforms` (`ExporterPlatformsKey`) JSON into `Platforms`.
  - Validation: non-empty platform list, non-empty `ID`, required `OS` + `Architecture`.
  - Normalization via `platforms.Normalize`.
  - Fallback path: derive single platform from `containerimage.config` or default platform.
- `ParseKey(meta, key, p)`:
  - Looks up `${key}/${platformID}` first, then global `key`.

**Dependencies**
- `encoding/json`, `containerd/platforms`, OCI image/platform structs, `pkg/errors`.

**Integration role**
Bridges raw exporter metadata to normalized platform model used by multi-platform export and per-platform key selection.

**Risks**
- Behavior differs by metadata presence: malformed `refs.platforms` hard-fails even if fallback data exists.
- If image config has only one of OS/architecture, returns explicit error (good strictness, but can break partial producers).
- `ParseKey` silent `nil` return on missing key can mask upstream metadata production bugs if callers do not assert presence.

**Study notes**
- Review provenance/metadata producers for guaranteed `refs.platforms` shape.
- Audit caller handling of `nil` from `ParseKey`.

---

### [types.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/exporter/containerimage/exptypes/types.go)
**Purpose**
Defines shared exporter metadata key constants and core lightweight types for platform and inline-cache exchange.

**Important symbols/config**
- Metadata key constants: digest/name/config/descriptor/base-config/platform list keys.
- `KnownRefMetadataKeys`: keys that may be platform-suffixed.
- `Platforms`, `Platform{ID, Platform}`: normalized platform index structure.
- `InlineCacheEntry`, `InlineCache` function type for deferred cache retrieval.

**Dependencies**
- `context`, `solver/result`, OCI platform types.

**Integration role**
Acts as foundational contract module referenced by parsing/annotation/export logic to keep metadata key names and typed payloads consistent.

**Risks**
- `KnownRefMetadataKeys` is an allowlist; missing additions can cause platform-specific metadata to be ignored.
- String constants are cross-component contracts; drift across producer/consumer modules can cause subtle metadata lookup failures.

**Study notes**
- Trace all writes/reads of these constant keys to confirm end-to-end consistency.
- Confirm how `InlineCache` lifecycle/errors are handled by exporter orchestration.

