# Research: sources/virtualization-containers/podman/libpod/define/exit_code_propagation.go

Source group: `group-034646-4ea8319a871a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/libpod/define/annotations.go`
- **Purpose:** Central registry of OCI/Podman annotation keys and inspect/checkpoint-related string constants.
- **Important symbols/config:** `RunOCI*` runtime hints, `InspectAnnotation*` keys, `CheckpointAnnotation*` metadata keys, kube/play-related annotations, `TotalAnnotationSizeLimitB` (256 KiB), `IsReservedAnnotation()`.
- **Dependencies:** No imports; pure constants + switch-based helper.
- **Integration role:** Shared contract between container create/runtime wiring and inspect output reconstruction.
- **Risks:** `IsReservedAnnotation()` only covers a subset; newly added reserved keys can be missed. Boolean inspect values are stringly typed (`"TRUE"/"FALSE"`), easy to misuse.
- **Study notes:** Track where annotations are written/read; this file defines policy surface and compatibility expectations.

### `sources/virtualization-containers/podman/libpod/define/autoupdate.go`
- **Purpose:** Defines label keys controlling auto-update behavior.
- **Important symbols/config:** `AutoUpdateLabel`, `AutoUpdateAuthfileLabel`.
- **Dependencies:** None.
- **Integration role:** Labels consumed by auto-update logic elsewhere.
- **Risks:** Typo in label keys silently disables intended behavior.
- **Study notes:** Follow label parsing and precedence in update controller code.

### `sources/virtualization-containers/podman/libpod/define/checkpoint_restore.go`
- **Purpose:** Data model for CRIU checkpoint/restore metrics.
- **Important symbols/config:** `CRIUCheckpointRestoreStatistics` fields mirror CRIU names and JSON keys.
- **Dependencies:** None.
- **Integration role:** API/reporting payload for checkpoint/restore observability.
- **Risks:** Unit/semantics are CRIU-defined; consumers must not reinterpret.
- **Study notes:** Compare with actual CRIU stats sources to ensure field coverage.

### `sources/virtualization-containers/podman/libpod/define/config.go`
- **Purpose:** Misc global config constants/types (names, transports, logging strings, attach streams, volume driver IDs).
- **Important symbols/config:** `NameRegex`/`RegexError` re-exported from `libnetwork/types`; `AttachStreams`; logging driver constants; `RLimitDefaultValue`; manifest transport constants.
- **Dependencies:** `bufio`, `io`, `go.podman.io/common/libnetwork/types`.
- **Integration role:** Shared defaults and type contracts across CLI/runtime layers.
- **Risks:** `NameRegex` is mutable var (not const); accidental mutation would be global.
- **Study notes:** Audit callsites for expected logging driver strings and name validation behavior.

### `sources/virtualization-containers/podman/libpod/define/container.go`
- **Purpose:** Container-level enums/constants and conversion helpers for restart policy and device throttling/weights.
- **Important symbols/config:** Restart constants/map + `ValidateRestartPolicy()`, init container type constants, k8s kind constants, `UpdateContainerDevicesLimits` conversion methods.
- **Dependencies:** `fmt`, OCI spec types (`github.com/opencontainers/runtime-spec/specs-go`).
- **Integration role:** Bridges API-friendly structs and OCI runtime structs for resource updates.
- **Risks:** `LinuxWeightDeviceToWeightDevice()` dereferences `d.Weight` pointer without nil-check; map iteration order makes slice output nondeterministic.
- **Study notes:** Check callers for nil weight safety and whether deterministic ordering is required in APIs/tests.

### `sources/virtualization-containers/podman/libpod/define/container_inspect.go`
- **Purpose:** Full schema for `podman inspect` container and exec outputs, with Docker-compat fields.
- **Important symbols/config:** `InspectContainerConfig` custom `UnmarshalJSON`/`MarshalJSON` (v4 compatibility flag), large `InspectContainerHostConfig`, network/state structs, `InspectContainerData`.
- **Dependencies:** `bytes`, `encoding/json`, `fmt`, `strings`, `time`, image `manifest`, podman `signal`.
- **Integration role:** Primary API compatibility layer translating internal config/spec state into inspect JSON.
- **Risks:** String-splitting entrypoint by spaces is lossy for quoted args; dual-format marshaling increases compatibility complexity; many “unused/TODO” fields can drift.
- **Study notes:** Validate compatibility behavior across v4/v5+ clients and mixed stop-signal formats.

### `sources/virtualization-containers/podman/libpod/define/containerstate.go`
- **Purpose:** Container and exec lifecycle status enums plus stats structs.
- **Important symbols/config:** `ContainerStatus` + `String()`/`StringToContainerStatus()`, `ContainerExecStatus`, `ContainerStats`, `ContainerNetworkStats`.
- **Dependencies:** `fmt`, `time`.
- **Integration role:** Canonical state vocabulary used by CLI/API/state machine.
- **Risks:** Uses explicit `= iota` repeatedly (works but unusual); unknown string maps to `ErrInvalidArg`.
- **Study notes:** Confirm external state strings align with Docker compatibility expectations (`configured` mapped to `"created"`).

