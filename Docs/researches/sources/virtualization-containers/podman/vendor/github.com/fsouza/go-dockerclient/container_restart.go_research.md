# Research: sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_restart.go

Source group: `group-035248-d7b2cb28f25b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: group-035248-d7b2cb28f25b

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/.gitattributes`
- **Purpose:** Normalize text files in this vendored module.
- **Important config:** `* text=auto eol=lf` enforces LF line endings.
- **Dependencies:** Git attribute handling.
- **Integration role:** Prevents cross-platform line-ending drift in vendor updates.
- **Risks / study notes:** On Windows checkouts, CRLF conversion is suppressed in repo content; good for stable diffs.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/.gitignore`
- **Purpose:** Ignore a test-only symlink artifact.
- **Important config:** `testing/data/symlink`.
- **Dependencies:** Git ignore rules.
- **Integration role:** Keeps local test fixtures from polluting VCS state.
- **Risks / study notes:** Very narrow ignore rule; low risk of hiding unrelated files.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/.golangci.yaml`
- **Purpose:** Lint/format policy for upstream package.
- **Important config:** `version: "2"`, no default linters, explicit formatter enable (`gofumpt`, `goimports`), generated code and `third_party|builtin|examples` exclusions.
- **Dependencies:** `golangci-lint`, gofumpt, goimports.
- **Integration role:** Defines contributor quality gates; useful when rebasing vendor.
- **Risks / study notes:** `@latest` tool installation in Makefile can shift behavior over time vs pinned toolchain.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/DOCKER-LICENSE`
- **Purpose:** Points to Docker Apache-2.0 license for borrowed code.
- **Important config/symbols:** Link to Docker `LICENSE` in upstream repo.
- **Dependencies:** Legal/compliance artifact.
- **Integration role:** Documents third-party license obligations in vendored tree.
- **Risks / study notes:** URL references `HEAD`; legal audits may prefer immutable commit references.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/LICENSE`
- **Purpose:** Main package license (BSD-style 3-clause).
- **Important config/symbols:** Redistribution + disclaimer terms.
- **Dependencies:** Legal/compliance artifact.
- **Integration role:** Governs use/distribution in Podman vendoring.
- **Risks / study notes:** Ensure downstream NOTICE/license bundling includes both this and Docker-derived license material.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/Makefile`
- **Purpose:** Local dev/test/lint entrypoints.
- **Important symbols:** `RACE_FLAG` only on `amd64`; targets `test`, `lint`, `integration`.
- **Dependencies:** Go toolchain, `golangci-lint`, `staticcheck`.
- **Integration role:** Upstream CI parity reference.
- **Risks / study notes:** Installs lint tools from moving refs (`latest`, `master`), so reproducibility is weak.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/README.md`
- **Purpose:** Package scope and usage guide.
- **Important points:** Legacy-but-maintained Docker Remote API client; recommends official Docker SDK for new projects.
- **Dependencies:** Docker API env vars and TLS cert path conventions.
- **Integration role:** Clarifies why this vendor exists and expected feature lag.
- **Risks / study notes:** Explicitly states demand-driven feature support; assume API lag and verify endpoint coverage before relying on newest Docker features.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/auth.go`
- **Purpose:** Registry auth models, docker config parsing, auth checks, credential helper integration.
- **Important symbols:** `AuthConfiguration`, `AuthConfigurations`, `AuthConfigurations119`, `NewAuthConfigurationsFromDockerCfg`, `AuthCheckWithContext`, `NewAuthConfigurationsFromCredsHelpers`.
- **Dependencies:** JSON/base64 parsing, Docker config files, external `docker-credential-*` executables.
- **Integration role:** Supplies auth headers (`X-Registry-Auth` / `X-Registry-Config`) used by image/plugin registry operations.
- **Risks / study notes:** Falls back across multiple config paths; plaintext credentials support and helper invocation introduce security/portability concerns. Token precedence zeroes password when identity/registry tokens exist.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/change.go`
- **Purpose:** Container filesystem change representation.
- **Important symbols:** `ChangeType` (`Modify/Add/Delete`), `Change`, `(*Change).String()`.
- **Dependencies:** `fmt`.
- **Integration role:** Used by `ContainerChanges` response decoding.
- **Risks / study notes:** Unknown `Kind` renders blank prefix in `String()`; consumers should not rely solely on string form for logic.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/client.go`
- **Purpose:** Core Docker API client transport, versioning, request/stream/hijack plumbing.
- **Important symbols:** `Client`, `APIVersion`, constructors (`NewClient*`, `NewVersioned*`), `do`, `stream`, `hijack`, `queryStringVersion`, error types.
- **Dependencies:** `net/http`, `tls/x509`, unix/npipe schemes, Moby `stdcopy` and `jsonmessage`.
- **Integration role:** Foundation used by all higher-level container/image/network/volume/plugin methods.
- **Risks / study notes:** API-version negotiation is lazy and path-dependent; some methods inspect `serverAPIVersion` before guaranteed check. TLS config sets `InsecureSkipVerify` if no CA is provided.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/client_unix.go`
- **Purpose:** Unix-specific native socket transport setup.
- **Important symbols:** `defaultHost = unix:///var/run/docker.sock`, `initializeNativeClient`.
- **Dependencies:** unix-domain sockets via `net.Conn`.
- **Integration role:** Overrides HTTP transport dial path for local Docker socket.
- **Risks / study notes:** Proxy disabled explicitly; custom dialer behavior is central for rootless/alternate socket paths.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/client_windows.go`
- **Purpose:** Windows named-pipe transport setup.
- **Important symbols:** `defaultHost = npipe:////./pipe/docker_engine`, `pipeDialer`, `initializeNativeClient`.
- **Dependencies:** `github.com/Microsoft/go-winio`.
- **Integration role:** Enables Docker API over named pipe; sets custom `Dialer`.
- **Risks / study notes:** TLS unsupported for non-`net.Dialer` paths elsewhere (`ErrTLSNotSupported`), so transport assumptions differ from Unix/TCP.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container.go`
- **Purpose:** Container domain models and key helper logic (state strings, port mapping).
- **Important symbols:** `Container`, `Config`, `HostConfig`, `State`, `NetworkSettings`, `RestartPolicy` types, `State.String/StateString`, `PortMappingAPI`.
- **Dependencies:** `github.com/docker/go-units`, time, strconv.
- **Integration role:** Shared schema for inspect/create/update/start APIs throughout client package.
- **Risks / study notes:** Struct spans many Docker API generations; deprecated fields retained. `PortMappingAPI` ignores parse errors (`_`), so invalid numeric ports silently coerce to zero values.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_archive.go`
- **Purpose:** Upload/download tar archives to/from container filesystem.
- **Important symbols:** `UploadToContainerOptions`, `DownloadFromContainerOptions`, corresponding methods.
- **Dependencies:** `stream` pipeline, query encoding.
- **Integration role:** Filesystem data transfer endpoint wrapper (`/containers/{id}/archive`).
- **Risks / study notes:** Caller must provide valid tar stream and destination paths; inactivity timeout only on download side.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_attach.go`
- **Purpose:** Attach client streams to running container (blocking or non-blocking).
- **Important symbols:** `AttachToContainerOptions`, `AttachToContainerNonBlocking`, `Success` handshake channel.
- **Dependencies:** `hijack` transport.
- **Integration role:** Interactive TTY/stdin/stdout/stderr session support.
- **Risks / study notes:** `Success` must be unbuffered per contract; misuse can deadlock. Empty container ID maps to `NoSuchContainer`.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_changes.go`
- **Purpose:** Retrieve filesystem diffs for container.
- **Important symbols:** `Client.ContainerChanges`.
- **Dependencies:** `Change` model, HTTP GET decode.
- **Integration role:** Convenience wrapper for `/containers/{id}/changes`.
- **Risks / study notes:** NotFound is translated to `NoSuchContainer`; other API errors pass through.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_commit.go`
- **Purpose:** Commit container changes into a new image.
- **Important symbols:** `CommitContainerOptions`, `CommitContainer`.
- **Dependencies:** `Config` as `Run` payload, JSON decode to `Image`.
- **Integration role:** Bridges container lifecycle to image lifecycle.
- **Risks / study notes:** NotFound mapped only to container absence; repository/tag validity errors are returned raw.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_copy.go`
- **Purpose:** Legacy copy-from-container API wrapper (deprecated).
- **Important symbols:** `CopyFromContainerOptions`, `CopyFromContainer`.
- **Dependencies:** server API version check (`apiVersion124` cutoff).
- **Integration role:** Backward compatibility for pre-1.12 Docker engines.
- **Risks / study notes:** Explicitly errors on modern engines; callers should migrate to `DownloadFromContainer`.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_create.go`
- **Purpose:** Create container with optional host/networking config.
- **Important symbols:** `CreateContainerOptions`, `ErrContainerAlreadyExists`, `CreateContainer`.
- **Dependencies:** composed request body combining `Config`, `HostConfig`, `NetworkingConfig`.
- **Integration role:** Primary container creation entrypoint.
- **Risks / study notes:** Includes workaround for Docker 17.09 returning `400 Conflict.` instead of `409`; error message parsing can be brittle.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_export.go`
- **Purpose:** Export full container filesystem as tar stream.
- **Important symbols:** `ExportContainerOptions`, `ExportContainer`.
- **Dependencies:** stream handling with optional inactivity timeout.
- **Integration role:** Backup/migration style data extraction path.
- **Risks / study notes:** Empty ID treated as `NoSuchContainer`; output stream backpressure behavior depends on caller.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_inspect.go`
- **Purpose:** Inspect container with optional `size` and context.
- **Important symbols:** `InspectContainerWithOptions`, `InspectContainerOptions`.
- **Dependencies:** JSON decode into `Container`.
- **Integration role:** Core read API for state/config introspection.
- **Risks / study notes:** Deprecated wrappers still present; prefer options form for new call sites.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_kill.go`
- **Purpose:** Send signal to container.
- **Important symbols:** `KillContainerOptions`, `KillContainer`.
- **Dependencies:** `Signal` type, query encoding.
- **Integration role:** Hard-stop/control-plane operation.
- **Risks / study notes:** Maps conflict to `ContainerNotRunning`; signal validity not prevalidated client-side.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_list.go`
- **Purpose:** List containers with filters and pagination-style fields.
- **Important symbols:** `ListContainersOptions`, `ListContainers`.
- **Dependencies:** JSON decode into `[]APIContainers`.
- **Integration role:** Broad inventory endpoint used by orchestration and CLI-like views.
- **Risks / study notes:** `Filters` must match daemon-supported keys; no client-side schema validation.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_logs.go`
- **Purpose:** Stream or fetch container logs.
- **Important symbols:** `LogsOptions`, `Logs`.
- **Dependencies:** `stream` with raw vs multiplexed output.
- **Integration role:** Operational observability path for containers.
- **Risks / study notes:** `Tail` defaults to `"all"`; can be heavy for large logs if caller omits constraints.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_pause.go`
- **Purpose:** Pause running container.
- **Important symbols:** `PauseContainer`.
- **Dependencies:** simple POST endpoint wrapper.
- **Integration role:** Runtime control state transitions.
- **Risks / study notes:** Only NotFound mapped; other invalid-state errors are passed through raw.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_prune.go`
- **Purpose:** Prune stopped containers.
- **Important symbols:** `PruneContainersOptions`, `PruneContainersResults`, `PruneContainers`.
- **Dependencies:** filters + JSON decode.
- **Integration role:** Cleanup/GC operation.
- **Risks / study notes:** Potentially destructive; caller should scope `Filters` carefully.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_remove.go`
- **Purpose:** Remove container with force/volume options.
- **Important symbols:** `RemoveContainerOptions`, `RemoveContainer`.
- **Dependencies:** DELETE + query params.
- **Integration role:** Container lifecycle teardown.
- **Risks / study notes:** Only NotFound mapped; conflict/running errors depend on daemon response and are not normalized.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_rename.go`
- **Purpose:** Rename existing container.
- **Important symbols:** `RenameContainerOptions`, `RenameContainer`.
- **Dependencies:** query string includes new name.
- **Integration role:** Metadata update operation.
- **Risks / study notes:** No specialized error mapping (name collisions etc. returned generically).

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_resize.go`
- **Purpose:** Resize container TTY dimensions.
- **Important symbols:** `ResizeContainerTTY`.
- **Dependencies:** `h`/`w` query params.
- **Integration role:** Interactive terminal UX support.
- **Risks / study notes:** No validation for negative/zero sizes before request.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_restart.go`
- **Purpose:** Restart policy helpers + restart operation.
- **Important symbols:** `RestartPolicy`, constructors (`AlwaysRestart`, etc.), `RestartContainer`.
- **Dependencies:** POST restart endpoint.
- **Integration role:** Runtime resilience configuration and action.
- **Risks / study notes:** Policy helper returns strings without client-side daemon compatibility checks.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_start.go`
- **Purpose:** Start container with API-version-aware hostConfig behavior.
- **Important symbols:** `StartContainer`, `StartContainerWithContext`, internal `startContainer`.
- **Dependencies:** server API version check vs `apiVersion124`.
- **Integration role:** Handles Docker API contract change where body stopped being accepted.
- **Risks / study notes:** Uses `checkAPIVersion()` without handling returned error in one branch; can leave `serverAPIVersion` nil and continue.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_stats.go`
- **Purpose:** Stream container resource stats over JSON event stream.
- **Important symbols:** large `Stats` schema, `StatsOptions`, `Client.Stats`.
- **Dependencies:** `stream` raw JSON mode, `io.Pipe`, goroutines/channels.
- **Integration role:** Monitoring/metrics integration point.
- **Risks / study notes:** Concurrency-heavy; caller must manage `Done` and consume `Stats` channel to avoid goroutine/resource issues.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_stop.go`
- **Purpose:** Stop container with timeout and optional context.
- **Important symbols:** `StopContainer`, `StopContainerWithContext`, internal `stopContainer`.
- **Dependencies:** POST stop endpoint.
- **Integration role:** Graceful shutdown path.
- **Risks / study notes:** NotModified mapped to `ContainerNotRunning`; status handling depends on `do()` behavior for non-2xx.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_top.go`
- **Purpose:** List processes running inside container.
- **Important symbols:** `TopResult`, `TopContainer`.
- **Dependencies:** optional `ps_args` query param, JSON decode.
- **Integration role:** Runtime introspection/debugging.
- **Risks / study notes:** `psArgs` is inserted without URL escaping in format string path composition.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_unpause.go`
- **Purpose:** Resume paused container.
- **Important symbols:** `UnpauseContainer`.
- **Dependencies:** simple POST endpoint wrapper.
- **Integration role:** Complements pause operation in lifecycle controls.
- **Risks / study notes:** Same minimal error normalization as pause.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_update.go`
- **Purpose:** Update resource constraints/restart policy for existing container.
- **Important symbols:** `UpdateContainerOptions`, `UpdateContainer`.
- **Dependencies:** JSON POST payload.
- **Integration role:** Live tuning path for host runtime settings.
- **Risks / study notes:** Many fields are API-version-sensitive/deprecated; client does not gate them by version here.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/container_wait.go`
- **Purpose:** Block until container exits and return exit code.
- **Important symbols:** `WaitContainer`, `WaitContainerWithContext`, `waitContainer`.
- **Dependencies:** decode `StatusCode` response struct.
- **Integration role:** Synchronization primitive for lifecycle workflows.
- **Risks / study notes:** Endpoint behavior differs across Docker API versions (newer wait conditions exist) but wrapper stays simple.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/distribution.go`
- **Purpose:** Inspect image distribution metadata from registry.
- **Important symbols:** `InspectDistribution`.
- **Dependencies:** `github.com/moby/moby/api/types/registry`.
- **Integration role:** Provides digest/platform data for image provenance checks.
- **Risks / study notes:** No specialized auth handling here; relies on daemon-side registry access context.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/env.go`
- **Purpose:** Utility wrapper for Docker-style `KEY=VALUE` env lists.
- **Important symbols:** `Env` methods (`Get`, `GetBool`, `SetJSON`, `Decode`, `Map`, etc.).
- **Dependencies:** JSON marshal/unmarshal and string/int conversion.
- **Integration role:** Used by version/info decoding and generic key-value handling.
- **Risks / study notes:** `Set` appends duplicates; later values overwrite earlier in `Map()`. `GetInt/GetInt64` return `-1` on parse failure, which may collide with valid semantic values.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/event.go`
- **Purpose:** Event streaming subsystem with listener registry, reconnect, and old/new API event normalization.
- **Important symbols:** `EventsOptions`, `APIEvents`, `eventMonitoringState`, `AddEventListenerWithOptions`, `eventHijack`, `transformEvent`.
- **Dependencies:** `httputil.ClientConn` hijack pattern, channels/locks/atomics, reconnection backoff.
- **Integration role:** Shared daemon event bus for consumers in-process.
- **Risks / study notes:** Complex concurrency lifecycle (enable/disable/listeners) and deprecated `httputil.ClientConn` reliance; typoed `listernersCount` is harmless but indicates legacy maintenance.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/exec.go`
- **Purpose:** Docker exec lifecycle (create/start/inspect/resize).
- **Important symbols:** `CreateExecOptions`, `StartExecOptions`, `StartExecNonBlocking`, `InspectExec`, `NoSuchExec`.
- **Dependencies:** API version gates (`Env >=1.25`, `WorkingDir >=1.35`), hijack/stream mechanics.
- **Integration role:** Command execution inside running containers.
- **Risks / study notes:** Version checks depend on `serverAPIVersion`; like other sites, initial `checkAPIVersion()` errors are not always surfaced before comparisons.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/image.go`
- **Purpose:** Image model definitions and all major image operations (list/inspect/pull/push/build/import/export/tag/prune/search).
- **Important symbols:** `Image`, `APIImages`, `BuildImageOptions`, `PullImageOptions`, `PushImageOptions`, `headersWithAuth`, `versionedAuthConfigs`.
- **Dependencies:** auth headers from `auth.go`, tar context creation from `tar.go`, API version checks, stream pipeline.
- **Integration role:** Central image lifecycle API surface used by higher-level tooling.
- **Risks / study notes:** Highly version-conditional behavior; build query composition is complex. `ExportImages` uses `requestedAPIVersion` directly and may panic if nil in some call paths.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/misc.go`
- **Purpose:** Misc daemon endpoints and utility parsing.
- **Important symbols:** `Version`, `DockerInfo`, `Info`, `ParseRepositoryTag`, JSON wrappers for `NetIPNet`.
- **Dependencies:** generic request/JSON decode, net CIDR parsing.
- **Integration role:** System metadata and repository/tag parsing helpers reused across workflows.
- **Risks / study notes:** `ParseRepositoryTag` intentionally ignores digests after `@`; callers needing digest preservation must handle separately.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/network.go`
- **Purpose:** Network models and CRUD/connect/disconnect/prune operations.
- **Important symbols:** `Network`, `CreateNetworkOptions`, `EndpointConfig`, `ConnectNetwork`, `NoSuchNetwork*`.
- **Dependencies:** JSON encode/decode, filters via serialized maps.
- **Integration role:** Network control plane wrappers around Docker network API.
- **Risks / study notes:** `ErrNetworkAlreadyExists` declared but not actively mapped in `CreateNetwork`; callers may need status/message inspection.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/plugin.go`
- **Purpose:** Docker plugin management (install/list/inspect/remove/enable/disable/create/push/configure/privileges).
- **Important symbols:** `PluginDetail`, `InstallPluginOptions`, `GetPluginPrivilegesWithOptions`, `NoSuchPlugin`.
- **Dependencies:** auth headers, JSON models, stream-body consumption for pulls.
- **Integration role:** Extends client beyond container/image/network to daemon plugin subsystem.
- **Risks / study notes:** API behavior varies by daemon version (e.g., remove response body may be empty); code handles this partially.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/registry_auth.go`
- **Purpose:** Small internal interface for auth header payload polymorphism.
- **Important symbols:** `registryAuth` (`isEmpty`, `headerKey`).
- **Dependencies:** Implemented by `AuthConfiguration`, `AuthConfigurations`, `AuthConfigurations119`.
- **Integration role:** Allows unified `headersWithAuth` handling across API versions.
- **Risks / study notes:** Interface is intentionally minimal; correctness relies on implementers encoding expected header schema.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/signal.go`
- **Purpose:** Linux signal constants for `KillContainer`.
- **Important symbols:** `Signal` type and `SIG*` constants.
- **Dependencies:** none beyond container kill API query serialization.
- **Integration role:** Stronger typing for signal argument in kill calls.
- **Risks / study notes:** Numeric values are Linux-oriented; portability to non-Linux daemon semantics is not addressed here.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/system.go`
- **Purpose:** `/system/df` disk usage models and query method.
- **Important symbols:** `DiskUsage`, `ImageSummary`, `VolumeUsageData`, `DiskUsageOptions`, `DiskUsage`.
- **Dependencies:** JSON decode of daemon disk accounting data.
- **Integration role:** Capacity/cleanup planning endpoint.
- **Risks / study notes:** `VirtualSize` still present despite API deprecation trends; consumers should prefer current fields where available.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/tar.go`
- **Purpose:** Build-context tar generation and `.dockerignore` handling.
- **Important symbols:** `createTarStream`, `validateContextDirectory`, `parseDockerignore`.
- **Dependencies:** `moby/go-archive`, `moby/patternmatcher`, filesystem walk.
- **Integration role:** Core support for `BuildImage` when using local context dirs.
- **Risks / study notes:** Error text typo references `.dockerfileignore`; excludes parsing is simplistic newline split (no advanced parsing). Validates readability early, which can fail builds before daemon call.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/tls.go`
- **Purpose:** Custom TLS dial helper with close-write support for hijacked connections.
- **Important symbols:** `tlsClientCon`, `tlsDialWithDialer`, `copyTLSConfig`.
- **Dependencies:** `crypto/tls`, `net.Dialer`, handshake timeout logic.
- **Integration role:** Enables interactive APIs over TLS where half-close semantics are needed.
- **Risks / study notes:** Timeout path sends empty-string error on timer expiry; behavior is functional but not diagnostic-rich.

### `sources/virtualization-containers/podman/vendor/github.com/fsouza/go-dockerclient/volume.go`
- **Purpose:** Volume models and list/create/inspect/remove/prune operations.
- **Important symbols:** `Volume`, `ErrNoSuchVolume`, `ErrVolumeInUse`, `RemoveVolumeWithOptions`.
- **Dependencies:** JSON decode, query filters, context.
- **Integration role:** Persistent storage lifecycle management in Docker daemon.
- **Risks / study notes:** `ListVolumes` decodes via `map[string]any` then remarshal/unmarshal, which is flexible but less type-safe and may mask schema drift.

