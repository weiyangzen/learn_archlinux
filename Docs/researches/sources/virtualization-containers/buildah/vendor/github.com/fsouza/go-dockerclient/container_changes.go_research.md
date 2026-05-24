# Research: sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_changes.go

Source group: `group-027691-e04a116b184e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/.gitattributes`
- Purpose: repository-wide text normalization.
- Key config: `* text=auto eol=lf` forces LF line endings on checkout/commit paths treated as text.
- Dependencies/integration: Git attribute processing only; no runtime impact.
- Risks/study notes: prevents cross-platform CRLF drift; useful when vendored diffs look noisy.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/.gitignore`
- Purpose: excludes one test artifact.
- Key config: ignores `testing/data/symlink` temporary symlink.
- Dependencies/integration: Git ignore behavior only.
- Risks/study notes: narrow scope; unlikely to hide real source changes.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/.golangci.yaml`
- Purpose: lint/format policy for this upstream project.
- Key config: `version: "2"`, `linters.default: none`, exclusion presets/paths, formatters `gofumpt` and `goimports`.
- Dependencies/integration: `golangci-lint`, formatter tooling; wired via `Makefile`.
- Risks/study notes: intentionally narrow lint set may miss issues; excludes `examples`, `builtin`, `third_party`.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/DOCKER-LICENSE`
- Purpose: points to Docker Apache-2.0 license for borrowed code portions.
- Key config/symbols: external license URL reference.
- Dependencies/integration: legal/compliance metadata.
- Risks/study notes: vendoring requires preserving this notice.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/LICENSE`
- Purpose: BSD-style license for go-dockerclient code.
- Key config: redistribution conditions + warranty disclaimer.
- Dependencies/integration: legal/compliance boundary for downstream usage.
- Risks/study notes: keep intact when redistributing vendored sources.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/Makefile`
- Purpose: developer automation for lint/test/integration checks.
- Key symbols/config: `RACE_FLAG` on amd64, targets `test`, `lint`, `gotest`, `integration`.
- Dependencies/integration: installs `golangci-lint@latest`, `staticcheck@master`, runs `go test -vet all`.
- Risks/study notes: mutable tool versions (`latest`, `master`) can create non-reproducible CI behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/README.md`
- Purpose: user-facing package overview and usage guidance.
- Key points: supports Docker Remote API/Swarm/network passthrough; recommends official Docker SDK for new projects.
- Dependencies/integration: docs for constructors (`NewClientFromEnv`, `NewTLSClient`) and dev workflow (`make test`).
- Risks/study notes: warns feature lag vs official SDK; important compatibility expectation.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/auth.go`
- Purpose: registry auth models, docker config parsing, auth check, credential helper integration.
- Key symbols/config: `AuthConfiguration`, `AuthConfigurations`, `NewAuthConfigurationsFromDockerCfg`, `AuthCheckWithContext`, helper execution via `docker-credential-*`.
- Dependencies/integration: JSON/base64 parsing, env vars (`DOCKER_CONFIG`, `HOME`), `exec.Command`, `Client.do`.
- Risks/study notes: executes external credential helper binaries; parsing supports legacy/new config shapes; merges configs with first-wins semantics.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/change.go`
- Purpose: container filesystem change representation.
- Key symbols: `ChangeType` (`Modify/Add/Delete`), `Change`, `String()`.
- Dependencies/integration: consumed by container changes API wrapper.
- Risks/study notes: compact mapping (`C/A/D`) mirrors Docker output expectations.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/client.go`
- Purpose: core client transport/versioning/request/stream/hijack engine.
- Key symbols/config: `Client`, `APIVersion`, constructors (`New*Client*`), `do`, `stream`, `hijack`, query-tag reflection (`qs`,`ver`), endpoint parsing, default transports.
- Dependencies/integration: `net/http`, unix/npipe adapters, TLS config, moby `stdcopy` + `jsonmessage`; foundational for all API wrappers.
- Risks/study notes: version negotiation gates feature availability; stream/hijack paths are concurrency-sensitive; deprecated `httputil.NewClientConn` intentionally retained.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/client_unix.go`
- Purpose: Unix socket transport specialization.
- Key config: build tag `!windows`, `defaultHost = unix:///var/run/docker.sock`, overrides `DialContext`.
- Dependencies/integration: plugs into `Client.initializeNativeClient`.
- Risks/study notes: bypasses proxy for unix socket correctness.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/client_windows.go`
- Purpose: Windows named-pipe transport specialization.
- Key config: `defaultHost = npipe:////./pipe/docker_engine`, `pipeDialer`, `winio.DialPipe`.
- Dependencies/integration: replaces dialer/transport when scheme is `npipe`.
- Risks/study notes: TLS unsupported for this dialer path (`ErrTLSNotSupported` in shared logic).

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container.go`
- Purpose: main container domain model types (inspect/list/create/start host config structures).
- Key symbols: `Container`, `Config`, `HostConfig`, `NetworkSettings`, `State`, `RestartPolicy` references, error types (`NoSuchContainer`, etc.).
- Dependencies/integration: central schema reused across many container API methods.
- Risks/study notes: very broad API-version surface with deprecated fields retained for compatibility.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_archive.go`
- Purpose: upload/download tar archives to/from container filesystem.
- Key symbols: `UploadToContainerOptions`, `DownloadFromContainerOptions`, `UploadToContainer`, `DownloadFromContainer`.
- Dependencies/integration: uses shared `stream` with query serialization and inactivity timeout.
- Risks/study notes: caller must provide proper tar stream; timeout handling affects long transfers.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_attach.go`
- Purpose: interactive attach to container stdio streams.
- Key symbols: `AttachToContainerOptions`, blocking/non-blocking attach methods using hijack.
- Dependencies/integration: built on `Client.hijack`; optional `Success` synchronization channel.
- Risks/study notes: channel must be unbuffered per contract; misuse can deadlock.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_changes.go`
- Purpose: list filesystem changes in a container.
- Key symbols: `ContainerChanges`.
- Dependencies/integration: calls `/containers/{id}/changes`, decodes `[]Change`.
- Risks/study notes: maps 404 to `NoSuchContainer` cleanly.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_commit.go`
- Purpose: create image from container state.
- Key symbols: `CommitContainerOptions`, `CommitContainer`.
- Dependencies/integration: POST `/commit` with optional run config body.
- Risks/study notes: 404 translated to `NoSuchContainer`; returned `Image` payload must be parsed by caller.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_copy.go`
- Purpose: legacy copy-from-container API wrapper (deprecated).
- Key symbols: `CopyFromContainerOptions`, `CopyFromContainer`.
- Dependencies/integration: old `/containers/{id}/copy`; version gate against `apiVersion124`.
- Risks/study notes: explicitly errors on Docker >=1.12; migration target is `DownloadFromContainer`.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_create.go`
- Purpose: container creation wrapper.
- Key symbols: `CreateContainerOptions`, `CreateContainer`, `ErrContainerAlreadyExists`.
- Dependencies/integration: POST `/containers/create` with merged config payload.
- Risks/study notes: includes workaround for Docker 17.09 returning 400 on conflicts.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_export.go`
- Purpose: export container filesystem as tar stream.
- Key symbols: `ExportContainerOptions`, `ExportContainer`.
- Dependencies/integration: GET `/containers/{id}/export` via stream API.
- Risks/study notes: caller stream/backpressure handling determines memory behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_inspect.go`
- Purpose: inspect container metadata/status.
- Key symbols: `InspectContainerWithOptions`, `InspectContainerOptions` (`Size` flag), deprecated wrappers.
- Dependencies/integration: GET `/containers/{id}/json`.
- Risks/study notes: 404 converted to `NoSuchContainer`; context-aware variant preferred.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_kill.go`
- Purpose: send signal to container.
- Key symbols: `KillContainerOptions`, `KillContainer`.
- Dependencies/integration: POST `/containers/{id}/kill` + serialized `Signal`.
- Risks/study notes: maps 409 to `ContainerNotRunning`; signal encoding tied to `signal.go`.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_list.go`
- Purpose: list containers with filters.
- Key symbols: `ListContainersOptions`, `ListContainers`.
- Dependencies/integration: GET `/containers/json`.
- Risks/study notes: filter encoding relies on generic query serializer.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_logs.go`
- Purpose: stream container logs.
- Key symbols: `LogsOptions`, `Logs`; supports follow/timestamps/tail/raw terminal.
- Dependencies/integration: shared stream multiplexer (`stdcopy` unless raw).
- Risks/study notes: empty `Tail` defaults to `"all"`; `RawTerminal` changes demux expectations.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_pause.go`
- Purpose: pause running container.
- Key symbols: `PauseContainer`.
- Dependencies/integration: POST `/containers/{id}/pause`.
- Risks/study notes: only explicit special-case is 404 -> `NoSuchContainer`.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_prune.go`
- Purpose: remove stopped containers.
- Key symbols: `PruneContainersOptions`, `PruneContainersResults`, `PruneContainers`.
- Dependencies/integration: POST `/containers/prune`.
- Risks/study notes: filter semantics fully delegated to Docker daemon.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_remove.go`
- Purpose: remove container with force/volume options.
- Key symbols: `RemoveContainerOptions`, `RemoveContainer`.
- Dependencies/integration: DELETE `/containers/{id}`.
- Risks/study notes: only maps 404 specially; conflicts bubble as generic API errors.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_rename.go`
- Purpose: rename container.
- Key symbols: `RenameContainerOptions`, `RenameContainer`.
- Dependencies/integration: POST `/containers/{id}/rename`.
- Risks/study notes: lacks specialized error mapping; caller handles generic failures.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_resize.go`
- Purpose: resize attached TTY for container.
- Key symbols: `ResizeContainerTTY`.
- Dependencies/integration: POST `/containers/{id}/resize?h=&w=`.
- Risks/study notes: only meaningful for TTY-enabled sessions.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_restart.go`
- Purpose: restart container + restart policy helpers.
- Key symbols: `RestartPolicy` and helper constructors (`AlwaysRestart`, etc.), `RestartContainer`.
- Dependencies/integration: POST `/containers/{id}/restart?t=`.
- Risks/study notes: restart policy model is reused in other APIs (create/update).

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_start.go`
- Purpose: start container with API-version-aware hostConfig behavior.
- Key symbols: `StartContainer`, `StartContainerWithContext`, internal `startContainer`.
- Dependencies/integration: checks server API; sends `HostConfig` only for `<1.24`.
- Risks/study notes: mixes status-code handling with `do()` behavior; compatibility logic is key for legacy engines.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_stats.go`
- Purpose: container stats schema + streaming consumer loop.
- Key symbols: large `Stats` model, `StatsOptions`, `Stats` method with `Done`/timeouts.
- Dependencies/integration: raw JSON stream over `c.stream`, pipe/decoder goroutines.
- Risks/study notes: channel lifecycle/closure handling is complex; caller must consume `Stats` channel and coordinate `Done`.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_stop.go`
- Purpose: stop container with timeout and context.
- Key symbols: `StopContainer`, `StopContainerWithContext`, internal `stopContainer`.
- Dependencies/integration: POST `/containers/{id}/stop?t=`.
- Risks/study notes: returns `ContainerNotRunning` on not-modified semantics.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_top.go`
- Purpose: list running processes in container.
- Key symbols: `TopResult`, `TopContainer`.
- Dependencies/integration: GET `/containers/{id}/top`.
- Risks/study notes: `psArgs` passed directly in query string formatting.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_unpause.go`
- Purpose: unpause container.
- Key symbols: `UnpauseContainer`.
- Dependencies/integration: POST `/containers/{id}/unpause`.
- Risks/study notes: simple wrapper; 404 remapped to `NoSuchContainer`.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_update.go`
- Purpose: update runtime resource settings for container.
- Key symbols: `UpdateContainerOptions`, `UpdateContainer`.
- Dependencies/integration: POST `/containers/{id}/update` with JSON body.
- Risks/study notes: includes deprecated `KernelMemory`; caller must match engine-supported knobs.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/container_wait.go`
- Purpose: block until container exits and return exit code.
- Key symbols: `WaitContainer`, `WaitContainerWithContext`, internal decode of `StatusCode`.
- Dependencies/integration: POST `/containers/{id}/wait`.
- Risks/study notes: old response schema assumption (`StatusCode` field) may vary across API versions/modes.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/distribution.go`
- Purpose: inspect registry distribution metadata for an image reference.
- Key symbols: `InspectDistribution`.
- Dependencies/integration: moby `registry.DistributionInspect` type.
- Risks/study notes: depends on daemon registry reachability and auth configuration.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/env.go`
- Purpose: utility type for Docker API “Env-style” key/value handling.
- Key symbols: `Env` methods (`Get*`, `Set*`, `Decode`, `Map`, JSON helpers).
- Dependencies/integration: used by version/info parsing and generic config flows.
- Risks/study notes: `Set` appends (does not replace existing key), so last-write-wins behavior emerges via `Map()`.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/event.go`
- Purpose: event subscription subsystem with reconnect/listener fan-out.
- Key symbols: `EventsOptions`, `APIEvents`, `eventMonitoringState`, `Add/RemoveEventListener`, `eventHijack`, `transformEvent`.
- Dependencies/integration: hijacked HTTP connection, atomic state, goroutines, compatibility transform pre/post API 1.22.
- Risks/study notes: concurrency-heavy lifecycle (listeners, retries, shutdown); typoed `listernersCount` is cosmetic but indicates legacy maintenance style.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/exec.go`
- Purpose: Docker exec lifecycle (create/start/inspect/resize).
- Key symbols: `CreateExecOptions`, `StartExecOptions`, `ExecInspect`, `NoSuchExec`.
- Dependencies/integration: API version guards (`Env` >=1.25, `WorkingDir` >=1.35), hijack for interactive exec.
- Risks/study notes: detach vs attach paths diverge significantly; empty ID guard returns `NoSuchExec`.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/image.go`
- Purpose: image domain model plus pull/push/build/import/export/search/prune operations.
- Key symbols: `Image`, `APIImages`, `BuildImageOptions`, `PullImageOptions`, auth header helpers, errors (`ErrNoSuchImage`, etc.).
- Dependencies/integration: shared client stream/do methods, tar context helper (`tar.go`), auth types (`auth.go`), API-version query gating.
- Risks/study notes: large compatibility matrix (deprecated fields, versioned params); build path has many conditional query/body behaviors.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/misc.go`
- Purpose: version/info endpoints and repository tag parser utilities.
- Key symbols: `Version`, `DockerInfo`, `ParseRepositoryTag`, custom net CIDR JSON type `NetIPNet`.
- Dependencies/integration: uses `Env.Decode`; consumed by callers needing daemon capability introspection.
- Risks/study notes: struct includes deprecated/legacy fields for broad daemon support.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/network.go`
- Purpose: network CRUD/connect/disconnect/prune and related models.
- Key symbols: `Network`, `CreateNetworkOptions`, `EndpointConfig`, `IPAMOptions`, error types (`NoSuchNetwork`, etc.).
- Dependencies/integration: wraps `/networks*` endpoints; interoperates with container network settings types.
- Risks/study notes: `DisconnectNetwork` currently drops `opts.Context` in `doOptions` (possible context propagation gap).

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/plugin.go`
- Purpose: plugin lifecycle APIs (install/list/inspect/enable/disable/remove/configure/push/create).
- Key symbols: many plugin model structs, `InstallPluginOptions`, `RemovePluginOptions`, `NoSuchPlugin`.
- Dependencies/integration: auth header generation, standard request helpers, streaming response consumption for install.
- Risks/study notes: plugin API behavior differs by daemon version (e.g., remove may return empty body).

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/registry_auth.go`
- Purpose: tiny interface abstraction for auth header payload variants.
- Key symbols: `registryAuth` with `isEmpty()` and `headerKey()`.
- Dependencies/integration: implemented by `AuthConfiguration`, `AuthConfigurations`, `AuthConfigurations119`; used by `headersWithAuth`.
- Risks/study notes: small but central to push/pull/build auth behavior.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/signal.go`
- Purpose: typed Linux signal constants for kill operations.
- Key symbols: `Signal` type and SIG* constants.
- Dependencies/integration: used by `KillContainerOptions.Signal`.
- Risks/study notes: Linux-centric numeric mapping; portability assumptions are explicit in comments.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/system.go`
- Purpose: Docker disk usage API models and call wrapper.
- Key symbols: `DiskUsage`, `ImageSummary`, `VolumeUsageData`, `DiskUsageOptions`, `DiskUsage`.
- Dependencies/integration: GET `/system/df`, reuses `Volume`/`APIContainers`/image summaries.
- Risks/study notes: pointer-rich decoded structure can contain nil slices/maps depending on daemon response.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/tar.go`
- Purpose: build-context tar stream construction with `.dockerignore` handling.
- Key symbols: `createTarStream`, `validateContextDirectory`, `parseDockerignore`.
- Dependencies/integration: moby `go-archive`, `patternmatcher`; used by `BuildImage`.
- Risks/study notes: explicit special handling to force-include Dockerfile/.dockerignore; context validation catches unreadable files early.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/tls.go`
- Purpose: custom TLS dial helper preserving `CloseWrite` semantics for hijacked connections.
- Key symbols: `tlsClientCon`, `tlsDialWithDialer`, `copyTLSConfig`.
- Dependencies/integration: used by hijack/event paths when TLS is enabled.
- Risks/study notes: manual handshake timeout logic and empty-error timer path are subtle; compatibility-focused borrowed implementation.

### `sources/virtualization-containers/buildah/vendor/github.com/fsouza/go-dockerclient/volume.go`
- Purpose: volume CRUD/list/inspect/remove/prune and models.
- Key symbols: `Volume`, option/result structs, errors (`ErrNoSuchVolume`, `ErrVolumeInUse`).
- Dependencies/integration: wraps `/volumes*` endpoints; uses generic query serialization and error decoding.
- Risks/study notes: `ListVolumes` decodes through generic map then remarshal/unmarshal, which is flexible but less type-safe/efficient.

