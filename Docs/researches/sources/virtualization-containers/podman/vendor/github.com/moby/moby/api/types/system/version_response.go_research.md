# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/system/version_response.go

Source group: `group-035351-838423c4b181`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/system/disk_usage.go`

- **Purpose**: Defines typed API payloads for Docker Engine `GET /system/df` (disk usage) and filtering object kinds.
- **Important symbols/config**:
  - `type DiskUsageObject string` with constants: `container`, `image`, `volume`, `build-cache`.
  - `type DiskUsage struct` with optional pointer fields:
    - `ImageUsage *image.DiskUsage`
    - `ContainerUsage *container.DiskUsage`
    - `VolumeUsage *volume.DiskUsage`
    - `BuildCacheUsage *build.DiskUsage`
  - `omitempty` on all JSON fields means absent sections are valid/expected.
- **Dependencies**: Imports Moby API types from `build`, `container`, `image`, `volume`.
- **Integration role**: Shared schema layer for daemon/client compatibility; callers can request or parse per-object disk accounting without hardcoding raw maps.
- **Risks**:
  - Pointer fields can be `nil`; consumers must null-check before dereferencing.
  - Stringly-typed filter values (`DiskUsageObject`) still allow invalid arbitrary strings unless validated upstream.
- **Study notes**:
  - Track where `DiskUsageObject` is consumed in filters to confirm accepted values and validation behavior.
  - Compare daemon responses across versions to see when specific usage sections are omitted.

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/system/info.go`

- **Purpose**: Main response model for `GET /info`; captures daemon host/runtime/swarm/network/device/firewall/containerd metadata plus warnings.
- **Important symbols/config**:
  - Large `Info` struct: core counts (`Containers*`, `Images`), runtime/cgroup/kernel/OS details, proxy settings, swarm state, plugin lists, warnings.
  - JSON compatibility fields with custom keys: e.g. `CpuCfsPeriod`, `CpuCfsQuota`, `HttpProxy`, `HttpsProxy`.
  - Optional/feature-gated fields via pointers/omitempty: `FirewallBackend`, `NRI`, `Containerd`, `DiscoveredDevices`, `SystemStatus`.
  - Nested models:
    - `ContainerdInfo`, `ContainerdNamespaces` (daemon-managed namespaces)
    - `PluginsInfo`
    - `Commit`
    - `NetworkAddressPool` (`netip.Prefix` + size)
    - `FirewallInfo`, `DeviceInfo`, `NRIInfo`
- **Dependencies**: `net/netip`; Moby types from `container`, `registry`, `swarm`.
- **Integration role**: Central introspection contract for CLI/clients/orchestrators to detect capabilities, runtime backend, swarm mode, and configuration state.
- **Risks**:
  - Backward/forward compatibility complexity: many optional fields, mixed legacy/new fields.
  - `Warnings []string` is explicitly non-stable format; unsafe for strict parsing logic.
  - Multiple booleans may be OS/config-dependent; consumers should treat absence/false carefully.
  - `netip.Prefix` parsing expectations may differ in older clients.
- **Study notes**:
  - Map which fields are always present vs platform-dependent in real daemon responses.
  - Verify how Podman’s vendored Moby types are used (parsing only vs full API interop).
  - Check API-version gates around newer fields (`Containerd`, `NRI`, `FirewallBackend`).

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/system/runtime.go`

- **Purpose**: Models OCI runtime configuration and runtime status reporting.
- **Important symbols/config**:
  - `Runtime` supports two mutually exclusive config styles:
    - Legacy runc-style: `Path`, `Args`
    - Shim v2 style: `Type`, `Options map[string]any`
  - `RuntimeWithStatus` embeds `Runtime` and adds `Status map[string]string`.
- **Dependencies**: No imports; pure type definitions.
- **Integration role**: Used in `Info.Runtimes` map to expose configured runtimes and health/capability status.
- **Risks**:
  - Mutual exclusivity is documented, not enforced by type system.
  - `Options map[string]any` is weakly typed; downstream must validate dynamic values.
  - `Status` key set is unconstrained, so parsers should be defensive.
- **Study notes**:
  - Find validation logic in daemon config loading for legacy vs shim-v2 runtime fields.
  - Identify canonical `Status` keys emitted by daemon for stable client UX.

---

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/system/version_response.go`

- **Purpose**: Response schema for `GET /version`; reports daemon/platform/API/component versions.
- **Important symbols/config**:
  - `VersionResponse` fields:
    - Core: `Platform`, `Version`, `APIVersion`, `MinAPIVersion`, `Os`, `Arch`, `Components`.
    - Deprecated/back-compat: `GitCommit`, `GoVersion`, `KernelVersion`, `Experimental`, `BuildTime`.
  - `PlatformInfo` with display `Name`.
  - `ComponentVersion` with optional `Details map[string]string` for informational metadata.
- **Dependencies**: None beyond package-local types.
- **Integration role**: Capability negotiation and user-facing diagnostics/version display for clients.
- **Risks**:
  - Deprecated fields may be missing; clients should prefer structured `Components` and API version fields.
  - `Details` content is explicitly non-contractual; avoid programmatic assumptions.
- **Study notes**:
  - Confirm which clients still consume deprecated top-level fields.
  - Compare server component naming conventions across engine versions to avoid brittle matching.

