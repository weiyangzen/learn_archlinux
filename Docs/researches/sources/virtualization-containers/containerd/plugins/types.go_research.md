# Research: sources/virtualization-containers/containerd/plugins/types.go

Source group: `group-028557-c0390026d18d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/types.go`

### Purpose
Defines canonical plugin type identifiers and shared property keys used by containerd’s internal plugin system. This file is a central vocabulary layer so plugin registration/discovery can match on stable string IDs instead of ad hoc literals.

### Important Symbols / Configuration
- Plugin type constants (`plugin.Type`), e.g.:
  - `RuntimePlugin`, `RuntimePluginV2`
  - `SnapshotPlugin`, `ContentPlugin`, `MetadataPlugin`
  - `GRPCPlugin`, `TTRPCPlugin`, `HTTPHandler`, `ServerPlugin`
  - Newer/specialized types: `NRIApiPlugin`, `TransferPlugin`, `Sandbox*`, `ImageVerifierPlugin`, `WarningPlugin`, `CRIServicePlugin`, `Mount*`
- Runtime identifiers:
  - `RuntimeRuncV2 = "io.containerd.runc.v2"`
  - `RuntimeRunhcsV1 = "io.containerd.runhcs.v1"`
- Other string constants:
  - `DeprecationsPlugin = "deprecations"`
  - Property keys for plugin context wiring:
    - `PropertyRootDir`, `PropertyStateDir`
    - `PropertyGRPCAddress`, `PropertyTTRPCAddress`
  - `SnapshotterRootDir = "root"` (subdir naming convention)

### Dependencies
- Only imports `github.com/containerd/plugin` for the `plugin.Type` alias.
- No runtime logic; pure constant declarations.

### Integration Role
- Acts as a shared contract between plugin producers and containerd plugin loader/registry.
- Enables consistent type-based wiring across internal subsystems (runtime, snapshotter, monitoring, transport, CRI, sandboxing).
- Property key constants support standardized passing of filesystem paths and API socket addresses into plugin init/config.

### Risks
- **String ID drift**: changing any constant value can break plugin discovery/compatibility across packages.
- **Versioning confusion**: coexistence of `.v1` and `.v2` types requires careful caller selection.
- **Comment hygiene**: one duplicated comment label (`TaskMonitorPlugin` comment used for container monitor line) may mislead readers, though not functional.

### Study Notes
- Treat these constants as API surface even if package is “internal-use oriented.”
- Map each type to its implementation package during deeper research to understand startup order and dependency graph.
- Pay attention to which IDs are plugin *types* vs runtime *names* (`RuntimeRuncV2`, `RuntimeRunhcsV1`), since they are used in different matching paths.

