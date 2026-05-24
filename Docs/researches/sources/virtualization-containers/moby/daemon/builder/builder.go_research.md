# Research: sources/virtualization-containers/moby/daemon/builder/builder.go

Source group: `group-032389-0f148884f9da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/builder/builder.go`

- **Purpose**
  - Defines the core abstraction layer for Docker build logic in Moby.
  - Decouples builder implementations from daemon internals so multiple builder backends can exist (historically only server-side Dockerfile interpreter).

- **Important symbols / configuration**
  - `DefaultDockerfileName = "Dockerfile"`: canonical default build file name.
  - `Source`: build-context filesystem contract (`Root`, `Close`, `Hash`) used by `ADD`/`COPY`.
  - `Backend`: main daemon-facing contract for build execution; composes `ImageBackend`, `ExecBackend`, and `ImageCacheBuilder`.
  - `ImageBackend.GetImageAndReleasableLayer`: fetch image + releasable root layer.
  - `ExecBackend`: container lifecycle/IO primitives (`ContainerCreate...`, `Start`, `Wait`, `AttachRaw`, `Rm`) needed to execute build steps.
  - `Result`: builder output (`ImageID`, `FromImage`).
  - `ImageCacheBuilder` / `ImageCache`: stateful cache lookup API keyed by `(parent image, run config, platform)`.
  - `Image`, `ROLayer`, `RWLayer`: image/layer lifecycle interfaces with explicit `Release`, `Commit`, and content identity (`DiffID`, `ContentStoreDigest`).

- **Dependencies**
  - Docker API/container types: `github.com/moby/moby/api/types/container`.
  - Daemon internals: `daemon/container`, internal `image`, internal `layer`, backend/buildbackend configs.
  - OCI primitives: `go-digest`, `ocispec.Platform`.

- **Integration role**
  - Serves as the stable contract boundary between builder engines and daemon subsystems.
  - Centralizes expectations for image retrieval, build-step container execution, layer mutation/commit, and cache lookup.
  - Enables swapping/adding builder implementations without changing higher-level call sites.

- **Risks / sharp edges**
  - Resource-lifecycle correctness is critical: `Close`/`Release` must be called to avoid temp-dir, mount, or layer leaks.
  - Cache correctness can regress across platforms if callers pass wrong `ocispec.Platform`.
  - Interface evolution risk: adding/changing methods can ripple across all backend implementations.
  - `ContainerWait`/attach channel semantics can cause deadlocks/races if implementations mishandle signaling.

- **Study notes**
  - Trace concrete implementers of `Backend`, `ImageCache`, and `ROLayer/RWLayer` to understand runtime behavior and cleanup guarantees.
  - Follow `CommitBuildStep` and `CreateImage` call paths to map how per-step container state becomes final image metadata/layers.
  - Review where `Source.Hash` is used to understand build cache key derivation for `ADD`/`COPY`.

