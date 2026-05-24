# Research: sources/virtualization-containers/podman/pkg/domain/infra/tunnel/auto-update.go

Source group: `group-034710-adc3795fbc71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/artifact.go`
- **Purpose:** Remote (`tunnel`) implementation of artifact lifecycle operations (extract/inspect/list/pull/push/rm/add) via bindings.
- **Important symbols/config:** `ArtifactAdd` multi-blob append behavior, `artifactAddErrorCleanup`, `addArtifact`, TLS toggles from `types.OptionalBool`.
- **Dependencies:** `pkg/bindings/artifacts`, `internal/localapi`, `errorhandling.ErrorModel`, `logrus`.
- **Integration role:** Maps CLI/domain `entities.*Options` to API binding options; attempts local fast-path (`AddLocal`) when path is on server machine, then falls back to streaming upload.
- **Risks:** Partial-add cleanup only triggers after first blob; local fast-path fallback depends on response-code heuristics (404/405); `ArtifactExtractTarStream` is explicitly unimplemented.
- **Study notes:** Good example of remote client compatibility shims (`localapi` detection + fallback) and transactional cleanup pattern.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/auto-update.go`
- **Purpose:** Stub for container auto-update in remote mode.
- **Important symbols/config:** `AutoUpdate` returns `[]error{errors.New("not implemented")}`.
- **Dependencies:** Only `entities`.
- **Integration role:** Satisfies engine interface while signaling unsupported feature.
- **Risks:** Callers must handle non-empty error slice with nil reports.
- **Study notes:** Track alongside other remote-only unsupported operations for parity gaps.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/containers.go`
- **Purpose:** Core remote container engine implementation: run/start/stop/exec/logs/checkpoint/restore/list/inspect/copy/stats/etc.
- **Important symbols/config:** `ContainerWait` (`ExitFirstMatch` goroutine fan-out), `startAndAttach`, `makeExecConfig`, `ContainerRun` checkpoint-image restore path, `ContainerRm` dedupe via `alreadyRemoved`, many “not supported” methods.
- **Dependencies:** `pkg/bindings/containers` (+ `images`), `define`, `specgen`, `util`, `errorhandling`, `handlers.ExecCreateConfig`, `config`.
- **Integration role:** Primary adapter from domain entities to REST bindings, including behavior normalization (ignore/no-such handling, raw-input tracking, auto-remove cleanup).
- **Risks:** Complex attach/wait concurrency surfaces race/cancel edge cases; `ContainerRestore` error-path handling looks fragile (possible nil/duplicate report path); several feature gaps for remote mode (`runlabel`, `cleanup`, mount/unmount, `--no-session`, stop service).
- **Study notes:** This file is the tunnel behavior center; compare against local/native engine for semantic parity and error-model mapping TODOs.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/events.go`
- **Purpose:** Streams system events from remote API into libpod event result channel.
- **Important symbols/config:** Filter parser from `key=value` strings; bridge goroutine converting `entities.Event` to `events.ReadResult`.
- **Dependencies:** `pkg/bindings/system`, `libpod/events`, `entities`.
- **Integration role:** Connects remote event stream to callers expecting libpod-shaped event results.
- **Risks:** Invalid filter string hard-fails; channel bridge adds goroutine lifecycle coupling to `system.Events`.
- **Study notes:** Simple but important protocol translation boundary.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/farm.go`
- **Purpose:** Remote farm-node metadata and platform inspection for image-build farm features.
- **Important symbols/config:** `remoteFarmImageBuilderDriver`, `fetchInfo`, `FarmNodeInspect` with `sync.Once` caching.
- **Dependencies:** `pkg/bindings/system.Info`, `entities.FarmInspectReport`.
- **Integration role:** Supplies node identity/driver/platforms to higher-level farm orchestration.
- **Risks:** Cached platform info may go stale after runtime/environment changes.
- **Study notes:** Shows shared `FarmNode` state usage from `runtime.go`.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/healthcheck.go`
- **Purpose:** Remote healthcheck execution wrapper.
- **Important symbols/config:** `HealthCheckRun` delegates directly to `containers.RunHealthCheck`.
- **Dependencies:** `pkg/bindings/containers`, `define.HealthCheckResults`.
- **Integration role:** Thin passthrough for healthcheck command path.
- **Risks:** No option mapping yet (`entities.HealthCheckOptions` unused).
- **Study notes:** Candidate for future option support expansion.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/helpers.go`
- **Purpose:** Shared lookup helpers for resolving container/pod identifiers in remote mode.
- **Important symbols/config:** `getContainersAndInputByContext`, `getPodsByContext`, `ignore` behavior, full-ID matching after inspect.
- **Dependencies:** `pkg/bindings/containers`, `pkg/bindings/pods`, `define`, `errorhandling`.
- **Integration role:** Canonical name/ID resolution layer used by most container/pod operations; preserves `rawInputs` for reporting.
- **Risks:** List-then-inspect workflow can diverge/race with live state; FIXME notes likely semantic mismatch of `ignore`; O(n*m) lookup cost.
- **Study notes:** High-value file for understanding remote parity tradeoffs and ambiguity avoidance (`#7837` reference in comments).

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/images.go`
- **Purpose:** Remote image engine implementation (list/pull/push/load/save/build/search/tag/inspect/etc).
- **Important symbols/config:** TLS/auth/retry option mapping; local fast-paths (`LoadLocal`, `BuildFromServerContext`) with fallback; save format handling for `oci-dir`/`docker-dir`.
- **Dependencies:** `pkg/bindings/images`, `internal/localapi`, `errorhandling.ErrorModel`, `archive/chrootarchive`, `reference`, `types.OptionalBool`.
- **Integration role:** Main adapter for image workflows in remote client, including platform quirks (Windows `/dev/stdout`, Hyper-V localapi disable).
- **Risks:** Feature gaps (decrypt/encrypt/signers/sign not supported); fallback behavior depends on response-code contract; save/export path handling has cross-platform complexity.
- **Study notes:** Good reference for robust remote fallback patterns and option plumbing breadth.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/kube.go`
- **Purpose:** Remote wrappers for generate/play/apply Kubernetes/systemd artifacts.
- **Important symbols/config:** `GenerateSystemd`, `GenerateKube`, `PlayKube`, `PlayKubeDown`, `KubeApply`; OptionalBool handling for TLS/start.
- **Dependencies:** `pkg/bindings/generate`, `kube`, `play`, `types.OptionalBool`.
- **Integration role:** Exposes kube-oriented CLI/domain workflows over tunnel API.
- **Risks:** `GenerateSpec` explicitly unsupported remotely.
- **Study notes:** Option mapping is straightforward and mostly exhaustive.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/manifest.go`
- **Purpose:** Remote manifest-list/index operations (create/add/annotate/inspect/push/remove/clear).
- **Important symbols/config:** `mergeAnnotations`, `ManifestAddArtifact`, `ManifestPush` (optional remove-after-push), annotation parsing via `key=value`.
- **Dependencies:** `pkg/bindings/manifests`, `pkg/bindings/images`, `env.Join`, `types.OptionalBool`, `slices`.
- **Integration role:** Handles manifest and artifact-manifest composition in remote image pipeline.
- **Risks:** Annotation parsing hard-fails on malformed entries; remove-after-push returns only first remove error.
- **Study notes:** Useful for studying dual annotation inputs (`map` + repeated string flags) merge precedence.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/network.go`
- **Purpose:** Remote network CRUD/connect/disconnect/prune wrappers.
- **Important symbols/config:** `NetworkUpdate`, `NetworkCreate` (`IgnoreIfExists` in extra options), `NetworkRm` timeout/force.
- **Dependencies:** `pkg/bindings/network`, `libnetwork/types`, `errorhandling.ErrorModel`.
- **Integration role:** Maps domain network commands to API bindings with partial multi-object error aggregation.
- **Risks:** `NetworkReload` unimplemented; inspect error handling tied to HTTP model type.
- **Study notes:** Compare with local backend for reload behavior gap.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/pods.go`
- **Purpose:** Remote pod lifecycle/log/stats/top/inspect management.
- **Important symbols/config:** `getPodsByContext` usage across ops, `PodLogs` converts to container logs options, signal validation in `PodKill`.
- **Dependencies:** `pkg/bindings/pods`, `define`, `util.ParseSignal`, `errorhandling`.
- **Integration role:** Pod-level facade over bindings with familiar report shaping.
- **Risks:** `PodClone` returns `(nil, nil)` (silent stub); behavior differs by pod state checks (e.g., unpause only paused/degraded).
- **Study notes:** Mostly repetitive wrappers; good for consistency checks and unsupported-feature audit.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/quadlet.go`
- **Purpose:** Stubbed quadlet operations for remote client.
- **Important symbols/config:** Shared `errNotImplemented` returned by all methods.
- **Dependencies:** `entities`.
- **Integration role:** Interface compliance with explicit remote limitation.
- **Risks:** All quadlet workflows unavailable remotely.
- **Study notes:** Centralized error constant keeps messaging consistent.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/runtime.go`
- **Purpose:** Defines tunnel engine structs and signal-proxy utility.
- **Important symbols/config:** `ImageEngine`, `ContainerEngine`, `SystemEngine`, `FarmNode` cached platform fields, `remoteProxySignals`.
- **Dependencies:** `pkg/signal`, `define`, `logrus`, `syscall`.
- **Integration role:** Base runtime types shared by all tunnel files; signal forwarding used in attach/run/start paths.
- **Risks:** `remoteProxySignals` assumes `os.Signal` type-asserts to `syscall.Signal`; goroutine runs until signal channel closes.
- **Study notes:** Important glue file for shared context and runtime behavior.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/secrets.go`
- **Purpose:** Remote secret management (create/inspect/list/remove/exists).
- **Important symbols/config:** `SecretCreate` option mapping, `SecretInspect` 404-to-soft-error behavior, `SecretRm` supports `--all`.
- **Dependencies:** `pkg/bindings/secrets`, `errorhandling.ErrorModel`.
- **Integration role:** Secret command adapter with per-item report generation.
- **Risks:** `SecretList` discards returned error (`secrs, _ := ...`); remove flow inspects then removes by input name, which may differ from canonical ID.
- **Study notes:** Error handling here is less consistent than neighboring files; good candidate for hardening.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/system.go`
- **Purpose:** Remote system-level operations (info/prune/check/df/version) plus unsupported stubs.
- **Important symbols/config:** `SystemPrune` filter/build/external flags, `SystemCheck` duration serialization, `SetupRootless` panics.
- **Dependencies:** `pkg/bindings/system`, `define.Info`, `entities`.
- **Integration role:** System-engine adapter for administrative commands over remote API.
- **Risks:** `SetupRootless` uses panic (stronger failure mode than error return); several operations unsupported (`migrate`, `renumber`, `reset`, `unshare`, `locks`).
- **Study notes:** Distinguish panic-path from normal unsupported-error paths in callers/tests.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/trust.go`
- **Purpose:** Stub trust-policy operations for remote image engine.
- **Important symbols/config:** `ShowTrust`, `SetTrust` both return `not implemented`.
- **Dependencies:** `entities`.
- **Integration role:** Interface placeholder for trust subcommands.
- **Risks:** Trust configuration cannot be managed through this remote engine path.
- **Study notes:** Another explicit parity gap area.

## `sources/virtualization-containers/podman/pkg/domain/infra/tunnel/volumes.go`
- **Purpose:** Remote volume operations (create/rm/inspect/prune/list/exists/export/import) with unsupported mount/reload features.
- **Important symbols/config:** `VolumeRm` expands `--all` to names list; inspect supports `opts.All`; prune supports `DryRun`.
- **Dependencies:** `pkg/bindings/volumes`, `entities/reports`, `errorhandling.ErrorModel`.
- **Integration role:** Volume command adapter with per-volume report pattern.
- **Risks:** `--all` paths may duplicate user-specified names; mount/unmount/reload not supported; no batch error aggregation beyond per-item reports.
- **Study notes:** Consistent with network/pod/container report style; inspect uses soft 404 collection pattern.

