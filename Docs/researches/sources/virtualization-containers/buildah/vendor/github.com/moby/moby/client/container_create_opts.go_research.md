# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_create_opts.go

Source group: `group-027765-b7bacdce0301`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/LICENSE`
- **Purpose:** Apache-2.0 license text governing use, modification, redistribution, and contribution.
- **Important terms/config:** Copyright/patent grants, redistribution conditions (`LICENSE` + notices + `NOTICE` handling), trademark carve-out, warranty/liability disclaimers.
- **Integration role:** Legal basis for vendored `moby/client` code usage in this repository.
- **Risks/study notes:** Downstream redistributors must preserve attribution/notice requirements; patent-termination clause is relevant for enterprise legal review.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/README.md`
- **Purpose:** High-level usage of Docker Engine Go client with minimal example.
- **Important symbols/config:** `client.New`, `client.FromEnv`, `WithUserAgent`, `ContainerList`.
- **Dependencies/integration:** Shows this package is what Docker CLI itself uses for daemon API communication.
- **Risks/study notes:** Example assumes API negotiation behavior and env var correctness; production callers should add context timeouts and robust error handling.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/auth.go`
- **Purpose:** Wrap static registry auth string into `registry.RequestAuthConfig` callback.
- **Important symbols/config:** `staticAuth(registryAuth string)`.
- **Dependencies/integration:** Used by pull/push flows that optionally retry auth on unauthorized responses.
- **Risks/study notes:** Static auth can become stale; dynamic privilege callback path is safer for interactive credential refresh.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/build_cancel.go`
- **Purpose:** Client binding for build cancellation endpoint.
- **Important symbols/config:** `BuildCancel(ctx,id,opts)`, query param `id`.
- **Dependencies/integration:** Uses generic `cli.post` + `ensureReaderClosed`; pairs with `ImageBuildOptions.BuildID`.
- **Risks/study notes:** Empty `BuildCancelOptions`/result indicate wire contract is query-driven and may evolve.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/build_prune.go`
- **Purpose:** Prune build cache and decode prune report.
- **Important symbols/config:** `BuildCachePruneOptions` fields (`All`, space thresholds, `Filters`); API-version switch for `keep-storage` vs `reserved-space`.
- **Dependencies/integration:** Depends on `versions` helper and `build.CachePruneReport`.
- **Risks/study notes:** Backward-compat branch (`<=1.47`) is critical; integer conversion to `int` can truncate on extreme values.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/checkpoint_create.go`
- **Purpose:** Create container checkpoint.
- **Important symbols/config:** `CheckpointCreateOptions` (`CheckpointID`, `CheckpointDir`, `Exit`), `trimID`.
- **Dependencies/integration:** Sends `checkpoint.CreateRequest` to `/containers/{id}/checkpoints`.
- **Risks/study notes:** Experimental daemon feature; unavailable if daemon experimental mode off.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/checkpoint_list.go`
- **Purpose:** List checkpoints for container.
- **Important symbols/config:** optional `dir` query from `CheckpointDir`.
- **Dependencies/integration:** Decodes `[]checkpoint.Summary`.
- **Risks/study notes:** No `trimID` normalization here unlike other calls; caller-provided ID quality matters.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/checkpoint_remove.go`
- **Purpose:** Delete checkpoint from container.
- **Important symbols/config:** `CheckpointRemoveOptions` (`CheckpointID`,`CheckpointDir`), `trimID`.
- **Dependencies/integration:** DELETE `/containers/{id}/checkpoints/{checkpointID}`.
- **Risks/study notes:** No explicit validation for empty `CheckpointID`; server error path relied on.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/client.go`
- **Purpose:** Core client construction, transport setup, API version negotiation, dialer behavior.
- **Important symbols/config:** `Client`, `DummyHost`, `MaxAPIVersion=1.54`, `MinAPIVersion=1.40`, `New`, `ParseHostURL`, `Dialer`, `CheckRedirect`.
- **Dependencies/integration:** Uses `go-connections/sockets`, OpenTelemetry `otelhttp`, internal module version resolver, `versions` comparison.
- **Risks/study notes:** Negotiation state (`atomic` + mutex) is central correctness point; host/scheme/proto layering is historically complex; TLS + raw dial fallback paths deserve targeted tests.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/client_interfaces.go`
- **Purpose:** Interface surface for API capabilities grouped by subsystem.
- **Important symbols/config:** `APIClient`, `stableAPIClient`, subsystem interfaces (Container/Image/Network/Swarm/etc), `CheckpointAPIClient` marked experimental.
- **Dependencies/integration:** Enables mocking/DI and compile-time contract checks.
- **Risks/study notes:** Very broad interfaces can increase mocking burden; checkpoint methods may shift with experimental status.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/client_options.go`
- **Purpose:** Functional options system configuring host, TLS, versions, tracing, headers, hooks.
- **Important symbols/config:** `Opt`, `FromEnv`, `WithHost`, `WithTLSClientConfig*`, `WithAPIVersion*`, `WithHTTPClient`, `WithResponseHook`.
- **Dependencies/integration:** Reads `DOCKER_*` env vars; mutates `clientConfig` consumed by `New`.
- **Risks/study notes:** `WithTLSClientConfigFromEnv` replaces full HTTP client (documented FIXME); precedence comments around manual/env API version should be verified against actual `New` logic.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/client_responsehook.go`
- **Purpose:** Transport wrapper invoking response hooks after successful round trip.
- **Important symbols/config:** `responseHookTransport.RoundTrip`.
- **Dependencies/integration:** Inserted by `New` when hooks configured.
- **Risks/study notes:** Hooks must not consume/close body; misuse can break callers.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/client_unix.go`
- **Purpose:** Non-Windows defaults and pipe stub.
- **Important symbols/config:** `DefaultDockerHost = unix:///var/run/docker.sock`, `dialPipeContext` returns `EAFNOSUPPORT`.
- **Dependencies/integration:** Build-tag selected for non-Windows.
- **Risks/study notes:** Confirms npipe path unsupported on Unix builds.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/client_windows.go`
- **Purpose:** Windows defaults and named-pipe dial implementation.
- **Important symbols/config:** `DefaultDockerHost = npipe:////./pipe/docker_engine`, `winio.DialPipeContext`.
- **Dependencies/integration:** Build-target variant for Windows transport.
- **Risks/study notes:** Windows privilege/daemon state strongly affects usability (handled partly in `request.go` error decoration).

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/config_create.go`
- **Purpose:** Create Swarm config.
- **Important symbols/config:** `ConfigCreateOptions.Spec`, response decode to `swarm.ConfigCreateResponse`.
- **Dependencies/integration:** POST `/configs/create`.
- **Risks/study notes:** Thin wrapper; validation mostly server-side.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/config_inspect.go`
- **Purpose:** Inspect config with typed + raw payload capture.
- **Important symbols/config:** `ConfigInspectResult{Config,Raw}`, `decodeWithRaw`.
- **Dependencies/integration:** GET `/configs/{id}`, uses `trimID`.
- **Risks/study notes:** `decodeWithRaw` helper behavior is critical for raw retention fidelity.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/config_list.go`
- **Purpose:** List configs with filters.
- **Important symbols/config:** `ConfigListOptions.Filters`, `Filters.updateURLValues`.
- **Dependencies/integration:** GET `/configs`.
- **Risks/study notes:** Filter JSON schema must match daemon expectations.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/config_remove.go`
- **Purpose:** Remove config.
- **Important symbols/config:** `trimID("config",id)`.
- **Dependencies/integration:** DELETE `/configs/{id}`.
- **Risks/study notes:** Empty option/result placeholders indicate stable extension points.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/config_update.go`
- **Purpose:** Update config with optimistic version query.
- **Important symbols/config:** query `version`, body `swarm.ConfigSpec`.
- **Dependencies/integration:** POST `/configs/{id}/update`.
- **Risks/study notes:** Caller must provide correct version to avoid conflict errors.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_attach.go`
- **Purpose:** Attach interactive/hijacked stream to container stdio.
- **Important symbols/config:** `ContainerAttachOptions` stream flags, `DetachKeys`, `postHijacked`.
- **Dependencies/integration:** Uses hijack transport; stream format depends on TTY (raw vs stdcopy-multiplexed).
- **Risks/study notes:** Caller must close hijacked connection; incorrect demux handling causes garbled output.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_commit.go`
- **Purpose:** Commit container filesystem to image/tag.
- **Important symbols/config:** `ContainerCommitOptions` (`Reference`, `Changes`, `NoPause`, `Config`), reference parsing safeguards.
- **Dependencies/integration:** Uses distribution/reference package; POST `/commit`.
- **Risks/study notes:** Digest refs explicitly rejected; tag/repo parsing is subtle and security-relevant.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_copy.go`
- **Purpose:** Path stat + archive copy to/from container.
- **Important symbols/config:** `ContainerStatPath`, `CopyToContainer`, `CopyFromContainer`, header `X-Docker-Container-Path-Stat`.
- **Dependencies/integration:** Uses TAR stream semantics and base64 JSON header decode for path metadata.
- **Risks/study notes:** Path normalization via `filepath.ToSlash` is intentional cross-platform behavior; malformed header handling is an error hotspot.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_create.go`
- **Purpose:** Create container with config/body normalization and capability canonicalization.
- **Important symbols/config:** `ContainerCreate`, `formatPlatform`, `normalizeCapabilities`, `normalizeCap`, `allCapabilities`.
- **Dependencies/integration:** Builds `container.CreateRequest`; endpoint `/containers/create`.
- **Risks/study notes:** Mutates capability lists (dedupe/sort/prefix); conflicting `Image` vs `Config.Image` explicitly rejected.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_create_opts.go`
- **Purpose:** Option/result structs for container creation.
- **Important symbols/config:** `ContainerCreateOptions` includes shortcut `Image`.
- **Dependencies/integration:** Consumed by `ContainerCreate`.
- **Risks/study notes:** Shortcut can conflict with `Config.Image`; handled in implementation.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_diff.go`
- **Purpose:** Fetch container filesystem change list.
- **Important symbols/config:** endpoint `/containers/{id}/changes`.
- **Dependencies/integration:** Decodes `[]container.FilesystemChange`.
- **Risks/study notes:** Empty options currently; compatibility hook only.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_diff_opts.go`
- **Purpose:** Typed options/result container for diff call.
- **Important symbols/config:** `ContainerDiffResult.Changes`.
- **Dependencies/integration:** Keeps API consistent with method signature style.
- **Risks/study notes:** No current knobs; future extension likely.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_exec.go`
- **Purpose:** Exec lifecycle APIs (create/start/attach/inspect/resize support helper).
- **Important symbols/config:** `ExecCreateOptions`, `ExecStartOptions`, `ExecAttachOptions`, `ConsoleSize`, `getConsoleSize`.
- **Dependencies/integration:** Uses container API request/response types; hijack for attach.
- **Risks/study notes:** Console size invalid when `TTY=false` (validated client-side); inspect maps nullable exit code to zero default.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_export.go`
- **Purpose:** Export container filesystem as stream.
- **Important symbols/config:** `ContainerExportResult` (`io.ReadCloser`) wrapped by `newCancelReadCloser`.
- **Dependencies/integration:** GET `/containers/{id}/export`.
- **Risks/study notes:** Caller must consume/close stream; context cancellation auto-close reduces leak risk.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_inspect.go`
- **Purpose:** Inspect container with optional size calculation and raw payload capture.
- **Important symbols/config:** `ContainerInspectOptions.Size`, `decodeWithRaw`.
- **Dependencies/integration:** GET `/containers/{id}/json`.
- **Risks/study notes:** `Size=true` may be expensive on large filesystems.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_kill.go`
- **Purpose:** Send signal/kill container process.
- **Important symbols/config:** optional query `signal`.
- **Dependencies/integration:** POST `/containers/{id}/kill`.
- **Risks/study notes:** Signal semantics depend on daemon/container init behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_list.go`
- **Purpose:** List containers with filters, size, all/limit flags.
- **Important symbols/config:** `ContainerListOptions`; deprecated `Latest/Since/Before` fields documented as nonfunctional.
- **Dependencies/integration:** GET `/containers/json`.
- **Risks/study notes:** Callers should migrate to `Filters` for before/since to avoid confusion.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_logs.go`
- **Purpose:** Stream container logs with time-window and follow/tail controls.
- **Important symbols/config:** timestamp parsing via `internal/timestamp`; `Tail` special handling for `""`/`all`.
- **Dependencies/integration:** GET `/containers/{id}/logs`, returns cancel-aware stream.
- **Risks/study notes:** Multiplexed stream when non-TTY requires stdcopy demux; invalid `since/until` rejected client-side.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_pause.go`
- **Purpose:** Pause container process.
- **Important symbols/config:** POST `/containers/{id}/pause`.
- **Dependencies/integration:** Simple lifecycle command wrapper.
- **Risks/study notes:** No options; daemon capability/OS support may vary.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_prune.go`
- **Purpose:** Remove unused containers and decode prune report.
- **Important symbols/config:** `ContainerPruneOptions.Filters`.
- **Dependencies/integration:** POST `/containers/prune`, decode `container.PruneReport`.
- **Risks/study notes:** Error text capitalization inconsistent (`Error retrieving...`) but harmless.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_remove.go`
- **Purpose:** Remove container with force/link/volume flags.
- **Important symbols/config:** query flags `v`, `link`, `force`.
- **Dependencies/integration:** DELETE `/containers/{id}`.
- **Risks/study notes:** Force delete can hide shutdown problems; caller policy should be explicit.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_rename.go`
- **Purpose:** Rename container with prevalidation.
- **Important symbols/config:** trims `NewName`, rejects blank or bare `/`.
- **Dependencies/integration:** POST `/containers/{id}/rename`.
- **Risks/study notes:** Client-side guard for older daemons (<v29 behavior note).

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_resize.go`
- **Purpose:** Resize TTY for container and exec.
- **Important symbols/config:** `ContainerResizeOptions`, `ExecResizeOptions`, query `h`/`w`.
- **Dependencies/integration:** POST `/containers/{id}/resize` and `/exec/{id}/resize`.
- **Risks/study notes:** FIXME notes API expects `uint32` while client uses `uint`.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_restart.go`
- **Purpose:** Restart container with optional signal and timeout.
- **Important symbols/config:** `Timeout *int` semantics documented (`nil`, `-1`, `0`, positive).
- **Dependencies/integration:** POST `/containers/{id}/restart`.
- **Risks/study notes:** Pointer timeout field avoids ambiguity but requires careful caller initialization.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_start.go`
- **Purpose:** Start container, optionally from checkpoint.
- **Important symbols/config:** query `checkpoint`, `checkpoint-dir`.
- **Dependencies/integration:** POST `/containers/{id}/start`.
- **Risks/study notes:** Checkpoint params rely on daemon experimental support.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_stats.go`
- **Purpose:** Fetch/stream container resource stats.
- **Important symbols/config:** `Stream`, `IncludePreviousSample`, query `one-shot`.
- **Dependencies/integration:** GET `/containers/{id}/stats`, cancel-aware body.
- **Risks/study notes:** Daemon-version behavior around `stream`+`one-shot` conflict explicitly handled.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_stop.go`
- **Purpose:** Graceful stop with optional signal/timeout.
- **Important symbols/config:** same timeout semantics style as restart.
- **Dependencies/integration:** POST `/containers/{id}/stop`.
- **Risks/study notes:** Negative timeout means no force kill; can block indefinitely.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_top.go`
- **Purpose:** Return process list within container.
- **Important symbols/config:** `Arguments` mapped to `ps_args`.
- **Dependencies/integration:** GET `/containers/{id}/top`, decode `container.TopResponse`.
- **Risks/study notes:** Arg join uses spaces; quoting/escaping expectations belong to daemon side.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_unpause.go`
- **Purpose:** Resume paused container.
- **Important symbols/config:** POST `/containers/{id}/unpause`.
- **Dependencies/integration:** Simple lifecycle wrapper.
- **Risks/study notes:** No return payload; success inferred from HTTP status.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_update.go`
- **Purpose:** Update container resources/restart policy.
- **Important symbols/config:** maps optional pointers into `container.UpdateConfig`.
- **Dependencies/integration:** POST `/containers/{id}/update`, decodes warnings.
- **Risks/study notes:** Partial updates depend on nil-vs-zero pointer semantics.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/container_wait.go`
- **Purpose:** Async wait API returning result/error channels after server acknowledgment.
- **Important symbols/config:** `ContainerWaitOptions.Condition`, goroutine decodes `container.WaitResponse`.
- **Dependencies/integration:** POST `/containers/{id}/wait`, includes proxy/plaintext fallback handling.
- **Risks/study notes:** Caller must read both channels correctly to avoid goroutine/channel leaks.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/distribution_inspect.go`
- **Purpose:** Inspect registry distribution metadata (digest, manifests/platforms).
- **Important symbols/config:** optional `EncodedRegistryAuth` header.
- **Dependencies/integration:** GET `/distribution/{image}/json`; used by service create/update image pinning.
- **Risks/study notes:** Empty image returns not-found style error immediately.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/envvars.go`
- **Purpose:** Defines Docker client environment variable constants and security docs.
- **Important symbols/config:** `DOCKER_HOST`, `DOCKER_API_VERSION`, `DOCKER_CERT_PATH`, `DOCKER_TLS_VERIFY`.
- **Dependencies/integration:** Consumed by option loaders (`FromEnv`, TLS/version/host options).
- **Risks/study notes:** Doc comments highlight remote API equals root-equivalent access; security-sensitive defaults.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/errors.go`
- **Purpose:** Error types/helpers for connection, not-found semantics, API version gating, HTTP status mapping.
- **Important symbols/config:** `errConnectionFailed`, `objectNotFoundError`, `requiresVersion`, `httpErrorFromStatusCode`.
- **Dependencies/integration:** Integrates with `containerd/errdefs` and `errhttp`.
- **Risks/study notes:** Version-required checks trigger negotiation side effects; error wrapping behavior affects `errors.Is` callers.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/filters.go`
- **Purpose:** Filter map type with builder/clone and URL encoding.
- **Important symbols/config:** `type Filters map[string]map[string]bool`, `Add`, `Clone`, `updateURLValues`.
- **Dependencies/integration:** Reused across list/prune endpoints.
- **Risks/study notes:** `updateURLValues` panics only if JSON marshal fails (expected impossible for builtins).

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/hijack.go`
- **Purpose:** Low-level connection upgrade/hijack for attach/exec and dial-stdio style flows.
- **Important symbols/config:** `postHijacked`, `DialHijack`, `setupHijackConn`, `HijackedResponse`, `CloseWriter`.
- **Dependencies/integration:** Uses raw net.Conn + HTTP upgrade headers + OTel transport wrapper.
- **Risks/study notes:** Connection lifecycle and buffered-reader wrapping are subtle; keepalive tuning reduces idle network drop issues.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_build.go`
- **Purpose:** Submit image build request and map build options into query parameters.
- **Important symbols/config:** `ImageBuild`, `imageBuildOptionsToQuery`, `X-Registry-Config` header, multi-option serialization.
- **Dependencies/integration:** Uses `container`, `network`, `cerrdefs`, JSON marshal for args/labels/cache/outputs.
- **Risks/study notes:** Rejects multiple platforms client-side for compatibility; many daemon-version-sensitive flags packed into query strings.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_build_opts.go`
- **Purpose:** Full option/result model for image builds.
- **Important symbols/config:** `ImageBuildOptions` includes auth configs, build args, platforms, BuildKit outputs, `BuildID`.
- **Dependencies/integration:** Consumed by `ImageBuild` and `BuildCancel`.
- **Risks/study notes:** Several fields map to legacy daemon params; caller must know builder/backend support.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_history.go`
- **Purpose:** Fetch image history with optional platform selector.
- **Important symbols/config:** `ImageHistoryWithPlatform`, version gate `>=1.48`.
- **Dependencies/integration:** Uses option pattern and `encodePlatform`.
- **Risks/study notes:** Platform option errors if set twice.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_history_opts.go`
- **Purpose:** Option scaffolding and result type for image history.
- **Important symbols/config:** `ImageHistoryOption`, internal opts struct.
- **Dependencies/integration:** Supports functional option extensibility.
- **Risks/study notes:** Minimal but foundational for API evolution.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_import.go`
- **Purpose:** Import image from stream or source reference.
- **Important symbols/config:** validates target ref, params `fromSrc`,`repo`,`tag`,`message`,`platform`,`changes`.
- **Dependencies/integration:** POST `/images/create` raw body stream.
- **Risks/study notes:** Comment/type name duplication (“ImageImportResult”) in file can confuse quick readers.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_import_opts.go`
- **Purpose:** Source and option structs for image import.
- **Important symbols/config:** `ImageImportSource{Source,SourceName}`, `ImageImportOptions`.
- **Dependencies/integration:** Defines `SourceName="-"` convention for streamed source.
- **Risks/study notes:** `Tag` field marked deprecated in comments.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_inspect.go`
- **Purpose:** Inspect image with optional manifest/platform extras and optional raw capture.
- **Important symbols/config:** `ImageInspect`, `ImageInspectOption`, version gates for `manifests` and `platform`.
- **Dependencies/integration:** GET `/images/{id}/json`, manual body copy + unmarshal.
- **Risks/study notes:** Manual buffering may duplicate memory for large responses when raw capture enabled.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_inspect_opts.go`
- **Purpose:** Functional options and result wrapper for inspect.
- **Important symbols/config:** `ImageInspectWithRawResponse`, `ImageInspectWithManifests`, `ImageInspectWithPlatform`.
- **Dependencies/integration:** Option API consumed by inspect call.
- **Risks/study notes:** Platform pointer can be nil; caller should manage lifetimes if reusing struct pointers.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_list.go`
- **Purpose:** List images with filters and optional manifest/identity enrichments.
- **Important symbols/config:** `ImageListOptions` flags, version checks (`manifests` >=1.47 effective, `identity` requires 1.54).
- **Dependencies/integration:** GET `/images/json`.
- **Risks/study notes:** `Manifests` silently ignored on old daemon after negotiation check; `Identity` hard-fails if unsupported.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_list_opts.go`
- **Purpose:** Options/result types for image list.
- **Important symbols/config:** `All`, `Filters`, `SharedSize`, `Manifests`, `Identity`.
- **Dependencies/integration:** Complements `ImageList`.
- **Risks/study notes:** Feature flags rely on daemon support and negotiated API version.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_load.go`
- **Purpose:** Load image tar stream into daemon.
- **Important symbols/config:** `ImageLoadOption`, `quiet` flag default false, platform selection version-gated.
- **Dependencies/integration:** POST `/images/load` with tar content type.
- **Risks/study notes:** Multiple platforms encoded to repeated query entries; daemon support required.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_load_opts.go`
- **Purpose:** Option API for image load quiet/platforms.
- **Important symbols/config:** `ImageLoadWithQuiet`, `ImageLoadWithPlatforms`.
- **Dependencies/integration:** Prevents duplicate platform option assignment.
- **Risks/study notes:** Caller gets explicit error if options set twice.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_prune.go`
- **Purpose:** Prune unused images.
- **Important symbols/config:** `ImagePruneOptions.Filters`, decode `image.PruneReport`.
- **Dependencies/integration:** POST `/images/prune`.
- **Risks/study notes:** Same generic error phrasing style as other prune endpoints.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_pull.go`
- **Purpose:** Pull image with optional auth retry and JSON progress stream.
- **Important symbols/config:** `ImagePullOptions` (`All`, `RegistryAuth`, `PrivilegeFunc`, `Platforms`), `getAPITagFromNamedRef`, `tryImageCreate`.
- **Dependencies/integration:** Uses distribution/reference and internal JSON message stream wrapper.
- **Risks/study notes:** Multiple platforms currently rejected client-side; reference/tag handling has legacy API constraints.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_pull_opts.go`
- **Purpose:** Pull option model.
- **Important symbols/config:** Auth fields + privilege callback + platforms.
- **Dependencies/integration:** Drives behavior in pull retry flow.
- **Risks/study notes:** Comment typo (“ia multi-platform”) only cosmetic.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_push.go`
- **Purpose:** Push image/tag with auth and JSON stream.
- **Important symbols/config:** rejects digest refs; optional platform (version-gated >=1.46); `tryImagePush`.
- **Dependencies/integration:** Sends empty body intentionally for older daemon compatibility.
- **Risks/study notes:** Platform encoded as JSON string query param, unusual but API-defined.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_push_opts.go`
- **Purpose:** Push option model.
- **Important symbols/config:** `All`, auth/privilege callback, optional single `Platform`.
- **Dependencies/integration:** Used by `ImagePush`.
- **Risks/study notes:** Single-platform push can surprise users expecting full manifest list push.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_remove.go`
- **Purpose:** Remove image with force/prune and optional platform scope.
- **Important symbols/config:** query `force`,`noprune`,`platforms`.
- **Dependencies/integration:** DELETE `/images/{id}` and decode delete responses.
- **Risks/study notes:** Platform-specific deletion semantics depend on daemon multi-platform behavior.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_remove_opts.go`
- **Purpose:** Option/result types for image remove.
- **Important symbols/config:** `Platforms`, `Force`, `PruneChildren`.
- **Dependencies/integration:** Consumed by remove wrapper.
- **Risks/study notes:** `PruneChildren` inverse maps to query `noprune`, easy to misread.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_save.go`
- **Purpose:** Export one or more images as tar stream.
- **Important symbols/config:** `ImageSaveOption`, names list query, platform version gate >=1.48.
- **Dependencies/integration:** GET `/images/get`, cancel-aware reader.
- **Risks/study notes:** Large exports can be long-lived streams; caller must manage context and closure.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_save_opts.go`
- **Purpose:** Option pattern for save platform selection.
- **Important symbols/config:** `ImageSaveWithPlatforms`.
- **Dependencies/integration:** Prevents duplicate assignment.
- **Risks/study notes:** TODO comment indicates platform behavior docs may still need clarification.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_search.go`
- **Purpose:** Search registry images with optional auth retry.
- **Important symbols/config:** `term`, `limit`, filter params, retry via `PrivilegeFunc`.
- **Dependencies/integration:** GET `/images/search` with auth header.
- **Risks/study notes:** Results unsorted by design; client should sort/rank downstream if needed.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_search_opts.go`
- **Purpose:** Search options/result model.
- **Important symbols/config:** `RegistryAuth`, `PrivilegeFunc`, `Filters`, `Limit`.
- **Dependencies/integration:** Shared with search wrapper.
- **Risks/study notes:** Auth callback path mirrors pull/push patterns.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/image_tag.go`
- **Purpose:** Create new tag from existing image/reference.
- **Important symbols/config:** parses source/target, disallows digest target.
- **Dependencies/integration:** POST `/images/{source}/tag`.
- **Risks/study notes:** Error messages include original input for operator debugging.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/login.go`
- **Purpose:** Registry login pass-through to daemon.
- **Important symbols/config:** `RegistryLoginOptions` maps to `registry.AuthConfig`.
- **Dependencies/integration:** POST `/auth`, decode `registry.AuthResponse`.
- **Risks/study notes:** Sensitive credentials in memory; ensure calling code handles secret hygiene.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/network_connect.go`
- **Purpose:** Connect container endpoint to existing network.
- **Important symbols/config:** trims both network and container IDs; `EndpointConfig`.
- **Dependencies/integration:** POST `/networks/{id}/connect`.
- **Risks/study notes:** Endpoint settings compatibility varies by driver.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/network_create.go`
- **Purpose:** Create network with driver/scope/IPAM/options.
- **Important symbols/config:** `NetworkCreateOptions` rich fields including config-only/config-from.
- **Dependencies/integration:** POST `/networks/create`, maps single warning string to slice.
- **Risks/study notes:** `ConfigFrom` only valid with config-only source network; daemon enforces.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/network_disconnect.go`
- **Purpose:** Disconnect container from network.
- **Important symbols/config:** `Force` option.
- **Dependencies/integration:** POST `/networks/{id}/disconnect`.
- **Risks/study notes:** Forced disconnect can disrupt running workloads.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/network_inspect.go`
- **Purpose:** Inspect network with optional verbose/scope and raw capture.
- **Important symbols/config:** `NetworkInspectOptions{Verbose,Scope}`, `decodeWithRaw`.
- **Dependencies/integration:** GET `/networks/{id}`.
- **Risks/study notes:** Verbose content can be substantially larger.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/network_inspect_opts.go`
- **Purpose:** Option struct for network inspect.
- **Important symbols/config:** `Scope`, `Verbose`.
- **Dependencies/integration:** Used by inspect wrapper.
- **Risks/study notes:** Scope semantics daemon-specific.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/network_list.go`
- **Purpose:** List networks with filters.
- **Important symbols/config:** `NetworkListResult.Items`.
- **Dependencies/integration:** GET `/networks`.
- **Risks/study notes:** Filter keys must match daemon-documented set.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/network_list_opts.go`
- **Purpose:** List option struct for networks.
- **Important symbols/config:** `Filters`.
- **Dependencies/integration:** Shared filter codec.
- **Risks/study notes:** None beyond filter schema correctness.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/network_prune.go`
- **Purpose:** Prune unused networks.
- **Important symbols/config:** `NetworkPruneOptions.Filters`, report decode.
- **Dependencies/integration:** POST `/networks/prune`.
- **Risks/study notes:** Pruning can break disconnected-but-expected networks if filters too broad.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/network_remove.go`
- **Purpose:** Remove network by ID/name.
- **Important symbols/config:** `trimID("network",...)`.
- **Dependencies/integration:** DELETE `/networks/{id}`.
- **Risks/study notes:** Empty options currently placeholder.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/node_inspect.go`
- **Purpose:** Inspect Swarm node with raw payload retention.
- **Important symbols/config:** reads body fully then decodes.
- **Dependencies/integration:** GET `/nodes/{id}`.
- **Risks/study notes:** Full buffering increases memory use vs streaming decode; done to preserve raw bytes.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/node_list.go`
- **Purpose:** List Swarm nodes.
- **Important symbols/config:** filter support via `Filters`.
- **Dependencies/integration:** GET `/nodes`.
- **Risks/study notes:** Swarm-only endpoint; non-swarm daemon will error.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/node_remove.go`
- **Purpose:** Remove Swarm node.
- **Important symbols/config:** optional `force=1`.
- **Dependencies/integration:** DELETE `/nodes/{id}`.
- **Risks/study notes:** Force removal can leave operational gaps in cluster.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/node_update.go`
- **Purpose:** Update Swarm node spec with version.
- **Important symbols/config:** query `version`, body `swarm.NodeSpec`.
- **Dependencies/integration:** POST `/nodes/{id}/update`.
- **Risks/study notes:** Requires up-to-date object version for optimistic concurrency.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/ping.go`
- **Purpose:** Ping daemon, parse capability headers, and optionally negotiate API version.
- **Important symbols/config:** `PingOptions{NegotiateAPIVersion,ForceNegotiate}`, `PingResult`, `SwarmStatus`.
- **Dependencies/integration:** Uses non-versioned `/_ping` endpoint with HEAD->GET fallback.
- **Risks/study notes:** Negotiation lock/atomic interplay prevents races; comment about old daemons and missing API version is key compatibility logic.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_create.go`
- **Purpose:** Create plugin from tar context.
- **Important symbols/config:** header `Content-Type: application/x-tar`, query `name`.
- **Dependencies/integration:** POST `/plugins/create`.
- **Risks/study notes:** Stream lifecycle and tar correctness are caller responsibilities.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_disable.go`
- **Purpose:** Disable installed plugin.
- **Important symbols/config:** optional force query.
- **Dependencies/integration:** POST `/plugins/{name}/disable`.
- **Risks/study notes:** Force disable may impact dependent workloads.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_enable.go`
- **Purpose:** Enable plugin with timeout parameter.
- **Important symbols/config:** `timeout` query always set.
- **Dependencies/integration:** POST `/plugins/{name}/enable`.
- **Risks/study notes:** Timeout semantics handled server-side; zero/nonzero behavior should be validated externally.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_inspect.go`
- **Purpose:** Inspect plugin details plus raw payload.
- **Important symbols/config:** `PluginInspectResult{Plugin,Raw}`.
- **Dependencies/integration:** GET `/plugins/{name}/json`.
- **Risks/study notes:** Uses `trimID("plugin",...)`; naming normalization important.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_install.go`
- **Purpose:** Install plugin with privilege negotiation, permission acceptance, optional set/enable post-steps.
- **Important symbols/config:** `PluginInstallOptions`, `checkPluginPermissions`, `pluginOptions` interface, streaming via `io.Pipe`.
- **Dependencies/integration:** `/plugins/privileges` -> `/plugins/pull` -> optional `/set` + `/enable`.
- **Risks/study notes:** Goroutine + pipe error propagation is subtle; deferred cleanup based on `retErr` appears fragile and worth closer audit.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_list.go`
- **Purpose:** List installed plugins.
- **Important symbols/config:** filter support; decode `plugin.ListResponse`.
- **Dependencies/integration:** GET `/plugins`.
- **Risks/study notes:** Response type aliasing requires consistent server schema.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_push.go`
- **Purpose:** Push plugin to registry.
- **Important symbols/config:** auth header `X-Registry-Auth`.
- **Dependencies/integration:** POST `/plugins/{name}/push`, returns stream body.
- **Risks/study notes:** Result body is raw; caller must parse/close.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_remove.go`
- **Purpose:** Remove plugin.
- **Important symbols/config:** optional `force` query.
- **Dependencies/integration:** DELETE `/plugins/{name}`.
- **Risks/study notes:** Same force caveats as disable/remove operations.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_set.go`
- **Purpose:** Update plugin settings via args list.
- **Important symbols/config:** body is `[]string` args.
- **Dependencies/integration:** POST `/plugins/{name}/set`.
- **Risks/study notes:** No client-side validation of arg format.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/plugin_upgrade.go`
- **Purpose:** Upgrade plugin with privilege checks and auth.
- **Important symbols/config:** mirrors install option contract; returns response stream.
- **Dependencies/integration:** `/plugins/privileges` + `/plugins/{name}/upgrade`.
- **Risks/study notes:** Unlike install, no post-enable/set workflow here; behavior delegated fully to daemon.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/request.go`
- **Purpose:** HTTP request construction/sending, JSON body prep, header layering, response/error normalization, connection cleanup.
- **Important symbols/config:** `sendRequest`, `doRequest`, `checkResponseErr`, `jsonEncode`, `ensureReaderClosed`.
- **Dependencies/integration:** Central path used by nearly every API wrapper.
- **Risks/study notes:** Error decoration has many string-matching branches (TLS/Windows); correctness and portability here are high-impact.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/secret_create.go`
- **Purpose:** Create Swarm secret.
- **Important symbols/config:** `SecretCreateOptions.Spec`, decode ID.
- **Dependencies/integration:** POST `/secrets/create`.
- **Risks/study notes:** Decodes into `swarm.ConfigCreateResponse` type; intentional shared shape but easy to misread.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/secret_inspect.go`
- **Purpose:** Inspect secret with raw payload.
- **Important symbols/config:** `SecretInspectResult{Secret,Raw}`.
- **Dependencies/integration:** GET `/secrets/{id}`.
- **Risks/study notes:** Secret metadata only; secret value material is not retrievable by design.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/secret_list.go`
- **Purpose:** List secrets with filters.
- **Important symbols/config:** `SecretListOptions.Filters`.
- **Dependencies/integration:** GET `/secrets`.
- **Risks/study notes:** Filter misuse may expose broader metadata than intended in multi-tenant tooling.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/secret_remove.go`
- **Purpose:** Remove secret by ID.
- **Important symbols/config:** `trimID("secret",...)`.
- **Dependencies/integration:** DELETE `/secrets/{id}`.
- **Risks/study notes:** No force option; daemon enforces in-use constraints.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/secret_update.go`
- **Purpose:** Update secret metadata/spec with version.
- **Important symbols/config:** query `version`.
- **Dependencies/integration:** POST `/secrets/{id}/update`.
- **Risks/study notes:** Version mismatch handling is server-side conflict response.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/service_create.go`
- **Purpose:** Create Swarm service, validate task spec, optionally pin images by digest and populate placement platforms.
- **Important symbols/config:** `ServiceCreateOptions`, `validateServiceSpec`, `imageDigestAndPlatforms`, `digestWarning`.
- **Dependencies/integration:** Uses distribution inspect API, registry auth header, swarm service API.
- **Risks/study notes:** Registry-resolution failure downgrades to warning (non-fatal), potentially causing heterogeneous image versions across nodes.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/service_inspect.go`
- **Purpose:** Inspect service with optional defaults insertion and raw payload.
- **Important symbols/config:** query `insertDefaults`.
- **Dependencies/integration:** GET `/services/{id}`.
- **Risks/study notes:** Boolean formatted via `%v`; reliable but not strict `0/1` style.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/service_list.go`
- **Purpose:** List services with filters and optional status counts.
- **Important symbols/config:** `status=true` query.
- **Dependencies/integration:** GET `/services`.
- **Risks/study notes:** Status augmentation may add server computation cost.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/service_logs.go`
- **Purpose:** Stream service logs with time/follow/tail controls.
- **Important symbols/config:** similar option surface to container logs; timestamp parser.
- **Dependencies/integration:** GET `/services/{id}/logs`, cancel-aware stream.
- **Risks/study notes:** File notes missing detailed stream format docs (explicit TODO).

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/service_remove.go`
- **Purpose:** Remove service.
- **Important symbols/config:** `trimID("service",...)`.
- **Dependencies/integration:** DELETE `/services/{id}`.
- **Risks/study notes:** No options currently; rollback behavior not part of delete path.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/service_update.go`
- **Purpose:** Update Swarm service with versioning, optional rollback, registry-auth source, and optional registry query for digest pinning.
- **Important symbols/config:** `ServiceUpdateOptions` (`RegistryAuthFrom`, `Rollback`, `QueryRegistry`), `validateServiceSpec`.
- **Dependencies/integration:** POST `/services/{id}/update`; reuses image resolution helpers from create.
- **Risks/study notes:** Provided spec ignored when rollback set server-side; callers must understand this control-path.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/swarm_get_unlock_key.go`
- **Purpose:** Retrieve Swarm manager unlock key.
- **Important symbols/config:** decode `swarm.UnlockKeyResponse`.
- **Dependencies/integration:** GET `/swarm/unlockkey`.
- **Risks/study notes:** Key is sensitive; downstream handling must avoid accidental logging.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/swarm_init.go`
- **Purpose:** Initialize Swarm cluster and return manager node ID.
- **Important symbols/config:** `SwarmInitOptions` maps nearly 1:1 to `swarm.InitRequest`.
- **Dependencies/integration:** POST `/swarm/init`.
- **Risks/study notes:** Network pool/subnet choices are architectural and hard to change later.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/swarm_inspect.go`
- **Purpose:** Inspect swarm state/spec.
- **Important symbols/config:** `SwarmInspectResult{Swarm}`.
- **Dependencies/integration:** GET `/swarm`.
- **Risks/study notes:** No raw payload capture unlike some other inspect methods.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/swarm_join.go`
- **Purpose:** Join node to existing swarm.
- **Important symbols/config:** `JoinToken`, remote addresses, availability.
- **Dependencies/integration:** POST `/swarm/join`.
- **Risks/study notes:** Join token is secret material; should be sourced securely.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/swarm_leave.go`
- **Purpose:** Leave swarm with optional force.
- **Important symbols/config:** query `force=1`.
- **Dependencies/integration:** POST `/swarm/leave`.
- **Risks/study notes:** Force-leave can affect quorum/manager health.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/swarm_unlock.go`
- **Purpose:** Unlock an autolocked swarm.
- **Important symbols/config:** `SwarmUnlockOptions.Key`.
- **Dependencies/integration:** POST `/swarm/unlock`.
- **Risks/study notes:** Unlock key handling is security-sensitive.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/swarm_update.go`
- **Purpose:** Update swarm spec/tokens/unlock key rotation settings.
- **Important symbols/config:** query booleans for rotate flags + `version`.
- **Dependencies/integration:** POST `/swarm/update`.
- **Risks/study notes:** Token/key rotation can disrupt automation if consumers not updated.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/system_disk_usage.go`
- **Purpose:** Unified disk-usage API wrapper with modern (`system.DiskUsage`) and legacy response compatibility.
- **Important symbols/config:** `DiskUsageOptions`, per-object result structs, legacy conversion helpers, version gate at `1.52`.
- **Dependencies/integration:** GET `/system/df`; consumes container/image/volume/build types.
- **Risks/study notes:** Legacy conversion logic has nontrivial reclaimable math; high-value area for regression tests.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/client/system_events.go`
- **Purpose:** Stream daemon events asynchronously via channels.
- **Important symbols/config:** `EventsListOptions`, `EventsResult{Messages,Err}`, content negotiation for JSON line formats.
- **Dependencies/integration:** GET `/events`, `internal.NewJSONStreamDecoder`, timestamp query builder.
- **Risks/study notes:** Caller must cancel context/read channels to avoid leaks; startup synchronization (`started` channel) ensures immediate error delivery semantics.

