# Research: sources/virtualization-containers/buildah/pkg/manifests/compat.go

Source group: `group-027295-536cdb862e99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/pkg/manifests/compat.go`

**Purpose**
- Compatibility shim for deprecated `buildah/pkg/manifests` package.
- Preserves old import paths while forwarding all behavior to `go.podman.io/common/pkg/manifests`.
- Explicitly signals migration target: new code should import common package directly.

**Important symbols / configuration**
- `type List = manifests.List`
  - Type alias (not wrapper), so callers get the exact upstream type.
- Error aliases:
  - `ErrDigestNotFound`
  - `ErrManifestTypeNotSupported`
- Forwarding functions:
  - `Create() List` → `manifests.Create()`
  - `FromBlob([]byte) (List, error)` → `manifests.FromBlob([]byte)`

**Dependencies**
- Single dependency: `go.podman.io/common/pkg/manifests`.
- No local logic, parsing, state, or config knobs.

**Integration role**
- Acts as a migration bridge for downstream code still importing Buildah’s old manifests package.
- Minimizes breakage by keeping API shape stable via aliases and thin pass-throughs.
- Centralizes deprecation message in source comments.

**Risks**
- Hidden coupling to upstream API stability: if `common/pkg/manifests` changes signatures/types/errors, this shim breaks or changes behavior transitively.
- Deprecation can mask technical debt: consumers may delay migration because compatibility layer still works.
- Import-path confusion (`github.com/containers/common/...` in comments vs `go.podman.io/common/...` in code) may cause minor onboarding friction.

**Study notes**
- This file contains no business logic; behavioral analysis should focus on `go.podman.io/common/pkg/manifests`.
- Useful as an indicator of repository migration patterns: alias-based compatibility with minimal maintenance surface.