### `sources/virtualization-containers/podman/libpod/define/diff.go`
- **Purpose:** Enum-like type for diff target scope.
- **Important symbols/config:** `DiffType`, `DiffContainer`, `DiffImage`, `DiffAll`, `String()`.
- **Dependencies:** None.
- **Integration role:** Controls whether diff operations target containers, images, or both.
- **Risks:** `DiffAll` as `0b11111111` is broad sentinel, not bitwise OR of defined flags.
- **Study notes:** Verify callers treat values as semantic enum, not strict bitmask math.

### `sources/virtualization-containers/podman/libpod/define/errors.go`
- **Purpose:** Central error taxonomy for libpod operations.
- **Important symbols/config:** Extensive `Err*` vars; some re-exported/wrapped from `libnetwork/types` and `detach`.
- **Dependencies:** `errors`, `fmt`, `go.podman.io/common/libnetwork/types`, `go.podman.io/common/pkg/detach`.
- **Integration role:** Stable error identity for `errors.Is` checks across modules and API layers.
- **Risks:** Mixed direct aliases and wrapped errors require careful `errors.Is` usage; user-facing strings become compatibility surface.
- **Study notes:** Map which errors are returned vs translated at API boundaries.

### `sources/virtualization-containers/podman/libpod/define/exec_codes.go`
- **Purpose:** Defines exit code mapping for exec failures.
- **Important symbols/config:** Exit constants `125/126/127`, `TranslateExecErrorToExitCode()`, heuristic `ExitCode(err)`.
- **Dependencies:** `errors`, `strings`, `logrus`; relies on errors from `errors.go`.
- **Integration role:** Normalizes runtime/libpod failures to expected CLI exit semantics.
- **Risks:** `ExitCode(err)` does substring matching on error text, prone to false matches/localization changes.
- **Study notes:** Prefer typed errors where possible; string heuristics are fallback.

### `sources/virtualization-containers/podman/libpod/define/exit_code_propagation.go`
- **Purpose:** Enum and parser for kube workload exit-code propagation policy.
- **Important symbols/config:** `KubeExitCodePropagation*`, `ParseKubeExitCodePropagation()`, `String()`.
- **Dependencies:** `fmt`.
- **Integration role:** Drives aggregate pod/workload success/failure behavior.
- **Risks:** Empty string defaults to `none`; may hide misconfiguration if caller expects strictness.
- **Study notes:** Confirm UX docs/CLI defaults match this parser behavior.

### `sources/virtualization-containers/podman/libpod/define/fileinfo.go`
- **Purpose:** API-friendly file metadata struct.
- **Important symbols/config:** `FileInfo` with name, mode, mtime, symlink target.
- **Dependencies:** `os`, `time`.
- **Integration role:** Returned by copy/archive/filesystem inspection APIs.
- **Risks:** `LinkTarget` semantics depend on caller populating it correctly.
- **Study notes:** Check whether mode/time are host or container namespace views in producers.

### `sources/virtualization-containers/podman/libpod/define/healthchecks.go`
- **Purpose:** Healthcheck status constants, on-failure policy parsing, update-option merging, destination validation.
- **Important symbols/config:** `HealthCheckStatus`/`String()`, defaults, `HealthCheckOnFailureAction` + parser, `UpdateHealthCheckConfig` methods, `GetValidHealthCheckDestination()`, `GlobalHealthCheckOptions`.
- **Dependencies:** `fmt`, `os`, `filepath`, `strings`, image `manifest`.
- **Integration role:** Shared healthcheck behavior for create/update and runtime reactions.
- **Risks:** `IsHealthCheckCommandSet` local variable naming is misleading; destination validation does filesystem checks at config-parse time; startup config setter hardcodes `StartPeriod="1s"`.
- **Study notes:** Trace update flows to see when “flags without command” is rejected and how startup/regular healthchecks interact.

### `sources/virtualization-containers/podman/libpod/define/info.go`
- **Purpose:** Structured output model for `podman info`.
- **Important symbols/config:** `Info`, `HostInfo`, `StoreInfo`, runtime/network/security/CPU sub-structs.
- **Dependencies:** `libnetwork/types`, `storage/pkg/idtools`.
- **Integration role:** Aggregation schema for host/runtime/storage introspection API.
- **Risks:** Many optional/dynamic maps (`map[string]any`) reduce schema strictness across versions.
- **Study notes:** Identify which fields are always populated vs backend-dependent.

### `sources/virtualization-containers/podman/libpod/define/mount.go`
- **Purpose:** Cross-platform mount type constants.
- **Important symbols/config:** `TypeDevpts`, `TypeTmpfs`, `TypeRamfs`, `TypeVolume`.
- **Dependencies:** None.
- **Integration role:** Shared mount-type vocabulary used by volume/mount parsing.
- **Risks:** None in-file; compatibility depends on consistent downstream interpretation.
- **Study notes:** Pair with platform-specific `TypeBind`.

