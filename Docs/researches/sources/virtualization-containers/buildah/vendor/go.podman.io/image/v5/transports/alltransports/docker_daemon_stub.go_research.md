# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/transports/alltransports/docker_daemon_stub.go

Source group: `group-028004-9b478d41d1d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/transports/alltransports/alltransports.go`

- **Purpose**
  - Central “load all transports” package entrypoint: importing this package triggers registration of supported image transports via side-effect imports.
  - Provides parsing helpers from `transport:reference` strings into transport/ref objects.

- **Important symbols / configuration**
  - `init()`: registers `ostree` as a **stub transport** (`NewStubTransport("ostree")`) to preserve name recognition after removal.
  - `ParseImageName(imgName string) (types.ImageReference, error)`:
    - Splits on first `:`.
    - Validates transport existence with `transports.Get`.
    - Delegates parsing to `transport.ParseReference(...)`.
  - `TransportFromImageName(imageName string) types.ImageTransport`:
    - Same split/get logic but returns transport or `nil` (no detailed error).
  - Comment contract: `ParseImageName` and `TransportFromImageName` must stay in sync.

- **Dependencies**
  - Core registries/interfaces: `go.podman.io/image/v5/transports`, `.../types`.
  - Side-effect registration imports: `directory`, `docker`, `docker/archive`, `oci/archive`, `oci/layout`, `openshift`, `sif`, `tarball`.
  - `docker-daemon` and `containers-storage` are intentionally deferred to build-tag-controlled files.

- **Integration role**
  - Acts as aggregation layer for transport availability and canonical image-name parsing in callers that accept generic transport-prefixed references.

- **Risks**
  - Drift between `ParseImageName` and `TransportFromImageName` logic can cause inconsistent behavior.
  - Colon-based split assumes `transport:` prefix is present; invalid formatting fails early.
  - Side-effect import list and docs can diverge (explicitly warned in comments).

- **Study notes**
  - If adding/removing a transport, check both side-effect import wiring and any build-tag variants.
  - Track stub transport semantics: they preserve transport name recognition but should fail operationally downstream.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/transports/alltransports/docker_daemon.go`

- **Purpose**
  - Conditionally enables real `docker-daemon` transport registration when not building with daemon stub tag.

- **Important symbols / configuration**
  - Build tag: `//go:build !containers_image_docker_daemon_stub`.
  - Side-effect import `_ "go.podman.io/image/v5/docker/daemon"` performs registration.

- **Dependencies**
  - Depends on transport package’s `init()` registration behavior in `docker/daemon`.

- **Integration role**
  - One half of daemon transport feature toggle (real vs stub).

- **Risks**
  - Build-tag misconfiguration can silently switch runtime capabilities.

- **Study notes**
  - Verify build pipeline defines/omits `containers_image_docker_daemon_stub` intentionally.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/transports/alltransports/docker_daemon_stub.go`

- **Purpose**
  - Provides stub registration for `docker-daemon` transport when daemon support is compiled out.

- **Important symbols / configuration**
  - Build tag: `//go:build containers_image_docker_daemon_stub`.
  - `init()` calls `transports.Register(transports.NewStubTransport("docker-daemon"))`.

- **Dependencies**
  - `go.podman.io/image/v5/transports` stub/registry APIs.

- **Integration role**
  - Ensures transport name remains known to parser/registry even without real daemon implementation.

- **Risks**
  - User-facing behavior may look like transport exists but fails at use-time (expected stub behavior).
  - Requires parity of transport name string with real transport (`"docker-daemon"`).

- **Study notes**
  - Useful for minimal/static builds; check consumer error handling for stub transports.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/transports/alltransports/storage.go`

- **Purpose**
  - Conditionally enables real `containers-storage` transport registration.

- **Important symbols / configuration**
  - Build tag: `//go:build !containers_image_storage_stub`.
  - Side-effect import `_ "go.podman.io/image/v5/storage"`.

- **Dependencies**
  - Storage transport package init-time registration.

- **Integration role**
  - Real transport half of storage feature toggle.

- **Risks**
  - Wrong build tags can drop storage functionality unexpectedly.

- **Study notes**
  - Pair analysis with `storage_stub.go` to understand behavior across build profiles.

---

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/transports/alltransports/storage_stub.go`

- **Purpose**
  - Registers a stub for storage transport when real storage support is disabled.

- **Important symbols / configuration**
  - Build tag: `//go:build containers_image_storage_stub`.
  - `init()` registers `NewStubTransport("containers-storage")`.

- **Dependencies**
  - `transports` registry/stub helper.

- **Integration role**
  - Maintains parser-level transport recognition under stripped builds.

- **Risks**
  - Stub naming must exactly match expected transport key; mismatch would break `transports.Get(...)` lookups.
  - Capability expectations can differ between environments depending on build tags.

- **Study notes**
  - This pattern (real file + stub file) is a compile-time capability gating strategy repeated for multiple transports.

