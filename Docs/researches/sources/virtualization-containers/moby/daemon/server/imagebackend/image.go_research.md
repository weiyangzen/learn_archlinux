# Research: sources/virtualization-containers/moby/daemon/server/imagebackend/image.go

Source group: `group-032643-a6921e374214`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/server/imagebackend/image.go`

### Purpose
Defines API-facing option/data structs for the daemon image backend layer (pull, push, remove, list, get, inspect). This file is a contract/type-definition module rather than business logic.

### Important Symbols / Configuration
- `PullOptions`, `PushOptions`
  - Shared shape: `Platforms`, `MetaHeaders`, `AuthConfig`, `OutStream`.
  - Encapsulate multi-platform behavior, auth, request metadata, and progress/status output stream.
- `RemoveOptions`
  - `Platforms`, `Force`, `PruneChildren` control removal semantics and scope.
- `ListOptions`
  - `All`, `Filters`, `SharedSize`, `Manifests`, `Identity`.
  - Mixes filtering and potentially expensive/enriched response toggles.
- `GetImageOpts`
  - `Platform *ocispec.Platform` for platform-specific resolution.
- `ImageInspectOpts`
  - `Manifests`, `Identity`, `Platform` to shape inspect response breadth.
- `InspectData`
  - Embeds `imagetypes.InspectResponse`, then adds compatibility/legacy fields:
    - Deprecated/legacy: `Parent`, `DockerVersion`
    - API-removed-but-compat: `Container`, `ContainerConfig` (for <= v1.44)
    - Version bridge: `GraphDriverLegacy` for API < v1.52 behavior

### Dependencies
- Standard: `io`, `net/http`
- Moby API types:
  - `container.Config`
  - `image.InspectResponse`
  - `registry.AuthConfig`
  - `storage.DriverData`
- Internal: `daemon/internal/filters.Args`
- OCI: `ocispec.Platform`

### Integration Role
Acts as a shared type boundary between daemon image backend operations and higher API/server layers. It centralizes request knobs and response-shaping flags, including API-version compatibility fields for inspect responses.

### Risks / Gotchas
- Backward-compat complexity: legacy fields in `InspectData` can create version-conditional serialization behavior.
- Pointer fields (`AuthConfig`, `Platform`, `ContainerConfig`, `GraphDriverLegacy`) require nil-safe handling across callers.
- `ListOptions` toggles (`SharedSize`, `Manifests`, `Identity`) may trigger expensive computation if enabled broadly.
- `MetaHeaders` propagation may carry sensitive metadata if not sanitized upstream.

### Study Notes
- Pair with call sites that consume these structs to see actual defaulting and version gating.
- Inspect API-version negotiation logic around `InspectData` field inclusion/removal (not present in this file).
- Track how `filters.Args` is populated/validated before backend usage.

