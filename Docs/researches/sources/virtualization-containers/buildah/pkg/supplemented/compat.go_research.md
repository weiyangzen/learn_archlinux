# Research: sources/virtualization-containers/buildah/pkg/supplemented/compat.go

Source group: `group-027301-59da7c805d65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/pkg/supplemented/compat.go`

- **Purpose**
  - Compatibility shim for a deprecated package path.
  - Re-exports selected errors and a helper function while forwarding behavior to `go.podman.io/common/pkg/supplemented`.
  - Lets older code keep importing `pkg/supplemented` without changing call sites.

- **Important symbols / configuration**
  - `ErrDigestNotFound` → alias of `manifests.ErrDigestNotFound`.
  - `ErrBlobNotFound` → alias of `supplemented.ErrBlobNotFound`.
  - `Reference(...) types.ImageReference`:
    - Thin wrapper that directly calls `supplemented.Reference(...)`.
    - Parameters:
      - primary image reference (`types.ImageReference`)
      - supplemental references (`[]types.ImageReference`)
      - list-selection mode (`cp.ImageListSelection`)
      - instance digests (`[]digest.Digest`)

- **Dependencies**
  - `go.podman.io/common/pkg/manifests`
  - `go.podman.io/common/pkg/supplemented`
  - `go.podman.io/image/v5/copy` (as `cp`)
  - `go.podman.io/image/v5/types`
  - `github.com/opencontainers/go-digest`

- **Integration role**
  - Acts as an API bridge in Buildah source layout.
  - Maintains source compatibility for downstreams still importing this path.
  - Central logic is intentionally externalized; this file contains no behavior beyond aliasing/forwarding.

- **Risks**
  - **Deprecation drift**: if upstream signatures/errors change, this shim can break or expose mismatch.
  - **Path coupling**: strong reliance on specific `go.podman.io/*` module layout and versions.
  - **Hidden behavior changes**: runtime behavior fully depends on external package updates, not local code.

- **Study notes**
  - For actual semantics, read `go.podman.io/common/pkg/supplemented.Reference` and related error definitions.
  - Treat this file as migration scaffolding, not a business-logic source.

