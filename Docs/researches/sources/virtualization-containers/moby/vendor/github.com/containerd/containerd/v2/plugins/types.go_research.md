# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/plugins/types.go

Source group: `group-033200-029569ead49f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/plugins/types.go`

### Purpose
Defines canonical containerd plugin type identifiers and related string constants (runtime IDs and shared property keys). This is a registry-of-names file used across containerd for plugin discovery, wiring, and metadata exchange.

### Important symbols / configuration
- Plugin type constants (`plugin.Type`), e.g.:
  - `RuntimePlugin`, `RuntimePluginV2`
  - `ServicePlugin`, `GRPCPlugin`, `TTRPCPlugin`
  - `SnapshotPlugin`, `DiffPlugin`, `ContentPlugin`, `MetadataPlugin`
  - `CRIServicePlugin`, `ShimPlugin`
  - newer/specialized types like `NRIApiPlugin`, `TransferPlugin`, `SandboxControllerPlugin`, `ImageVerifierPlugin`, `MountManagerPlugin`, `MountHandlerPlugin`
- Runtime type IDs:
  - `RuntimeRuncV2 = "io.containerd.runc.v2"`
  - `RuntimeRunhcsV1 = "io.containerd.runhcs.v1"`
- Misc identifiers:
  - `DeprecationsPlugin = "deprecations"`
  - Property keys for plugin context/config propagation:
    - `PropertyRootDir`
    - `PropertyStateDir`
    - `PropertyGRPCAddress`
    - `PropertyTTRPCAddress`
  - `SnapshotterRootDir = "root"`

### Dependencies
- Single import: `github.com/containerd/plugin`
- Uses `plugin.Type` as the strongly-typed alias for plugin type strings.

### Integration role
- Central compatibility surface for internal plugin naming.
- Other containerd components can compare against these constants instead of hardcoding strings.
- Vendor note indicates external plugins should copy these values rather than importing this internal package, reducing tight coupling to containerd internals.

### Risks
- String constants are effectively API contracts; accidental renames break plugin registration/lookup.
- Drift risk between comments and symbols (e.g., comment above `ContainerMonitorPlugin` says “TaskMonitorPlugin implements a container monitor”).
- Duplicate semantic overlap (`PodSandboxPlugin` vs `SandboxControllerPlugin`) can cause confusion if not handled consistently by callers.

### Study notes
- Treat this file as the authoritative plugin type vocabulary for this vendored containerd version.
- When tracing plugin initialization paths, map code branches to these exact IDs first.
- For portability work, distinguish:
  - generic plugin type (`RuntimePluginV2`)
  - concrete runtime implementation ID (`RuntimeRuncV2`, `RuntimeRunhcsV1`).

