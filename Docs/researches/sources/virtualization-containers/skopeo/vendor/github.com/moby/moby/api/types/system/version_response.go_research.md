# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/system/version_response.go

Source group: `group-037354-e3d1f0ba2215`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/system/disk_usage.go`
- **Purpose**: Defines API types for Docker Engine `GET /system/df` response and filter object kinds.
- **Important symbols/configuration**:
  - `type DiskUsageObject string` with constants: `ContainerObject`, `ImageObject`, `VolumeObject`, `BuildCacheObject`.
  - `type DiskUsage` with optional pointer fields:
    - `ImageUsage *image.DiskUsage`
    - `ContainerUsage *container.DiskUsage`
    - `VolumeUsage *volume.DiskUsage`
    - `BuildCacheUsage *build.DiskUsage`
- **Dependencies**: Moby API type packages `build`, `container`, `image`, `volume`.
- **Integration role**: Shared wire model for clients/SDK code consuming daemon disk-usage data and object filtering semantics.
- **Risks**:
  - Pointer fields can be `nil`; callers must nil-check before dereference.
  - String constants are part of request/response contract; mismatches break filtering.
- **Study notes**: Trace where `DiskUsageObject` is accepted in query filters and how omitted sections are interpreted by consumers.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/system/info.go`
- **Purpose**: Defines the large `GET /info` daemon capability/state payload.
- **Important symbols/configuration**:
  - Core struct: `Info` (counts, runtime/cgroup/kernel/OS info, proxy settings, swarm, security options, warnings).
  - Runtime fields: `Runtimes map[string]RuntimeWithStatus`, `DefaultRuntime`.
  - Containerd linkage: `ContainerdInfo`, `ContainerdNamespaces`.
  - Network/firewall/device/NRI support: `NetworkAddressPool`, `FirewallInfo`, `DeviceInfo`, `NRIInfo`.
  - Compatibility tags include non-idiomatic JSON keys (`CpuCfsPeriod`, `HttpProxy`, `Driver` etc.).
- **Dependencies**: `container`, `registry`, `swarm`, plus stdlib `net/netip`.
- **Integration role**: Central introspection schema used by Docker-compatible clients to detect daemon features, limits, and environment.
- **Risks**:
  - Very broad surface; fields may be absent/empty depending on daemon version/platform.
  - Mixed optional pointers/slices/maps require defensive decoding logic.
  - `Warnings` are explicitly non-stable free text; not safe for strict parsing.
  - JSON key casing is contract-sensitive; refactors can silently break compatibility.
- **Study notes**: Map each field to actual daemon version support and identify which consumers treat missing vs zero values differently.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/system/runtime.go`
- **Purpose**: Models OCI runtime configuration returned/used in system info.
- **Important symbols/configuration**:
  - `Runtime` supports two mutually exclusive modes:
    - Legacy: `Path`, `Args`
    - Shim v2: `Type`, `Options map[string]any`
  - `RuntimeWithStatus` embeds `Runtime` and adds `Status map[string]string`.
- **Dependencies**: No external imports; depends conceptually on daemon runtime subsystem.
- **Integration role**: Embedded in `Info.Runtimes`; lets clients inspect configured runtimes and daemon-reported runtime status.
- **Risks**:
  - Mutual exclusivity is documented, not enforced by type system.
  - `Options map[string]any` is loosely typed and version-sensitive.
- **Study notes**: Check daemon-side validation that prevents mixed legacy/shim config and catalog common `Status` keys.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/system/version_response.go`
- **Purpose**: Defines `GET /version` response model for daemon/server and component version metadata.
- **Important symbols/configuration**:
  - `VersionResponse` fields: `Version`, `APIVersion`, `MinAPIVersion`, `Os`, `Arch`, `Platform`, `Components`.
  - Back-compat/deprecated fields retained: `GitCommit`, `GoVersion`, `KernelVersion`, `Experimental`, `BuildTime`.
  - Supporting structs: `PlatformInfo`, `ComponentVersion` with optional `Details map[string]string`.
- **Dependencies**: None beyond package-local types.
- **Integration role**: Primary handshake/introspection payload for client compatibility checks and human-readable version diagnostics.
- **Risks**:
  - Clients may over-rely on deprecated fields that can be empty.
  - `Components`/`Details` are informational and not strict API contract; parsing assumptions can be brittle.
- **Study notes**: Verify which downstream code uses `APIVersion`/`MinAPIVersion` for feature gating versus string comparison on daemon `Version`.

