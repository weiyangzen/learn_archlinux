# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/transports/alltransports/docker_daemon_stub.go

Source group: `group-037541-05e8834ec5fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/transports/alltransports/alltransports.go`

**Purpose**
- Central “transport aggregator” for containers/image: imports transport packages for side-effect registration, exposes helper parsing APIs, and ensures removed transports still produce explicit stub behavior.

**Important symbols / configuration**
- `init()`: registers `ostree` via `transports.NewStubTransport("ostree")` (explicitly marked as removed transport).
- `ParseImageName(imgName string) (types.ImageReference, error)`:
  - Splits `transport:reference` using `strings.Cut`.
  - Validates format and transport existence with `transports.Get`.
  - Delegates reference parsing to `transport.ParseReference`.
- `TransportFromImageName(imageName string) types.ImageTransport`:
  - Lightweight transport lookup only; returns `nil` on invalid/unknown input.
- Side-effect imports (`_ "..."`) register known transports at package init time.
- Commented contract: “Keep this in sync with TransportFromImageName!” and docs update reminder for transport changes.

**Dependencies**
- Internal APIs: `go.podman.io/image/v5/transports`, `go.podman.io/image/v5/types`.
- Registration providers via blank imports: `directory`, `docker`, `docker/archive`, `oci/archive`, `oci/layout`, `openshift`, `sif`, `tarball`.
- Docker daemon/storage registration is delegated to separate build-tag files.

**Integration role**
- This is the common entrypoint for callers wanting “all available transports” behavior without importing each transport directly.
- Used to normalize CLI/API image string parsing across transport implementations.

**Risks**
- Parser is colon-based first split; malformed or unexpected scheme-like strings may fail early.
- Behavioral drift risk if `ParseImageName` and `TransportFromImageName` are edited independently.
- Transport availability is build-dependent (stub vs real), so runtime behavior changes with build tags.
- Vendor copy can diverge from upstream docs/contracts.

**Study notes**
- Follow `transports.Register`, `transports.Get`, and `NewStubTransport` internals to understand exact error paths.
- Check transport docs mentioned in comment for canonical `transport:reference` grammar expectations.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/transports/alltransports/docker_daemon.go`

**Purpose**
- Enables real `docker-daemon` transport registration when stubbing is disabled.

**Important symbols / configuration**
- Build tag: `//go:build !containers_image_docker_daemon_stub`.
- Blank import `_ "go.podman.io/image/v5/docker/daemon"` triggers init-time registration.

**Dependencies**
- Depends on transport package `docker/daemon` and the global transport registry side effects.

**Integration role**
- Participates in mutually exclusive build-time selection with `docker_daemon_stub.go`.

**Risks**
- If build tags are misconfigured, expected transport may be absent or stubbed unexpectedly.

**Study notes**
- Verify where `containers_image_docker_daemon_stub` is set in project build pipeline.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/transports/alltransports/docker_daemon_stub.go`

**Purpose**
- Provides a stub registration for `docker-daemon` when daemon transport is intentionally excluded.

**Important symbols / configuration**
- Build tag: `//go:build containers_image_docker_daemon_stub`.
- `init()` calls `transports.Register(transports.NewStubTransport("docker-daemon"))`.

**Dependencies**
- `go.podman.io/image/v5/transports` registry/stub utilities.

**Integration role**
- Preserves transport-name visibility while preventing real transport usage in stub builds.

**Risks**
- Callers may only discover unavailability at runtime when using the transport, not at compile time.

**Study notes**
- Inspect stub transport behavior/messages to document user-facing failure semantics.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/transports/alltransports/storage.go`

**Purpose**
- Enables real `containers-storage` transport registration when storage stubbing is disabled.

**Important symbols / configuration**
- Build tag: `//go:build !containers_image_storage_stub`.
- Blank import `_ "go.podman.io/image/v5/storage"` for side-effect registration.

**Dependencies**
- `go.podman.io/image/v5/storage` package init registration.

**Integration role**
- Build-time counterpart to `storage_stub.go`; controls whether storage transport is functional.

**Risks**
- Build variance can silently alter supported transports between binaries/environments.

**Study notes**
- Map storage transport runtime prerequisites (local storage driver/state) when analyzing failures.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/transports/alltransports/storage_stub.go`

**Purpose**
- Registers stub for `containers-storage` when real storage transport is compiled out.

**Important symbols / configuration**
- Build tag: `//go:build containers_image_storage_stub`.
- `init()` registers `transports.NewStubTransport("containers-storage")`.

**Dependencies**
- `go.podman.io/image/v5/transports`.

**Integration role**
- Ensures parser/lookup can still resolve transport name while signaling unsupported operation.

**Risks**
- Operational confusion if users expect storage transport support from docs or other builds.

**Study notes**
- Compare behavior with real storage transport path to document compatibility and fallback strategies.

