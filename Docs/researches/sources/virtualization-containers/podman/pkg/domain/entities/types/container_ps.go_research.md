# Research: sources/virtualization-containers/podman/pkg/domain/entities/types/container_ps.go

Source group: `group-034702-68e54f3c0284`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/artifacts.go`
- **Purpose:** Defines lightweight report DTOs for artifact lifecycle operations (`inspect`, `add`, `remove`, `list`, `push`, `pull`).
- **Important symbols:** `ArtifactInspectReport`, `ArtifactAddReport`, `ArtifactRemoveReport`, `ArtifactPushReport`, `ArtifactPullReport`; several wrap `*digest.Digest` for canonical OCI digest identity.
- **Dependencies:** `github.com/opencontainers/go-digest`, `go.podman.io/common/pkg/libartifact`.
- **Integration role:** Domain/entity response layer for CLI/API handlers that need stable, typed return payloads around artifact operations.
- **Risks/study notes:** Extensive pointer use (`*digest.Digest`, embedded `*libartifact.Artifact`) means callers must handle `nil` safely; digest pointer slices in remove reports can include partial successes/failures.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/auth.go`
- **Purpose:** Docker-compatible auth payload model for registry credentials/tokens.
- **Important symbols:** `AuthConfig` with `Username`, `Password`, `Auth`, `ServerAddress`, `IdentityToken`, `RegistryToken`, deprecated `Email`.
- **Dependencies:** None beyond std tags/comments; copied Docker API shape.
- **Integration role:** Compatibility contract for login/push/pull/auth flows where Docker-style JSON is expected.
- **Risks/study notes:** Sensitive fields are plain strings; avoid logging/serialization leaks. Deprecated `Email` persists for compatibility and should not be relied on for new logic.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/container_ps.go`
- **Purpose:** Rich container listing model (`ps`-style) plus namespace accessors.
- **Important symbols:** `ListContainer`, `ListContainerNamespaces`, methods `CGROUPNS()`, `IPC()`, `MNT()`, `NET()`, `PIDNS()`, `USERNS()`, `UTS()`.
- **Dependencies:** `time`, `go.podman.io/common/libnetwork/types` (`PortMapping`), `go.podman.io/podman/v6/pkg/ps/define` (`ContainerSize`).
- **Integration role:** Unified listing payload feeding human output and API JSON; includes runtime, networking, pod, and namespace data.
- **Risks/study notes:** Mixed machine/human fields (`Created` vs `CreatedAt`, `State` vs `Status`) can diverge. Namespace tags use Docker-style keys (`Mnt`, `Ipc`, etc.), so schema compatibility depends on tag stability.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/containers.go`
- **Purpose:** Container operation result types and update-option normalization logic.
- **Important symbols:** `ContainerStatReport`, `CheckpointReport`, `RestoreReport`, `ContainerStatsReport`, `ContainerUpdateOptions`, `ProcessSpecgen()`.
- **Dependencies:** OCI runtime spec (`specs-go`), libpod `define`, `specgen`.
- **Integration role:** Bridges CLI/API inputs to engine updates; `ProcessSpecgen()` maps deprecated `Specgen` values into explicit update fields.
- **Risks/study notes:** `ProcessSpecgen()` precedence is subtle (explicit fields win; specgen only fills nils). Deprecated `Specgen` still active path, so behavior regression risk is high during refactors. Typo in comment (`UntsetEnv`) signals potential drift between docs and field names.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/events.go`
- **Purpose:** Event envelope extending Docker event message with Podman-specific/back-compat fields.
- **Important symbols:** `Event` embedding `dockerEvents.Message`, plus `HealthStatus`, deprecated `Status`, `ID`, `From`.
- **Dependencies:** `github.com/moby/moby/api/types/events`.
- **Integration role:** Maintains Docker-compatible event stream while exposing extra/legacy fields expected by clients.
- **Risks/study notes:** Dual fields (`Action` in embedded message vs deprecated `Status`) can confuse consumers; future cleanup requires migration strategy for legacy parsers.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/generate.go`
- **Purpose:** Reports for generation commands (`systemd`, `kube yaml`, `spec`).
- **Important symbols:** `GenerateSystemdReport.Units`, `GenerateKubeReport.Reader`, `GenerateSpecReport.Data`.
- **Dependencies:** `io`.
- **Integration role:** Holds generated content in-memory or stream form for API/CLI output.
- **Risks/study notes:** `GenerateKubeReport` uses `io.Reader` (comment notes desired `io.ReadCloser`), so lifecycle/close semantics are external and easy to mishandle.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/images.go`
- **Purpose:** Comprehensive image-domain DTO set: summary, inspect/load/import/search, trust, mount, history, pull/push streaming, farm inspect, remove.
- **Important symbols:** `ImageSummary` (Docker + Podman extensions), `ImagePullReport`, `ArtifactPullProgress`, `ImagePushStream`, `ImageRemoveReport`, status enums (`ImagePullStatus*`, `ArtifactPullStatus*`).
- **Dependencies:** `time`, `pkg/inspect`, `pkg/trust`.
- **Integration role:** Central contract for image-related API/CLI operations, especially stream progress/status semantics.
- **Risks/study notes:** Multiple compatibility fields (`ID` and `Images`, pointer `IsManifestList`) require careful client interpretation. Streaming fields are context-sensitive (only valid for certain statuses). `Total int64` uses `-1` sentinel for unknown size; consumers must not treat as byte count.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/manifest.go`
- **Purpose:** Reports for manifest push/modify/remove operations.
- **Important symbols:** `ManifestPushReport`, `ManifestModifyReport`, `ManifestRemoveReport`.
- **Dependencies:** None external in this file.
- **Integration role:** Defines response schema for manifest list manipulation workflows.
- **Risks/study notes:** `ManifestModifyReport.Errors` is `[]error` (non-JSON-friendly unless custom marshaling path handles it), while `ManifestRemoveReport.Errors` is `[]string`; inconsistency can complicate API stability.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/network.go`
- **Purpose:** Network operation options/reports including inspect view and connect options.
- **Important symbols:** `NetworkPruneReport`, `NetworkReloadReport`, `NetworkConnectOptions`, `NetworkInspectReport`, `NetworkContainerInfo`.
- **Dependencies:** `go.podman.io/common/libnetwork/types`.
- **Integration role:** Wraps common networking models for domain-layer command/API responses.
- **Risks/study notes:** Embedded `PerNetworkOptions` and `Network` mean upstream schema changes propagate here. Error fields as raw `error` may not serialize consistently across interfaces.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/play.go`
- **Purpose:** Result models for `play kube` create/teardown flows.
- **Important symbols:** `PlayKubePod`, `PlayKubeVolume`, `PlayKubeReport`, alias `KubePlayReport`, `PlayKubeTeardown`, `PlaySecret`.
- **Dependencies:** Internal report types from same package (`PodStopReport`, `PodRmReport`, `VolumeRmReport`, `SecretRmReport`, `SecretCreateReport`).
- **Integration role:** Aggregates multi-resource outcomes (pods, volumes, secrets, optional service container, teardown reports).
- **Risks/study notes:** Mixed success/failure signaling (`Logs`, `ContainerErrors`, teardown report slices, optional `ExitCode`) requires consumers to inspect multiple fields before deciding command success.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/pods.go`
- **Purpose:** Pod lifecycle DTOs (pause/start/stop/rm/create/clone/kill/prune), inspect/list/stats models.
- **Important symbols:** `Pod*Report` structs, `PodStatsReport`, `PodSpec`, `PodInspectReport`, `ListPodsReport`, `ListPodContainer`.
- **Dependencies:** `time`, libpod `define`, `specgen`.
- **Integration role:** Standardized pod operation outputs across CLI/API and tooling.
- **Risks/study notes:** Error representation is inconsistent (`Err`, `Errs []error`, `RemovedCtrs map[string]error`), so downstream handling must branch by report type. `PodSpec` wraps `PodSpecGenerator`, suggesting an abstraction point that may evolve.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/secrets.go`
- **Purpose:** Secret spec/driver/version models and create/list/remove/info reports.
- **Important symbols:** `SecretSpec`, `SecretDriverSpec`, `SecretCreateReport`, `SecretInfoReport`, `SecretInfoReportCompat`.
- **Dependencies:** `time`.
- **Integration role:** Encodes both native and compatibility secret representations (notably compat version wrapper).
- **Risks/study notes:** `SecretData` is optional but sensitive; audit output paths to prevent accidental disclosure. Time fields exist in both string (`List`) and `time.Time` (`Info`) forms, so format normalization may be needed.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/system.go`
- **Purpose:** System-level options/reports for service startup, storage check, prune, migrate, df, version, auth, locks, registries, unshare.
- **Important symbols:** `ServiceOptions`, `SystemCheckOptions/Report`, `SystemPruneOptions/Report`, `SystemDf*`, `SystemVersionReport`, `AuthReport`, `LocksReport`.
- **Dependencies:** `time`, libpod `define`, `pkg/domain/entities/reports`.
- **Integration role:** Consolidates cross-subsystem operational models used by system/admin commands and API endpoints.
- **Risks/study notes:** Many optional/aggregated fields can be partially populated depending on mode (local vs tunnel, quick vs repair). `SystemCheckReport` maps and booleans encode nuanced diagnostics; consumers should not reduce to a single pass/fail bit.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/types.go`
- **Purpose:** Shared top-level types for version/build/create responses and build option composition.
- **Important symbols:** `Version`, `SystemComponentVersion`, `ContainerCreateResponse`, `BuildOptions`, `BuildReport`, `IDResponse`, `FarmBuildOptions`.
- **Dependencies:** `os`, `go.podman.io/buildah/define`.
- **Integration role:** Core compatibility layer for engine-style version endpoints and image build orchestration inputs.
- **Risks/study notes:** `BuildOptions` embeds external `BuildOptions` plus resource handles (`LogFileToClose`, `TmpDirToClose`), so ownership/cleanup discipline is required to avoid leaks. `Version` includes deprecated fields retained for client compatibility.

### `sources/virtualization-containers/podman/pkg/domain/entities/types/volumes.go`
- **Purpose:** Volume create options and operation reports (rm/inspect/list/reload/mount/unmount/config response).
- **Important symbols:** `VolumeCreateOptions`, `VolumeRmReport`, `VolumeInspectReport`, `VolumeListReport`, `VolumeReloadReport`, `VolumeMountReport`, `VolumeConfigResponse`.
- **Dependencies:** libpod `define` (`InspectVolumeData`, `VolumeReload`).
- **Integration role:** Domain schema for volume management commands and API responses.
- **Risks/study notes:** `Label` and `Labels` coexist, with `Labels` preferred and overriding `Label`; callers should avoid sending both unless intentionally relying on precedence. Pointer UID/GID fields distinguish unset from zero and must be handled correctly.

