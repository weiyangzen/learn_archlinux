# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/manifests/manifests.go

Source group: `group-035631-14cc53a2ae64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/manifests/errors.go`

**Purpose**
Defines package-level sentinel errors used by manifest-list/index operations.

**Important symbols**
- `ErrDigestNotFound`: canonical “instance digest missing” error for lookup helpers.
- `ErrManifestTypeNotSupported`: canonical “cannot parse/serialize this MIME type” error.

**Dependencies**
- Standard `errors` package only.

**Integration role**
- Used by higher-level methods in `manifests.go` (`findDocker`, `findOCIv1`, `FromBlob`, `Serialize`) and wrapped with context via `fmt.Errorf(...: %w)` so callers can use `errors.Is`.

**Risks / caveats**
- None significant in this file; behavior depends on consistent wrapping by callers.

**Study notes**
- Treat these as API contracts for callers doing typed error handling.


## `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/manifests/manifests.go`

**Purpose**
Implements a mutable abstraction (`List`) over two manifest-list formats at once:
- Docker Schema 2 manifest list (`manifest.Schema2List`)
- OCI image index (`v1.Index`)

The implementation keeps both representations in sync where possible, then parses/serializes to either MIME type.

**Important symbols / configuration**
- `type List` interface: full mutation/query API for instances, platform fields, annotations, artifact metadata, subject, serialization.
- `type list struct { docker ...; oci ... }`: dual in-memory backing stores.
- `Create()`: initializes typed empty Docker + OCI containers (`SchemaVersion:2`, default media types).
- `FromBlob([]byte)`: detects MIME via `manifest.GuessMIMEType`, parses one format, populates the other.
- `Serialize(mimeType string)`: outputs Docker/OCI/auto.
- `preferOCI()`: auto-selection policy when MIME type is unspecified.
- `findDocker` / `findOCIv1`: digest-based lookup helpers returning `ErrDigestNotFound` wrapped.
- MIME-type constants:
  - `manifest.DockerV2ListMediaType`
  - `v1.MediaTypeImageIndex`

**Dependencies**
- Stdlib: `encoding/json`, `errors`, `fmt`, `maps`, `os`, `slices`, `strings`
- OCI: `github.com/opencontainers/go-digest`, `github.com/opencontainers/image-spec/specs-go/v1`
- Podman/image libs: `go.podman.io/image/v5/manifest`, `go.podman.io/common/internal`

**Integration role**
- Core adapter layer for Podman/common code that must manipulate multi-arch manifests without forcing callers to manually handle Docker-vs-OCI differences.
- Preserves format-specific fields:
  - OCI-only: index/descriptor annotations, artifact type, subject, descriptor data.
  - Docker-only: platform `Features`.

**Risks / caveats**
- Dual-state sync complexity: some setters update both stores (`SetOS`, `SetURLs`), others intentionally only one format (`SetFeatures`, `SetAnnotations`, `SetArtifactType`), so behavior depends on eventual serialization format.
- `SetMediaType` updates OCI descriptor only; Docker descriptor media type can diverge if Docker serialization is later requested.
- `SetAnnotations` merges (`maps.Copy`) into existing map rather than replace; callers expecting overwrite must clear first.
- `sliceToMap([]"k=v")` silently accepts malformed entries (`"k"` -> empty value) and later duplicates overwrite earlier keys.
- `Remove` returns wrapped `os.ErrNotExist` when no match; callers should use `errors.Is`.

**Study notes**
- Key design pattern: normalize mutations into OCI as primary read path for many getters (`OS`, `Architecture`, etc.), with Docker maintained for compatibility.
- Auto serialization rule (`mimeType == ""`): prefer OCI if OCI-only data exists; prefer Docker only for empty-list edge case or when Docker-only `Features` are present.
- Nil/empty normalization is deliberate (e.g., clearing empty slices/maps to `nil`) to keep encoded JSON cleaner and semantically precise.

