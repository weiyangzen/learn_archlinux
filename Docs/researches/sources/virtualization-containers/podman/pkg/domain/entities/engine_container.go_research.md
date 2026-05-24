# Research: sources/virtualization-containers/podman/pkg/domain/entities/engine_container.go

Source group: `group-034700-952e1ee2ef1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/apply.go`
- **Purpose:** Defines minimal entity-layer inputs for applying Kubernetes YAML to a cluster (`KubeApply` path).
- **Important symbols/config:** `ApplyOptions` (`Kubeconfig`, `Namespace`, `CACertFile`, `File`, `Service`) and kind constants `TypePVC`, `TypePod`, `TypeService`.
- **Dependencies:** No imports; pure DTO/constants.
- **Integration role:** Shared contract between CLI/API and engine implementations for kube apply behavior.
- **Risks/study notes:** String kind constants are unchecked (typos possible elsewhere). `Service` flag semantics may overlap with `play kube` options, worth tracing for consistency.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/artifact.go`
- **Purpose:** Entity-layer option/report models for OCI artifact lifecycle (add, extract, inspect, list, pull, push, remove).
- **Important symbols/config:** `ArtifactAddOptions`, `ArtifactExtractOptions` (Title vs Digest conflict), `ArtifactPullOptions` (auth/TLS/retry/decrypt/output), `ArtifactPushOptions` (inherits `ImagePushOptions` + encryption controls).
- **Dependencies:** `ocicrypt/config`, `common/pkg/libartifact/types`, `image/v5/types`, and aliased reports from `entities/types`.
- **Integration role:** Bridges artifact CLI/API to image-copy plumbing and registry auth/TLS behavior.
- **Risks/study notes:** Multiple mutually exclusive fields are documented but not enforced here. Sensitive fields (`Password`, tokens) are plain strings; audit logging/redaction paths.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/auto-update.go`
- **Purpose:** Defines options/results for image auto-update workflows tied to systemd-managed containers.
- **Important symbols/config:** `AutoUpdateOptions` (`Authfile`, `DryRun`, `Rollback`, `InsecureSkipTLSVerify`), `AutoUpdateReport` (`Updated` as status string, not bool).
- **Dependencies:** `image/v5/types.OptionalBool`.
- **Integration role:** Contract for `ContainerEngine.AutoUpdate`.
- **Risks/study notes:** `Updated` accepts values like `true/false/failed/pending`; downstream code must not treat it as boolean.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/container_ps.go`
- **Purpose:** Sorting and filtering helpers for `podman ps`-style output.
- **Important symbols/config:** `ExternalContainerFilter`, `SortListContainers`, sorter types (`psSortedID`, `psSortedImage`, etc.), `SortPsOutput`.
- **Dependencies:** stdlib `sort`, `strings`, `errors`; `types.ListContainer` alias.
- **Integration role:** Centralizes sort key behavior for container listing across front/backends.
- **Risks/study notes:** `psSortedNames` assumes `Names[0]` exists (panic risk). `size` sort returns `false` when size nil, producing non-total ordering.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/containers.go`
- **Purpose:** Large collection of container-related option/report DTOs for lifecycle, exec/logs, copy, stats, checkpoint/restore, run/start/stop/remove, etc.
- **Important symbols/config:** `ContainerRunlabelOptions`, `WaitOptions`, `StopOptions`, `RmOptions`, `CommitOptions`, `ContainerLogsOptions`, `ExecOptions`, `ContainerListOptions`, `ContainerRunOptions`, `CheckpointOptions`, `RestoreOptions`, and many report structs.
- **Dependencies:** `specgen`, `define`, `entities/types`, networking types, archive compression, stdlib IO/time/OS/url.
- **Integration role:** Primary schema surface consumed by `ContainerEngine` interface and CLI/API translators.
- **Risks/study notes:** Many fields are local-only vs remote-ignored by convention; easy parity drift. Several structs include raw `error` fields (serialization/API compatibility considerations).

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/engine.go`
- **Purpose:** Defines engine mode abstractions and runtime-global Podman configuration struct.
- **Important symbols/config:** `EngineMode` (`ABIMode`, `TunnelMode`), `PodmanConfig` with flagset, containers.conf snapshots, remote/TLS/SSH/runtime/storage settings.
- **Dependencies:** `spf13/pflag`, `common/pkg/config`.
- **Integration role:** Startup/bootstrap config object used to instantiate concrete engines and runtime behavior.
- **Risks/study notes:** `PodmanConfig` mixes static config + runtime state + hidden/debug knobs; mutation ordering can be error-prone.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/engine_container.go`
- **Purpose:** Declares the full container-domain engine interface (containers, pods, networks, volumes, secrets, system ops, kube, quadlet).
- **Important symbols/config:** `ContainerEngine` interface (~broad API surface), `ContainerCopyFunc` alias.
- **Dependencies:** context, IO, config, define, specgen, reports/types packages, network types.
- **Integration role:** Core abstraction implemented by ABI and tunnel engines; shared call contract for CLI/API handlers.
- **Risks/study notes:** Very large interface (`nolint:interfacebloat`) increases implementation burden and versioning risk; method signature stability is critical.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/engine_image.go`
- **Purpose:** Declares image/artifact/manifest engine interface operations.
- **Important symbols/config:** `ImageEngine` methods for pull/push/build/list/inspect/sign/trust/manifest/artifact/farm.
- **Dependencies:** context, IO, libimage manifest define, config, reports.
- **Integration role:** Image-domain counterpart to `ContainerEngine`; implemented by backend modes and consumed by commands/API.
- **Risks/study notes:** Interface breadth similarly high; artifact+image overlap means careful consistency needed between option structs.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/events.go`
- **Purpose:** Converts event models between Docker-compatible entity events and libpod internal events.
- **Important symbols/config:** `ConvertToLibpodEvent`, `ConvertToEntitiesEvent`, handling of attributes (`containerExitCode`, `oomKilled`, `podId`, `network`, `error`).
- **Dependencies:** Docker events API types, libpod events, entity types, `strconv`, `time`.
- **Integration role:** Compatibility bridge for API/event stream consumers.
- **Risks/study notes:** `details := e.Actor.Attributes` mutates original map via deletes (side-effect risk). Parse failures return `nil` silently to caller-level logic.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/generate.go`
- **Purpose:** DTOs for generating systemd units, kube YAML, and specs.
- **Important symbols/config:** `GenerateSystemdOptions`, `GenerateKubeOptions` (`Type`, `Replicas`, `Service`, `PodmanOnly`, `UseLongAnnotations`), `GenerateSpecOptions`.
- **Dependencies:** aliases from `entities/types`.
- **Integration role:** Shared input/output schema for `generate` subcommands and engine methods.
- **Risks/study notes:** Free-form `Type` strings and replica values validated elsewhere; this file is schema-only.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/healthcheck.go`
- **Purpose:** Placeholder options type for healthcheck run API.
- **Important symbols/config:** `HealthCheckOptions` empty struct.
- **Dependencies:** none.
- **Integration role:** Keeps method signatures extensible without breaking callers.
- **Risks/study notes:** Empty options can hide future incompatibilities if defaults change; watch for versioned expansion.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/images.go`
- **Purpose:** Comprehensive image-domain DTOs and aliases (remove/pull/push/search/list/prune/load/import/save/scp/tree/trust/sign/mount/unmount/farm).
- **Important symbols/config:** `ImagePullOptions`, `ImagePushOptions` (signing/encryption/compression/retry/progress), status enums, prune/list/search options, trust/sign structs.
- **Dependencies:** `ocicrypt/config`, `common/config`, image types/signer packages, `entities/types`, stdlib IO/url.
- **Integration role:** Main schema layer for `ImageEngine` operations and remote/local API parity.
- **Risks/study notes:** Many fields documented “ignored for remote calls”; compatibility matrix should be tested. Sensitive signing/passphrase fields require careful handling.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/machine.go`
- **Purpose:** Data models for `podman machine` listing and host/version info.
- **Important symbols/config:** `ListReporter`, `MachineInfo`, `MachineHostInfo` (includes TODO on `DefaultMachine` naming confusion).
- **Dependencies:** `libpod/define.Version`.
- **Integration role:** Output schema for machine introspection commands/APIs.
- **Risks/study notes:** Backward-compatible naming debt (`DefaultMachine`) explicitly tracked; consumers may rely on legacy field.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/manifest.go`
- **Purpose:** DTOs for manifest list/index create/inspect/add/annotate/modify/remove/push flows, including artifact manifest additions.
- **Important symbols/config:** `ManifestCreateOptions`, `ManifestAddOptions`, `ManifestAddArtifactOptions`, `ManifestAnnotateOptions`, `ManifestModifyOptions` (operation-driven field subsets).
- **Dependencies:** image `types.OptionalBool`, `entities/types` reports.
- **Integration role:** Schema foundation for manifest subcommands and API endpoints (with swagger tags/schema annotations).
- **Risks/study notes:** Complex embedded structs + duplicated artifact fields in `ManifestModifyOptions` are maintenance-sensitive; comments indicate sync requirement.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/network.go`
- **Purpose:** Network command option/report models (list/create/update/connect/disconnect/reload/rm/prune/inspect).
- **Important symbols/config:** `NetworkCreateOptions` (subnets/ranges/routes/DNS/options/interface), `NetworkUpdateOptions` add/remove DNS servers, `NetworkRmOptions` timeout/force.
- **Dependencies:** stdlib `net`; aliases from `entities/types`.
- **Integration role:** Contract for network-related engine methods and CLI/API surfaces.
- **Risks/study notes:** Validation for subnet/gateway/range coherence is external; schema allows conflicting combinations.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/play.go`
- **Purpose:** DTOs for `play kube` create/teardown behavior.
- **Important symbols/config:** `PlayKubeOptions` (build/pull/auth/networking/static IP/MAC/configmaps/logging/start/wait/port publishing/userns/remote flags), `PlayKubeDownOptions`.
- **Dependencies:** image types (`OptionalBool`, `SystemContext`), stdlib `net`, `entities/types` aliases.
- **Integration role:** Input/output schema for kube YAML execution in local or remote contexts.
- **Risks/study notes:** Option surface is broad and interaction-heavy (`Down`, `Replace`, `Wait`, `ServiceContainer`, port flags); behavioral precedence should be traced in engine implementation.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/pods.go`
- **Purpose:** Pod-domain option/report models plus conversion/validation helpers and extensive container-create option schema used in pod contexts.
- **Important symbols/config:** `PodCreateOptions`, `ContainerCreateOptions`, `NewInfraContainerCreateOptions`, `CPULimits`, `ToPodSpecGen`, `ValidatePodStatsOptions`, `PodLogsOptionsToContainerLogsOptions`.
- **Dependencies:** runtime spec types, podman define/types/specgen/util, common flag optional bool, stdlib errors/strings.
- **Integration role:** Central mapping from CLI/API options into `specgen.PodSpecGenerator`; shared validation logic for consistent frontend/backend behavior.
- **Risks/study notes:** `ToPodSpecGen` parses namespaces/restart/sysctls and may fail at many checkpoints. `InfraCommand` splitting via `strings.Split` is shell-naive (quoting edge cases).

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/quadlet.go`
- **Purpose:** Models for quadlet install/list/remove operations and result reporting.
- **Important symbols/config:** `QuadletInstallOptions`, `QuadletInstallReport`, `QuadletListOptions`, `ListQuadlet`, `QuadletRemoveOptions`, `QuadletRemoveReport`.
- **Dependencies:** none.
- **Integration role:** Schema for quadlet management commands and engine interface methods.
- **Risks/study notes:** Reports include `map[string]error`, which is convenient in-process but may need conversion for wire formats.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/scp.go`
- **Purpose:** Option/report models for transferring images across hosts using SSH-backed save/load workflows.
- **Important symbols/config:** `ScpTransferImageOptions`, `ScpExecuteTransferOptions` (`ParentFlags`, `SSHMode`, `SaveFormat`), remote load/save option structs with URL/identity.
- **Dependencies:** stdlib `net/url`; `common/pkg/ssh` for engine mode.
- **Integration role:** Shared data contracts for `ImageEngine.Scp` and internal transfer helpers.
- **Risks/study notes:** Multiple similar option structs can drift; keep `SaveFormat` semantics aligned with image save/load code.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/secrets.go`
- **Purpose:** Secret domain DTOs and swagger request/response wrappers for API docs.
- **Important symbols/config:** `SecretCreateOptions`, `SecretInspectOptions`, `SecretListRequest`, `SecretRmOptions`, swagger response structs, `SecretCreateRequest`.
- **Dependencies:** `entities/types` aliases and `errorhandling.ErrorModel`.
- **Integration role:** Defines both runtime option contracts and API documentation models for secrets endpoints.
- **Risks/study notes:** `ShowSecret`/`Data` fields imply sensitive content exposure; check auth and redaction paths in handlers.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/system.go`
- **Purpose:** Re-export aliases for system-level options/reports (`service`, `prune`, `migrate`, `check`, `df`, `version`, `unshare`, auth, locks).
- **Important symbols/config:** Type aliases only; no new structs/logic.
- **Dependencies:** `entities/types`.
- **Integration role:** Keeps `entities` package as unified façade while deferring definitions to `entities/types`.
- **Risks/study notes:** Alias-heavy design reduces duplication but can obscure source-of-truth during refactors.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/types.go`
- **Purpose:** Core cross-domain shared structs/options and type aliases used by entities package.
- **Important symbols/config:** `Report`, `NetOptions`, `InspectOptions`, `DiffOptions`, `EventsOptions`, `IDOrNameResponse`, build/container create aliases.
- **Dependencies:** libnetwork types, libpod define/events, specgen, storage archive, `entities/types`.
- **Integration role:** Common base layer for networking/inspect/diff/events/build contracts reused by multiple engines/commands.
- **Risks/study notes:** `NetFlags` contains likely typo field `DNDSearch` (vs DNS); verify usage to avoid silent API inconsistency.

### FILE: `sources/virtualization-containers/podman/pkg/domain/entities/volumes.go`
- **Purpose:** Volume-domain DTOs for create/list/inspect/remove/prune/mount/unmount/export/import.
- **Important symbols/config:** `VolumeRmOptions`, `VolumePruneOptions` (filters + `DryRun`), `VolumeExportOptions` (`io.Writer`), `VolumeImportOptions` (`io.Reader`).
- **Dependencies:** stdlib IO/url, `entities/types` aliases.
- **Integration role:** Schema for volume engine methods and Docker-compatible prune filtering behavior.
- **Risks/study notes:** Prune semantics depend on filter truthiness (`all`); ensure frontend passes canonical filter values. Import input reader closure behavior is documented and should be honored by implementations.

