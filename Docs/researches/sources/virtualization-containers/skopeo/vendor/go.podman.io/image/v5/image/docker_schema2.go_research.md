# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/image/docker_schema2.go

Source group: `group-037480-ac0e2e16ca54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/image/docker_schema2.go`

- **Purpose**: Public re-export of schema2 empty-layer constants from `internal/image`, keeping compatibility at `image` package boundary without duplicating data.
- **Important symbols/configuration**:
  - `var GzippedEmptyLayer = image.GzippedEmptyLayer`
  - `const GzippedEmptyLayerDigest = image.GzippedEmptyLayerDigest`
  - Comment documents provenance (Docker schema1 config builder behavior) and rationale for preserving embedded timestamp.
- **Dependencies**:
  - `go.podman.io/image/v5/internal/image` only.
- **Integration role**:
  - Provides canonical empty-layer blob + digest for callers that need deterministic layer placeholders in schema2 workflows.
  - Acts as a thin API shim between external package users and internals.
- **Risks**:
  - Any internal change to blob bytes or digest is externally observable and may affect cache/dedup/signature expectations.
  - `var` alias (not copied bytes) means mutability concerns if internal value type permits mutation.
- **Study notes**:
  - Track where these constants are consumed in manifest/config generation to understand compatibility guarantees.
  - Verify whether callers rely on exact historical Docker gzip metadata behavior.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/image/sourced.go`

- **Purpose**: Public constructors that lift `ImageSource`/`UnparsedImage` into parsed image abstractions while delegating implementation to `internal/image`.
- **Important symbols/configuration**:
  - `FromSource(ctx, sys, src) (types.ImageCloser, error)`
    - Transfers lifecycle ownership of `src` to returned `ImageCloser`.
    - Handles manifest-list inputs by keeping list in `.Manifest()` and resolving single-instance data for other methods.
    - Explicit warning: do signature verification on `UnparsedImage` path first.
  - `FromUnparsedImage(ctx, sys, unparsed) (types.Image, error)`
    - Similar manifest-list behavior, but no closer ownership transfer; depends on underlying source lifetime.
- **Dependencies**:
  - `context`
  - `go.podman.io/image/v5/internal/image`
  - `go.podman.io/image/v5/types`
- **Integration role**:
  - Main entry points for higher-level tooling to obtain normalized `types.Image` behavior regardless of transport/manifest form.
  - Encodes security/lifecycle guidance in API docs.
- **Risks**:
  - Misuse of `FromSource` ownership semantics can lead to double-close or use-after-close patterns.
  - Skipping the documented signature-verification flow can create trust-policy bypasses in callers.
  - Manifest-list transparency may hide platform-selection details from inattentive consumers.
- **Study notes**:
  - Follow `internal/image.FromSource` and `FromUnparsedImage` for platform resolution and manifest-instance selection logic.
  - Review call sites for correct verification ordering and close discipline.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/image/unparsed.go`

- **Purpose**: Public-facing unparsed-image helpers and type exposure, including a wrapper that overrides reported reference while preserving underlying manifest validation semantics.
- **Important symbols/configuration**:
  - `type UnparsedImage = image.UnparsedImage` (type alias, not new type).
  - `UnparsedInstance(src, instanceDigest)` delegates creation to internals; enforces manifest digest validation against explicit digest or reference-implied digest.
  - `unparsedWithRef` embeds `private.UnparsedImage` and overrides `Reference()`.
  - `UnparsedInstanceWithReference(wrappedInstance, replacementRef)` returns wrapped instance with replaced outward reference.
- **Dependencies**:
  - `github.com/opencontainers/go-digest`
  - `go.podman.io/image/v5/internal/image`
  - `go.podman.io/image/v5/internal/private`
  - `go.podman.io/image/v5/internal/unparsedimage`
  - `go.podman.io/image/v5/types`
- **Integration role**:
  - Bridges public and internal unparsed-image representations.
  - Supports policy/signature workflows that need image bytes from one source but reference identity from another (e.g., local data checked against remote policy context).
- **Risks**:
  - Reference substitution can confuse provenance tracking if callers assume `Reference()` matches retrieval origin.
  - Security-sensitive code must understand that digest validation still keys off original wrapped instance context, not replacement reference.
  - Alias type exposure tightly couples public API to internal shape/evolution.
- **Study notes**:
  - Inspect `internal/unparsedimage.FromPublic` and `private.UnparsedImage` contract to confirm invariants preserved by wrapping.
  - Audit signature-policy call paths that consume `Reference()` to ensure intended trust semantics.

