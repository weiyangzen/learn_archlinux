# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_create_opts.go

Source group: `group-037356-ed46f09ac058`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/LICENSE`
Purpose/integration: Apache-2.0 license text governing this vendored client package.  
Key terms/dependencies: defines redistribution, patent grant/termination, NOTICE requirements, warranty disclaimer.  
Risks/study notes: downstream redistribution must preserve license/attribution conditions.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/README.md`
Purpose/integration: top-level usage doc for Go Docker Engine client; shows `client.New`, env-based config, and `ContainerList` example.  
Key symbols: `FromEnv`, `WithUserAgent`, API negotiation default behavior.  
Risks/study notes: example implies caller must `Close()` client and handle errors/potential version downgrades.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/auth.go`
Purpose/integration: helper converting static auth string into `registry.RequestAuthConfig` callback.  
Key symbols/deps: `staticAuth`, `context.Context`, `registry` package type.  
Risks/study notes: no refresh/rotation logic; static credential usage only.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/build_cancel.go`
Purpose/integration: wraps `/build/cancel` endpoint.  
Key symbols/deps: `BuildCancelOptions/Result`, query param `id`, `cli.post`, `ensureReaderClosed`.  
Risks/study notes: result is empty placeholder; server-side semantics depend on build ID correctness.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/build_prune.go`
Purpose/integration: client for build cache prune with space-policy knobs and filters.  
Key symbols/deps: `BuildCachePruneOptions`, API-version gate for `keep-storage` vs `reserved-space`, `build.CachePruneReport`, `Filters`.  
Risks/study notes: int64→int conversion may truncate on constrained platforms; version-compat branch is critical.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/checkpoint_create.go`
Purpose/integration: creates container checkpoint via `/containers/{id}/checkpoints`.  
Key symbols/deps: `CheckpointCreateOptions`, `checkpoint.CreateRequest`, `trimID`.  
Risks/study notes: experimental daemon feature dependency; empty result struct hides future extensibility today.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/checkpoint_list.go`
Purpose/integration: lists checkpoints for a container.  
Key symbols/deps: `CheckpointListOptions.CheckpointDir`, GET decode into `[]checkpoint.Summary`.  
Risks/study notes: no `trimID` on input; raw container string used directly in URL.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/checkpoint_remove.go`
Purpose/integration: removes named checkpoint from container.  
Key symbols/deps: `trimID`, optional `dir` query, DELETE endpoint.  
Risks/study notes: endpoint path includes unsanitized `CheckpointID`; caller should ensure safe identifier.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/client.go`
Purpose/integration: core client construction, transport setup, API version negotiation, host parsing, dialer behavior, user-agent generation.  
Key symbols/deps: `Client`, `New`, `MaxAPIVersion/MinAPIVersion`, `CheckRedirect`, `ParseHostURL`, `otelhttp`, sockets transport config.  
Risks/study notes: protocol/transport layering is acknowledged technical debt; negotiation and TLS/dialer branches are central compatibility surfaces.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/client_interfaces.go`
Purpose/integration: canonical interface surface (`APIClient`) split by domain (container/image/network/swarm/etc.).  
Key symbols/deps: many sub-interfaces, `HijackDialer`, `CheckpointAPIClient` marked experimental.  
Risks/study notes: interface expansion can ripple across mocks/tests; useful map for feature ownership.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/client_options.go`
Purpose/integration: functional options for client config, env wiring, TLS setup, API version overrides, tracing, hooks.  
Key symbols/deps: `Opt`, `FromEnv`, `WithHost`, `WithTLSClientConfig*`, `WithAPIVersion*`, `WithResponseHook`.  
Risks/study notes: `WithTLSClientConfigFromEnv` replaces entire `http.Client` (explicit FIXME), which may discard prior transport tuning.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/client_responsehook.go`
Purpose/integration: transport wrapper to run response hooks after successful roundtrip.  
Key symbols/deps: `responseHookTransport`, `RoundTrip`.  
Risks/study notes: hook side effects must not consume/close body (contract defined elsewhere).

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/client_unix.go`
Purpose/integration: non-Windows defaults (`unix:///var/run/docker.sock`) and unsupported npipe dial stub.  
Key symbols/deps: build tag `!windows`, `DefaultDockerHost`, `dialPipeContext` returns `EAFNOSUPPORT`.  
Risks/study notes: ensures compile-time platform split; callers should not expect npipe on Unix.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/client_windows.go`
Purpose/integration: Windows defaults and named-pipe dial implementation.  
Key symbols/deps: `DefaultDockerHost` npipe path, `winio.DialPipeContext`.  
Risks/study notes: runtime behavior depends on Windows privileges/pipe availability.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/config_create.go`
Purpose/integration: creates swarm config object.  
Key symbols/deps: `ConfigCreateOptions.Spec`, POST `/configs/create`, decode `swarm.ConfigCreateResponse`.  
Risks/study notes: strict reliance on swarm API availability.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/config_inspect.go`
Purpose/integration: inspect config with typed and raw payload capture.  
Key symbols/deps: `trimID`, `decodeWithRaw`, `ConfigInspectResult`.  
Risks/study notes: no deferred close in function; close behavior depends on `decodeWithRaw` implementation.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/config_list.go`
Purpose/integration: list configs with filter serialization.  
Key symbols/deps: `Filters.updateURLValues`, decode `[]swarm.Config`.  
Risks/study notes: malformed filter values panic only if marshal fails (unlikely with builtin types).

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/config_remove.go`
Purpose/integration: remove config by ID.  
Key symbols/deps: `trimID`, DELETE `/configs/{id}`.  
Risks/study notes: empty options/result placeholders indicate future API growth path.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/config_update.go`
Purpose/integration: update config with optimistic version query parameter.  
Key symbols/deps: `Version.String()`, POST `/configs/{id}/update`, `swarm.ConfigSpec`.  
Risks/study notes: stale version causes server conflict; caller must fetch current meta first.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_attach.go`
Purpose/integration: attach to running container with hijacked connection (TTY or multiplexed streams).  
Key symbols/deps: `ContainerAttachOptions`, `postHijacked`, `HijackedResponse`, `stdcopy` format docs.  
Risks/study notes: caller must close hijacked connection and demux correctly for non-TTY streams.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_commit.go`
Purpose/integration: commit container filesystem into image/tag.  
Key symbols/deps: `reference` parsing, digest-tag prohibition, `/commit` query construction, decode `container.CommitResponse`.  
Risks/study notes: invalid reference handling is strict; digest refs intentionally rejected.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_copy.go`
Purpose/integration: stat/copy files to/from container archives.  
Key symbols/deps: HEAD/GET/PUT archive endpoints, `X-Docker-Container-Path-Stat` base64 JSON decode, TAR-stream expectations.  
Risks/study notes: caller must provide TAR input and close returned readers; path normalization uses slash conversion.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_create.go`
Purpose/integration: create container request assembly with image validation and host capability normalization.  
Key symbols/deps: `ContainerCreateOptions`, `normalizeCapabilities`, `formatPlatform`, `container.CreateRequest`.  
Risks/study notes: mutual-exclusion rule (`Image` vs `Config.Image`) enforced client-side; capability normalization does not validate support.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_create_opts.go`
Purpose/integration: option/result DTOs for container create API.  
Key symbols/deps: config/host/network/platform/name/image shortcut fields.  
Risks/study notes: shortcut `Image` can conflict with `Config.Image` (validated in create logic).

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_diff.go`
Purpose/integration: fetch filesystem change list for container.  
Key symbols/deps: GET `/containers/{id}/changes`, decode `[]container.FilesystemChange`.  
Risks/study notes: options currently unused, maintained for extensibility.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_diff_opts.go`
Purpose/integration: option/result types for diff endpoint.  
Key symbols/deps: empty options, `Changes` slice result.  
Risks/study notes: placeholder-only options can mislead users expecting filters.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_exec.go`
Purpose/integration: full exec lifecycle (`ExecCreate/Start/Attach/Inspect`) plus resize validation.  
Key symbols/deps: `ConsoleSize`, TTY gate in `getConsoleSize`, hijacked attach path, decode `ExecInspectResponse`.  
Risks/study notes: console size with non-TTY returns invalid-argument; caller must handle stream mux semantics.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_export.go`
Purpose/integration: export container filesystem tar stream.  
Key symbols/deps: GET `/containers/{id}/export`, `newCancelReadCloser` wrapper.  
Risks/study notes: stream must be closed by caller unless context cancellation path handles it.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_inspect.go`
Purpose/integration: inspect container, optional expensive size calculation, return typed+raw payload.  
Key symbols/deps: `ContainerInspectOptions.Size`, `decodeWithRaw`.  
Risks/study notes: comment references `ConfigInspect` method name (doc typo), but behavior targets container inspect endpoint.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_kill.go`
Purpose/integration: kill container with optional signal override.  
Key symbols/deps: POST `/containers/{id}/kill`, `signal` query parameter.  
Risks/study notes: empty result struct; forceful behavior depends on daemon signal handling.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_list.go`
Purpose/integration: list containers with flags and generic filters.  
Key symbols/deps: `All/Limit/Size`, deprecated `Latest/Since/Before`, decode `[]container.Summary`.  
Risks/study notes: deprecated fields are ignored; callers should use `Filters`.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_logs.go`
Purpose/integration: stream container logs with timestamp parsing and tail handling.  
Key symbols/deps: `timestamp.GetTimestamp`, mux-stream doc, `newCancelReadCloser`.  
Risks/study notes: caller must demultiplex non-TTY output and close stream.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_pause.go`
Purpose/integration: pause container process state.  
Key symbols/deps: POST `/containers/{id}/pause`.  
Risks/study notes: no options today; behavior is daemon/state dependent.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_prune.go`
Purpose/integration: prune unused containers with filters; parse reclaim report.  
Key symbols/deps: POST `/containers/prune`, `container.PruneReport`.  
Risks/study notes: error string capitalization inconsistent (`Error retrieving...`).

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_remove.go`
Purpose/integration: remove container with volume/link/force flags.  
Key symbols/deps: DELETE `/containers/{id}`, query `v/link/force`.  
Risks/study notes: force removal can terminate running containers; empty result DTO.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_rename.go`
Purpose/integration: rename container with client-side blank/canonical-name validation.  
Key symbols/deps: `cerrdefs.ErrInvalidArgument`, trim/`/` checks, POST `/rename`.  
Risks/study notes: local validation intentionally shields older daemons from edge-case names.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_resize.go`
Purpose/integration: resize TTY for container and exec processes.  
Key symbols/deps: shared `ContainerResizeOptions`, `ExecResizeOptions` alias, `h/w` query args.  
Risks/study notes: noted uint vs backend uint32 mismatch (FIXME).

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_restart.go`
Purpose/integration: restart container with optional signal and timeout semantics.  
Key symbols/deps: `Timeout *int`, POST `/restart`.  
Risks/study notes: timeout semantics include `-1`, `0`, nil default; caller must choose deliberately.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_start.go`
Purpose/integration: start container, optionally from checkpoint.  
Key symbols/deps: `checkpoint` and `checkpoint-dir` query params.  
Risks/study notes: checkpoint start depends on daemon experimental support and checkpoint validity.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_stats.go`
Purpose/integration: retrieve one-shot or streaming stats body for container.  
Key symbols/deps: `Stream`, `IncludePreviousSample`, compatibility note for older daemons, `newCancelReadCloser`.  
Risks/study notes: caller must decode stream and close body; first streaming sample lacks previous CPU stats.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_stop.go`
Purpose/integration: graceful stop with optional signal/timeout.  
Key symbols/deps: POST `/stop`, `t`/`signal` query fields.  
Risks/study notes: negative timeout means wait indefinitely; operational behavior may block workflows.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_top.go`
Purpose/integration: query in-container process table (`top` equivalent).  
Key symbols/deps: `ps_args` join, decode `container.TopResponse`.  
Risks/study notes: argument joining into single string can be shell/daemon-interpretation sensitive.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_unpause.go`
Purpose/integration: unpause paused container.  
Key symbols/deps: POST `/containers/{id}/unpause`.  
Risks/study notes: no-op/error behavior delegated to daemon state.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_update.go`
Purpose/integration: update runtime resources and restart policy.  
Key symbols/deps: builds `container.UpdateConfig` from optional pointers, decodes warning list.  
Risks/study notes: partial updates depend on nil vs zero-value distinctions.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/container_wait.go`
Purpose/integration: async wait API returning result/error channels; supports condition modes.  
Key symbols/deps: goroutine decode, proxy plaintext fallback handling via `io.TeeReader`, `containerWaitErrorMsgLimit`.  
Risks/study notes: channels are not closed by function; consumer must manage goroutine lifecycle via context/error consumption.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/distribution_inspect.go`
Purpose/integration: inspect registry distribution data (digest, manifest/platform metadata).  
Key symbols/deps: optional `X-Registry-Auth`, object-not-found guard for empty ref.  
Risks/study notes: depends on remote registry reachability/auth correctness.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/envvars.go`
Purpose/integration: central constants and security docs for `DOCKER_*` env overrides.  
Key symbols/deps: `EnvOverrideHost/APIVersion/CertPath/TLSVerify`.  
Risks/study notes: extensive warnings highlight remote API exposure as root-equivalent risk.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/errors.go`
Purpose/integration: client error taxonomy/mapping (connection failures, not-found wrapper, HTTP→errdefs).  
Key symbols/deps: `errConnectionFailed`, `requiresVersion`, `httpErrorFromStatusCode`, containerd errdefs.  
Risks/study notes: message-based behavior plus status mapping can affect error matching in consumers.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/filters.go`
Purpose/integration: reusable filter DSL and query serialization for list/prune endpoints.  
Key symbols/deps: `Filters` map type, `Add`, `Clone`, `updateURLValues` JSON marshal.  
Risks/study notes: `updateURLValues` panics on marshal failure (acceptable for builtin map types, but still panic path).

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/hijack.go`
Purpose/integration: low-level connection upgrade/hijack for attach/exec and raw daemon proxying.  
Key symbols/deps: `setupHijackConn`, TCP keepalive, `HijackedResponse`, `CloseWrite` support wrappers, otel transport on raw conn.  
Risks/study notes: upgrade protocol mismatch or non-101 responses fail hard; callers must close and possibly half-close streams correctly.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_build.go`
Purpose/integration: invoke image build endpoint; translate rich build options to query and auth headers.  
Key symbols/deps: `imageBuildOptionsToQuery`, `X-Registry-Config` base64 JSON, tar content-type, platform count check.  
Risks/study notes: many option/version assumptions; multiple-platform build explicitly rejected client-side.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_build_opts.go`
Purpose/integration: comprehensive options model for build API including BuildKit-specific fields.  
Key symbols/deps: resource limits, auth configs, args/labels/cache-from, `Platforms`, `Outputs`, `BuildID`.  
Risks/study notes: some fields are legacy/deprecated-sensitive (`Remove`, `Squash`) and require daemon capability awareness.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_history.go`
Purpose/integration: image history retrieval with optional platform targeting.  
Key symbols/deps: `ImageHistoryWithPlatform`, version gate `>=1.48`, `encodePlatform`.  
Risks/study notes: duplicate platform option rejected; API-version negotiation prerequisite for gated features.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_history_opts.go`
Purpose/integration: functional option scaffolding and result type for image history.  
Key symbols/deps: `ImageHistoryOption`, private option structs, `ImageHistoryResult.Items`.  
Risks/study notes: option pattern supports future expansion with validation hooks.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_import.go`
Purpose/integration: import image from source stream or remote source name, with optional platform/changes.  
Key symbols/deps: reference validation, query `fromSrc/repo/tag/message/platform`, stream result wrapper.  
Risks/study notes: caller must set `SourceName`/`Source` coherently; returned body must be consumed/closed.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_import_opts.go`
Purpose/integration: DTOs for image import source/options.  
Key symbols/deps: `ImageImportSource{Source,SourceName}`, optional `Tag`, `Changes`, platform.  
Risks/study notes: comment marks tag as deprecated; consumer should prefer repo reference semantics.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_inspect.go`
Purpose/integration: inspect image with optional manifests/platform and optional raw-buffer capture.  
Key symbols/deps: feature gates (`manifests`>=1.48, `platform`>=1.49), full-body buffering then unmarshal.  
Risks/study notes: buffering entire response increases memory footprint for large payloads.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_inspect_opts.go`
Purpose/integration: functional options for image inspect behavior.  
Key symbols/deps: `ImageInspectWithRawResponse`, `ImageInspectWithManifests`, `ImageInspectWithPlatform`.  
Risks/study notes: no duplicate-platform guard here; last assignment wins.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_list.go`
Purpose/integration: list images with filters and optional manifests/identity enrichments.  
Key symbols/deps: version-aware manifests behavior (`>=1.47`), identity requires `>=1.54`, `checkVersion/requiresVersion`.  
Risks/study notes: manifests flag silently ignored on older APIs, which can surprise callers.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_list_opts.go`
Purpose/integration: options/result DTO for image listing.  
Key symbols/deps: `All`, `Filters`, `SharedSize`, `Manifests`, `Identity`.  
Risks/study notes: `Identity` implicitly depends on manifests and high API version.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_load.go`
Purpose/integration: load image tar stream into daemon with quiet/platform options.  
Key symbols/deps: functional options, platform gate `>=1.48`, content-type `application/x-tar`, cancelable readcloser result.  
Risks/study notes: platform selection only matters for multi-platform archives.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_load_opts.go`
Purpose/integration: option pattern for image load (`Quiet`, `Platforms`).  
Key symbols/deps: duplicate platform set check in `ImageLoadWithPlatforms`.  
Risks/study notes: validation is client-only; daemon may still reject unsupported platforms.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_prune.go`
Purpose/integration: prune unused images and parse reclaim report.  
Key symbols/deps: `Filters`, POST `/images/prune`, `image.PruneReport`.  
Risks/study notes: broad prune operations can be destructive; confirmation should occur at higher layers.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_pull.go`
Purpose/integration: pull image with auth retry and JSON message stream abstraction.  
Key symbols/deps: reference normalization, `tryImageCreate`, optional `PrivilegeFunc`, single-platform guard.  
Risks/study notes: multi-platform pulls not supported here beyond one platform; consumers should handle streamed progress/errors.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_pull_opts.go`
Purpose/integration: options for pull auth, retry privilege callback, and platform selection.  
Key symbols/deps: `RegistryAuth`, `PrivilegeFunc`, `Platforms`.  
Risks/study notes: comment typo (“ia”); behavior still constrained by single-platform check in pull implementation.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_push.go`
Purpose/integration: push image/tag with auth retry and optional platform-specific push.  
Key symbols/deps: digest push rejection, platform gate `>=1.46`, sends `http.NoBody` to avoid older-daemon EOF auth bug.  
Risks/study notes: pushing without explicit tag depends on default tag normalization.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_push_opts.go`
Purpose/integration: push option DTO (all tags, auth, privilege callback, optional platform).  
Key symbols/deps: `Platform *ocispec.Platform`.  
Risks/study notes: platform field requires daemon support and only targets single-platform manifest.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_remove.go`
Purpose/integration: remove images with force/prune-children and optional platform targeting.  
Key symbols/deps: query `force/noprune/platforms`, decode `[]image.DeleteResponse`.  
Risks/study notes: platform query uses encoded list; compatibility depends on daemon API handling.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_remove_opts.go`
Purpose/integration: options/result structs for image removal.  
Key symbols/deps: `Platforms`, `Force`, `PruneChildren`, `ImageRemoveResult.Items`.  
Risks/study notes: default `PruneChildren=false` changes daemon query via `noprune=1`.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_save.go`
Purpose/integration: save images as tar stream, optional platform selection for multi-platform images.  
Key symbols/deps: `ImageSaveOption`, API gate `>=1.48` for platform, cancelable stream wrapper.  
Risks/study notes: caller must close stream; large exports may be long-lived connections.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_save_opts.go`
Purpose/integration: option pattern for save platforms.  
Key symbols/deps: `ImageSaveWithPlatforms` duplicate-set guard.  
Risks/study notes: TODO notes unclear semantics for unsupported platform on single-platform images.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_search.go`
Purpose/integration: registry search with filters/limit and auth retry path.  
Key symbols/deps: `tryImageSearch`, `registry.AuthHeader`, `PrivilegeFunc` fallback on unauthorized.  
Risks/study notes: result ordering unspecified by daemon/registry.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_search_opts.go`
Purpose/integration: search options/result DTO.  
Key symbols/deps: `RegistryAuth`, `PrivilegeFunc`, `Filters`, `Limit`.  
Risks/study notes: limit semantics depend on backend registry implementation.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/image_tag.go`
Purpose/integration: retag local image/source reference.  
Key symbols/deps: source/target reference parsing, digest-target rejection, query `repo/tag`.  
Risks/study notes: source path is used in URL directly after parse check; malformed but parseable values could still create odd paths.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/login.go`
Purpose/integration: daemon-side registry authentication endpoint wrapper.  
Key symbols/deps: `RegistryLoginOptions`, maps into `registry.AuthConfig`, decode `registry.AuthResponse`.  
Risks/study notes: handles sensitive credentials; transport security configuration is critical.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/network_connect.go`
Purpose/integration: connect container to network.  
Key symbols/deps: `trimID` for network/container, `network.ConnectRequest`.  
Risks/study notes: incorrect IDs are rejected early; endpoint side-effects are immediate networking changes.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/network_create.go`
Purpose/integration: create network with driver/scope/IPAM/labels and config-only support.  
Key symbols/deps: `network.CreateRequest`, optional `ConfigFrom`, warning normalization string→slice.  
Risks/study notes: config-only/config-from semantics require daemon support and valid source network.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/network_disconnect.go`
Purpose/integration: disconnect container from network with optional force.  
Key symbols/deps: `network.DisconnectRequest`, trimmed IDs.  
Risks/study notes: force disconnect may interrupt traffic unexpectedly.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/network_inspect.go`
Purpose/integration: inspect network with optional verbose/scope query and raw payload capture.  
Key symbols/deps: `NetworkInspectOptions`, `decodeWithRaw`.  
Risks/study notes: no deferred close; relies on decode helper to consume/close.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/network_inspect_opts.go`
Purpose/integration: inspect options DTO.  
Key symbols/deps: `Scope`, `Verbose`.  
Risks/study notes: scope filter meaning is daemon-defined.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/network_list.go`
Purpose/integration: list networks with filter support.  
Key symbols/deps: GET `/networks`, decode into `[]network.Summary`.  
Risks/study notes: filter serialization shared with other APIs.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/network_list_opts.go`
Purpose/integration: list options DTO.  
Key symbols/deps: `Filters` only.  
Risks/study notes: minimal surface but stable for future additions.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/network_prune.go`
Purpose/integration: prune unused networks and parse report.  
Key symbols/deps: POST `/networks/prune`, `network.PruneReport`.  
Risks/study notes: error string style inconsistent; operationally destructive action.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/network_remove.go`
Purpose/integration: remove network by ID.  
Key symbols/deps: `trimID`, DELETE `/networks/{id}`.  
Risks/study notes: no options currently; removal may fail if endpoints still attached.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/node_inspect.go`
Purpose/integration: inspect swarm node and return raw bytes.  
Key symbols/deps: explicit `io.ReadAll` then decode, `trimID`.  
Risks/study notes: double-buffer/decode pattern has extra memory overhead versus stream decode.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/node_list.go`
Purpose/integration: list swarm nodes with filters.  
Key symbols/deps: query filters, decode `[]swarm.Node`.  
Risks/study notes: swarm-mode dependency.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/node_remove.go`
Purpose/integration: remove swarm node, optional force.  
Key symbols/deps: `force` query flag, DELETE `/nodes/{id}`.  
Risks/study notes: force can evict active infrastructure nodes.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/node_update.go`
Purpose/integration: update node spec with version guard parameter.  
Key symbols/deps: query `version`, POST `/nodes/{id}/update`, `swarm.NodeSpec`.  
Risks/study notes: optimistic concurrency required; stale version conflicts expected.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/ping.go`
Purpose/integration: ping daemon, parse feature headers, optionally negotiate API version.  
Key symbols/deps: `PingOptions`, HEAD→GET fallback, `SwarmStatus` parsing from header, negotiation lock/atomic flags.  
Risks/study notes: negotiation behavior is central to all version-gated APIs; missing API version falls back to max.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_create.go`
Purpose/integration: create plugin from tar context.  
Key symbols/deps: `PluginCreateOptions.RepoName`, content-type tar, POST raw endpoint.  
Risks/study notes: stream errors surface directly; no typed result payload.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_disable.go`
Purpose/integration: disable plugin optionally by force.  
Key symbols/deps: `trimID`, `force` query, POST `/disable`.  
Risks/study notes: disabling plugin can impact dependent workloads.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_enable.go`
Purpose/integration: enable plugin with timeout parameter.  
Key symbols/deps: `timeout` query value (int).  
Risks/study notes: timeout semantics are daemon-defined.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_inspect.go`
Purpose/integration: inspect plugin with raw payload.  
Key symbols/deps: GET `/plugins/{name}/json`, `decodeWithRaw`.  
Risks/study notes: no deferred close; assumes decode helper closure behavior.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_install.go`
Purpose/integration: install plugin workflow including privilege discovery, auth retry, optional config args, auto-enable.  
Key symbols/deps: `checkPluginPermissions`, `pluginOptions` interface, `io.Pipe` goroutine streaming/cascade operations.  
Risks/study notes: complex async flow; cleanup on mid-flight errors is best-effort and uses shared `retErr` pattern worth close review.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_list.go`
Purpose/integration: list installed plugins with filters.  
Key symbols/deps: decode `plugin.ListResponse` into `[]plugin.Plugin`.  
Risks/study notes: depends on daemon plugin subsystem availability.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_push.go`
Purpose/integration: push plugin to registry with auth header.  
Key symbols/deps: POST `/plugins/{name}/push`, returns raw stream reader.  
Risks/study notes: caller must close stream; push progress/errors encoded in body.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_remove.go`
Purpose/integration: remove plugin optionally forcefully.  
Key symbols/deps: DELETE endpoint, `force` query.  
Risks/study notes: force removal may disrupt host/plugin consumers.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_set.go`
Purpose/integration: modify plugin settings/args.  
Key symbols/deps: POST `/plugins/{name}/set` with string args array.  
Risks/study notes: no schema validation client-side for arg content.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/plugin_upgrade.go`
Purpose/integration: upgrade plugin with privilege checks and auth handling, returns response stream.  
Key symbols/deps: reuses `checkPluginPermissions`, `tryPluginUpgrade`, `pluginOptions` interface methods.  
Risks/study notes: streaming response must be consumed/closed; no post-upgrade enable/arg flow unlike install.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/request.go`
Purpose/integration: shared HTTP request pipeline (build/send/do), JSON encoding, header merging, response error decoding, connection-close hygiene.  
Key symbols/deps: `sendRequest`, `doRequest`, `checkResponseErr`, `jsonEncode`, `ensureReaderClosed`, custom connection error decoration.  
Risks/study notes: critical reliability layer; string-based TLS error detection and varied unwrap logic are sensitive to Go/runtime changes.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/secret_create.go`
Purpose/integration: create swarm secret.  
Key symbols/deps: POST `/secrets/create`, decode `swarm.ConfigCreateResponse` for ID.  
Risks/study notes: response type reuse from config endpoint is notable but intentional in API model.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/secret_inspect.go`
Purpose/integration: inspect secret with raw payload.  
Key symbols/deps: `trimID`, `decodeWithRaw`.  
Risks/study notes: security-sensitive object; higher layers should avoid leaking raw payload logs.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/secret_list.go`
Purpose/integration: list secrets with filters.  
Key symbols/deps: `Filters`, decode `[]swarm.Secret`.  
Risks/study notes: secret metadata exposure policy depends on daemon RBAC/context.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/secret_remove.go`
Purpose/integration: remove secret by ID.  
Key symbols/deps: `trimID`, DELETE `/secrets/{id}`.  
Risks/study notes: removal affects services depending on secret versioning.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/secret_update.go`
Purpose/integration: update secret spec with version query guard.  
Key symbols/deps: query `version`, POST `/secrets/{id}/update`.  
Risks/study notes: immutable/rotation semantics are daemon-enforced; stale version conflicts expected.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/service_create.go`
Purpose/integration: create swarm service with spec validation, tag normalization, optional registry digest/platform resolution.  
Key symbols/deps: `validateServiceSpec`, `imageDigestAndPlatforms`, `DistributionInspect`, auth header handling, warning aggregation.  
Risks/study notes: registry resolution failures degrade to warnings (possible image drift across nodes); arm architecture workaround is intentional compatibility patch.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/service_inspect.go`
Purpose/integration: inspect service with optional default insertion and raw payload.  
Key symbols/deps: query `insertDefaults`, `decodeWithRaw`.  
Risks/study notes: bool formatted via `%v` (`true/false`) and always sent.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/service_list.go`
Purpose/integration: list services, optional task status counts.  
Key symbols/deps: filters + `status=true` query.  
Risks/study notes: status enrichment may have performance impact server-side.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/service_logs.go`
Purpose/integration: stream service logs with time/tail/follow filters.  
Key symbols/deps: same timestamp parsing pattern as container logs, cancelable stream wrapper.  
Risks/study notes: TODO notes missing stream format docs; consumers must still handle potential multiplexing details.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/service_remove.go`
Purpose/integration: remove service by ID.  
Key symbols/deps: `trimID`, DELETE `/services/{id}`.  
Risks/study notes: immediate orchestration impact; no extra safeguards in client.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/service_update.go`
Purpose/integration: update service with version control, rollback flags, registry auth source, optional registry query/digest pinning.  
Key symbols/deps: shared spec validation and image resolution helpers, headers/query assembly, warning merge.  
Risks/study notes: rollback ignores provided spec server-side; caller must understand mutually interacting flags.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/swarm_get_unlock_key.go`
Purpose/integration: fetch current swarm unlock key.  
Key symbols/deps: GET `/swarm/unlockkey`, decode `swarm.UnlockKeyResponse`.  
Risks/study notes: key is highly sensitive and must be handled securely by callers.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/swarm_init.go`
Purpose/integration: initialize swarm cluster from provided join/network/spec options.  
Key symbols/deps: `swarm.InitRequest`, decode returned node ID string.  
Risks/study notes: cluster-wide side effects; incorrect addr/pool config can require re-bootstrap.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/swarm_inspect.go`
Purpose/integration: inspect swarm state/config.  
Key symbols/deps: GET `/swarm`, decode `swarm.Swarm`.  
Risks/study notes: unavailable if engine not in swarm mode.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/swarm_join.go`
Purpose/integration: join node to existing swarm.  
Key symbols/deps: `swarm.JoinRequest` (remote addrs, token, availability).  
Risks/study notes: join token is secret material; misconfiguration can orphan node state.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/swarm_leave.go`
Purpose/integration: leave swarm with optional force.  
Key symbols/deps: POST `/swarm/leave`, query `force=1`.  
Risks/study notes: force leave may bypass graceful manager/worker transitions.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/swarm_unlock.go`
Purpose/integration: unlock manager using unlock key.  
Key symbols/deps: `swarm.UnlockRequest`, POST `/swarm/unlock`.  
Risks/study notes: failed/untrusted key attempts should be rate/secret managed externally.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/swarm_update.go`
Purpose/integration: update swarm spec with token/unlock-key rotation flags and version guard.  
Key symbols/deps: query booleans + `version`, POST `/swarm/update`.  
Risks/study notes: rotation flags have security/operational implications across all nodes.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/system_disk_usage.go`
Purpose/integration: `/system/df` client with typed modern response and legacy fallback transformation.  
Key symbols/deps: `DiskUsageOptions/Result` family, API cutoff `<1.52`, reclaim/active computations, `slices.Clone`.  
Risks/study notes: derived reclaim metrics for legacy API are heuristic from per-item fields; ensure version negotiation occurred.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/client/system_events.go`
Purpose/integration: asynchronous daemon events stream using goroutine, typed decoder by content-type, context cancellation control.  
Key symbols/deps: `EventsResult{Messages,Err}`, `buildEventsQueryParams`, JSON-lines/NDJSON accept headers.  
Risks/study notes: consumer must drain error channel and cancel context to terminate; EOF is communicated via error channel by design.