### `sources/virtualization-containers/podman/libpod/define/mount_freebsd.go`
- **Purpose:** FreeBSD-specific bind mount type and options.
- **Important symbols/config:** `TypeBind = "nullfs"`, `BindOptions = []string{}`.
- **Dependencies:** Build tag `freebsd`.
- **Integration role:** Adapts mount semantics to FreeBSD backend.
- **Risks:** Empty `BindOptions` differs from Linux behavior.
- **Study notes:** Confirm parser/formatter handles platform divergence cleanly.

### `sources/virtualization-containers/podman/libpod/define/mount_linux.go`
- **Purpose:** Linux-specific bind mount type and options.
- **Important symbols/config:** `TypeBind = "bind"`, `BindOptions = []string{TypeBind}`.
- **Dependencies:** Build tag `linux`.
- **Integration role:** Linux mount option baseline.
- **Risks:** Callers assuming non-empty `BindOptions` must stay Linux-gated.
- **Study notes:** Compare with FreeBSD/unsupported variants for portability code paths.

### `sources/virtualization-containers/podman/libpod/define/mount_unsupported.go`
- **Purpose:** Fallback bind mount type for non-Linux/non-FreeBSD.
- **Important symbols/config:** `TypeBind = "bind"`.
- **Dependencies:** Build tag `!linux && !freebsd`.
- **Integration role:** Minimal compile support on unsupported OS targets.
- **Risks:** No `BindOptions` defined here; callers must not require it unconditionally.
- **Study notes:** Audit build-conditional references to `BindOptions`.

### `sources/virtualization-containers/podman/libpod/define/pod_inspect.go`
- **Purpose:** Schema for pod inspect output, including infra networking and resource settings.
- **Important symbols/config:** `InspectPodData`, `InspectPodInfraConfig`, `InspectPodContainerInfo`.
- **Dependencies:** `net`, `time`; reuses inspect structs from container inspect definitions.
- **Integration role:** Pod-level API representation parallel to container inspect.
- **Risks:** Mixed explicit JSON tags and default field naming can affect output consistency.
- **Study notes:** Validate how infra-only fields are omitted when `CreateInfra=false`.

### `sources/virtualization-containers/podman/libpod/define/podstate.go`
- **Purpose:** String constants for pod lifecycle states.
- **Important symbols/config:** `PodStateCreated`, `PodStateErrored`, `PodStateExited`, etc.
- **Dependencies:** None.
- **Integration role:** Shared pod status vocabulary for CLI/API.
- **Risks:** Raw string constants lack parse/validation helper in this file.
- **Study notes:** Find state transition logic elsewhere to understand when `Degraded` vs `Running` is set.

### `sources/virtualization-containers/podman/libpod/define/runtime.go`
- **Purpose:** Runtime state-store enum + container create timeout constant.
- **Important symbols/config:** `RuntimeStateStore` values (`InMemory`, `SQLite`, `BoltDB`), `ContainerCreateTimeout=240s`.
- **Dependencies:** `time`.
- **Integration role:** Config knobs for state backend selection and runtime op timeout.
- **Risks:** Timeout is globally fixed here; comments already question suitability.
- **Study notes:** Check whether timeout is overridable via config/flags.

### `sources/virtualization-containers/podman/libpod/define/sdnotify.go`
- **Purpose:** sdnotify mode constants and validator.
- **Important symbols/config:** `SdNotifyMode*`, `ValidateSdNotifyMode()`.
- **Dependencies:** `fmt`, `ErrInvalidArg`.
- **Integration role:** Input validation for `--sdnotify` and API equivalents.
- **Risks:** Empty string accepted as valid (implicit default), which may mask missing user intent.
- **Study notes:** Confirm default-mode resolution in caller code.

### `sources/virtualization-containers/podman/libpod/define/version.go`
- **Purpose:** Build/runtime version reporting model and formatter.
- **Important symbols/config:** build-time vars (`gitCommit`, `buildInfo`, `buildOrigin`), `Version` struct, `GetVersion()`.
- **Dependencies:** `runtime`, `strconv`, `time`, `go.podman.io/podman/v6/version`.
- **Integration role:** API/CLI version payload source.
- **Risks:** Invalid `buildInfo` string returns error; empty build info yields Unix epoch formatted time string.
- **Study notes:** Check build pipeline injection of ldflags to avoid misleading build timestamps.

### `sources/virtualization-containers/podman/libpod/define/volume_inspect.go`
- **Purpose:** Schema for volume inspect output plus reload result summary type.
- **Important symbols/config:** `InspectVolumeData`, `VolumeReload`.
- **Dependencies:** `time`.
- **Integration role:** Docker-compatible volume inspect API surface.
- **Risks:** `Status` and plugin-driven fields are untyped (`map[string]any`) and backend-dependent.
- **Study notes:** Review lifecycle fields (`NeedsCopyUp`, `NeedsChown`, `MountCount`) to understand volume mutation behavior.

