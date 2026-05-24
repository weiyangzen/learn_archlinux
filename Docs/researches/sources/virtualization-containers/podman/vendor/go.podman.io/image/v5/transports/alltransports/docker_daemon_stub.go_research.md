# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/transports/alltransports/docker_daemon_stub.go

Source group: `group-035733-9f94161e12e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/transports/alltransports/alltransports.go`

- **Purpose**
  - Central “transport registry bootstrap” for `go.podman.io/image/v5`: imports known transport packages for side-effect registration and exposes helpers to parse transport-prefixed image names.

- **Important symbols / configuration**
  - `init()`: registers `ostree` as a **stub transport** (`transports.NewStubTransport("ostree")`) because real support was removed.
  - `ParseImageName(imgName string) (types.ImageReference, error)`:
    - Splits on first `:` via `strings.Cut`.
    - Validates transport existence via `transports.Get`.
    - Delegates to `transport.ParseReference`.
  - `TransportFromImageName(imageName string) types.ImageTransport`:
    - Same `strings.Cut` transport extraction, returns transport or `nil`.
  - Comments explicitly require sync between `ParseImageName` and `TransportFromImageName`.

- **Dependencies**
  - Core: `go.podman.io/image/v5/transports`, `go.podman.io/image/v5/types`, `fmt`, `strings`.
  - Side-effect imports register transports: `directory`, `docker`, `docker/archive`, `oci/archive`, `oci/layout`, `openshift`, `sif`, `tarball`.
  - Docker daemon and storage transports are wired through separate build-tagged files.

- **Integration role**
  - Entry-point utility used by callers that accept user-facing `transport:reference` strings.
  - Couples runtime behavior to what transport packages are linked in and successfully self-register.

- **Risks**
  - **String split assumption**: first-colon split defines transport boundary; malformed or unexpected naming patterns rely on transport parsers to reject/accept.
  - **Sync drift risk** between `ParseImageName` and `TransportFromImageName` (noted in code comments).
  - **Registry completeness risk**: missing side-effect import means transport won’t resolve.
  - Stub transports may defer failure until reference handling, which can confuse users expecting full support.

- **Study notes**
  - Read alongside `transports` package registry APIs (`Register`, `Get`, `NewStubTransport`) to understand stub semantics and error behavior.
  - Transport docs mentioned in comments (`containers-transports`, policy docs) are part of change discipline.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/transports/alltransports/docker_daemon.go`

- **Purpose**
  - Build-tagged inclusion of real `docker-daemon` transport registration.

- **Important symbols / configuration**
  - Build tag: `//go:build !containers_image_docker_daemon_stub`.
  - Side-effect import: `_ "go.podman.io/image/v5/docker/daemon"`.

- **Dependencies**
  - Depends on docker daemon transport package self-registering in its own `init`.

- **Integration role**
  - Enables real `docker-daemon:` transport at link/build time when stub mode is not requested.

- **Risks**
  - Behavior changes entirely by build tags; downstream builds may unintentionally exclude daemon support.

- **Study notes**
  - Compare with stub counterpart to understand capability matrix per build profile.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/transports/alltransports/docker_daemon_stub.go`

- **Purpose**
  - Stub fallback for `docker-daemon` transport when daemon support is intentionally disabled.

- **Important symbols / configuration**
  - Build tag: `//go:build containers_image_docker_daemon_stub`.
  - `init()` registers `transports.NewStubTransport("docker-daemon")`.

- **Dependencies**
  - `go.podman.io/image/v5/transports`.

- **Integration role**
  - Preserves transport name discoverability while signaling unsupported functionality via stub behavior.

- **Risks**
  - Potential UX ambiguity: transport appears known but may fail on actual operations.

- **Study notes**
  - Verify how stub transport errors propagate in user-facing commands to assess clarity.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/transports/alltransports/storage.go`

- **Purpose**
  - Build-tagged inclusion of real `containers-storage` transport registration.

- **Important symbols / configuration**
  - Build tag: `//go:build !containers_image_storage_stub`.
  - Side-effect import: `_ "go.podman.io/image/v5/storage"`.

- **Dependencies**
  - Storage transport package handles its own registry init.

- **Integration role**
  - Activates local container storage transport in non-stub builds.

- **Risks**
  - Build configuration directly changes support surface; mismatch can break workflows expecting storage transport.

- **Study notes**
  - Track which Podman build targets set this stub tag (if any) for platform-specific behavior.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/transports/alltransports/storage_stub.go`

- **Purpose**
  - Stub fallback for `containers-storage` transport when storage support is compiled out.

- **Important symbols / configuration**
  - Build tag: `//go:build containers_image_storage_stub`.
  - `init()` registers `transports.NewStubTransport("containers-storage")`.

- **Dependencies**
  - `go.podman.io/image/v5/transports`.

- **Integration role**
  - Keeps parser/registry aware of transport name while deferring to stub unsupported behavior.

- **Risks**
  - Same known-but-nonfunctional pattern as other stubs; errors may appear later than parse time.

- **Study notes**
  - Useful pattern reference for optional transport support controlled purely by build tags plus stub registration.

