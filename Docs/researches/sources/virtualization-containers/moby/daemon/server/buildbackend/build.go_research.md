# Research: sources/virtualization-containers/moby/daemon/server/buildbackend/build.go

Source group: `group-032638-e08564d6fb73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/server/buildbackend/build.go`

### Purpose
Defines core data types and option structs for the Docker/Moby daemon build backend interface layer. This file is mostly API-shaping: it standardizes build request inputs, progress streaming, cache prune/disk-usage controls, and image pull behavior for downstream build manager implementations.

### Important symbols and configuration
- `DiskUsageOptions`, `DiskUsage` (alias of `build.DiskUsage`)
  - Encapsulate build-cache disk usage query behavior (`Verbose`).
- `CachePruneOptions`
  - Prune controls: `All`, space thresholds (`ReservedSpace`, `MaxUsedSpace`, `MinFreeSpace`), and filter args (`filters.Args`).
- `PullOption` enum
  - `PullOptionNoPull`, `PullOptionForcePull`, `PullOptionPreferLocal`.
  - Governs local-vs-registry image resolution semantics.
- `ProgressWriter`
  - Carries writers/formatters and optional `ProgressReaderFunc` wrapper for streaming build progress to clients.
- `AuxEmitter` interface
  - `Emit(string, any) error` for out-of-band aux progress messages.
- `BuildConfig`
  - Build invocation bundle: source stream + progress channel + `BuildOptions`.
- `BuildOptions`
  - Main build-time configuration surface:
  - Tagging, cache policy (`NoCache`, `CacheFrom`), resource limits (CPU/memory/cgroups), network/shm/isolation, Dockerfile/context/build args, auth configs, labels, squash, hosts/security opts, target/stage, session/build IDs, platform, builder version, BuildKit-only `Outputs`.
  - Notable comment: `BuildArgs map[string]*string` uses pointer values to distinguish unset vs empty string.
- `BuildOutput`
  - Export target descriptor (`Type`, `Attrs`), BuildKit-oriented.
- `GetImageAndLayerOptions`
  - Image/layer lookup options: pull mode, auth map, output writer, optional OCI platform selector.

### Dependencies
- Standard lib: `io` for stream/writer abstractions.
- OCI image spec: `ocispec.Platform` for platform-aware image selection.
- Moby API types:
  - `api/types/build` (`DiskUsage`, `BuilderVersion`)
  - `api/types/container` (isolation, ulimits)
  - `api/types/registry` (auth configs)
- Internal daemon filter package: `daemon/internal/filters.Args`.

### Integration role
Acts as a shared contract between API/router-side parsing and backend build execution logic:
- Router parses HTTP build/prune requests into these structs.
- Backend/build manager consumes them to run classic builder or BuildKit flows.
- Progress and aux emitters bridge backend events to client-facing output streams.
- Pull and platform options coordinate image resolution behavior during build dependency lookup.

### Risks and edge cases
- `BuildArgs` pointer semantics are easy to misuse; losing nil vs empty distinction can change Dockerfile ARG behavior.
- `Outputs` is BuildKit-only; callers must gate behavior by `Version`/builder mode to avoid unsupported paths.
- Multiple writer fields in `ProgressWriter` increase chance of partial/misaligned output formatting if not consistently wired.
- Pull strategy defaults are operationally sensitive: wrong `PullOption` can cause stale local image use or unexpected registry pulls.
- Platform selection (`Platform *ocispec.Platform`) can cause subtle cross-arch mismatches if omitted or inconsistent with base images.

### Study notes
- This file contains no execution logic; it is schema/contract-heavy and should be studied with:
  - build route parsing (`api/server/router/build/...`) for how fields are populated.
  - backend build manager implementation for how options are interpreted.
  - BuildKit vs legacy builder branching to understand `Version` and `Outputs` behavior.

