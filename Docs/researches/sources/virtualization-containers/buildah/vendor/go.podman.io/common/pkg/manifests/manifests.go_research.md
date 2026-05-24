# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/manifests/manifests.go

Source group: `group-027922-9cd98abdba0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/manifests/errors.go`

- **Purpose**
  - Defines package-level sentinel errors for manifest-list/index operations so callers can branch on known failure modes.

- **Important symbols**
  - `ErrDigestNotFound`: used when a digest lookup in manifest entries fails.
  - `ErrManifestTypeNotSupported`: used when parsing/serializing an unsupported manifest MIME type.

- **Dependencies**
  - Standard library `errors` only.

- **Integration role**
  - These errors are wrapped by functions in `manifests.go` (`findDocker`, `findOCIv1`, `FromBlob`, `Serialize`) and intended for `errors.Is` checks by upstream callers.

- **Risks / caveats**
  - Errors are often wrapped with contextual `fmt.Errorf(... %w ...)`, so exact string matching is brittle; use `errors.Is`.
  - `ErrDigestNotFound` and `os.ErrNotExist` are both used in this package for “missing entry” semantics, which can create subtle handling differences.

- **Study notes**
  - Track where each sentinel is wrapped to understand caller-facing behavior consistency.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/manifests/manifests.go`

- **Purpose**
  - Implements a unified mutable abstraction (`List`) over two manifest-list formats:
  - Docker schema2 manifest list (`manifest.Schema2List`)
  - OCI image index (`v1.Index`)
  - Keeps both in-memory representations synchronized and supports parse/edit/serialize workflows.

- **Important symbols/configuration**
  - `type List interface`: full API for add/remove/update/query/serialize.
  - `type list struct { docker; oci }`: dual backing stores.
  - `Create()`: initializes defaults (`SchemaVersion:2`, Docker list media type, OCI index media type).
  - `AddInstance(...)`: adds descriptor to both formats; normalizes empty OCI platform to `nil`; parses annotation `[]string` via `sliceToMap`.
  - `Remove(...)`: removes from both stores; returns wrapped `os.ErrNotExist` if no match.
  - `findDocker` / `findOCIv1`: internal digest lookup helpers returning wrapped `ErrDigestNotFound`.
  - OCI-only fields handled through pointer-or-index APIs:
  - `Set/Clear/Annotations`, `Set/ArtifactType`, `SetSubject/Subject`.
  - Docker-only field:
  - `SetFeatures/Features` (`Platform.Features`).
  - `FromBlob(...)`: MIME detection + decode from Docker or OCI, then backfills the other representation.
  - `preferOCI()`: auto format choice when serializing with empty MIME.
  - `Serialize(mimeType)`: explicit or inferred encoding; errors on unsupported type.
  - `Instances()`: digest list from OCI manifests.

- **Dependencies**
  - Stdlib: `encoding/json`, `errors`, `fmt`, `maps`, `os`, `slices`, `strings`.
  - OCI libs: `github.com/opencontainers/go-digest`, `image-spec/specs-go/v1`.
  - Podman/image internals: `go.podman.io/image/v5/manifest`, `go.podman.io/common/internal` (deep-copy subject descriptor).

- **Integration role**
  - Central adapter layer for tooling that must read/write multi-arch image references independent of Docker vs OCI wire format.
  - Provides compatibility translation at ingest (`FromBlob`) and emit (`Serialize`) boundaries while exposing one mutation API.

- **Risks / caveats**
  - **Dual-state consistency risk**: most setters mutate both stores; any missed field mapping can drift representations.
  - **Asymmetric field support**: OCI-only (`annotations`, `artifactType`, `subject`, `data`) and Docker-only (`features`) can be lost or force format preference behavior.
  - **Annotation parser edge cases**: `sliceToMap` uses `strings.Cut(spec, "=")` and ignores missing `=` error path; malformed entries become `key -> ""`.
  - **Error-type inconsistency**: not-found can surface as wrapped `os.ErrNotExist` (`Remove`) or wrapped `ErrDigestNotFound` (`find*` paths).
  - **Format auto-selection subtlety**: `preferOCI` defaults to OCI when manifests exist and no Docker-only data; callers expecting Docker must pass explicit MIME.
  - **Copy semantics**: many getters clone slices/maps (good), but callers relying on pointer identity should not.

- **Study notes**
  - Focus on conversion fidelity in `FromBlob` and `Serialize` for round-trip behavior.
  - Verify how upstream callers handle mixed not-found errors (`errors.Is(..., os.ErrNotExist)` vs `ErrDigestNotFound`).
  - Review `preferOCI` policy against registry/client expectations where default media type matters.

