# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_create_opts.go

Source group: `group-033746-8271d28c3a77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/LICENSE`
- **Purpose:** Declares Apache-2.0 terms for this vendored client package.
- **Key terms:** Copyright/patent grants, redistribution conditions (`LICENSE`/`NOTICE` handling), contribution licensing.
- **Integration role:** Legal boundary for downstream reuse/modification of the client.
- **Risks/study notes:** Compliance risk if modified files lack notices or required attributions.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/README.md`
- **Purpose:** High-level intro and usage example for the Go Docker Engine API client.
- **Important symbols/config:** `client.New`, `client.FromEnv`, `WithUserAgent`, `ContainerList`.
- **Integration role:** Entry documentation for consumers and confirms CLI uses same package.
- **Risks/study notes:** Example assumes API negotiation and environment variables are correctly set.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/auth.go`
- **Purpose:** Wraps static registry auth into callback form.
- **Important symbols:** `staticAuth(registryAuth string) registry.RequestAuthConfig`.
- **Dependencies/integration:** Used by pull/push retry paths that accept auth provider function.
- **Risks/study notes:** No refresh/rotation logic; strictly returns fixed encoded auth.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/build_cancel.go`
- **Purpose:** Client API call to cancel an active build by ID.
- **Important symbols:** `BuildCancel`, `BuildCancelOptions/Result`, query key `id`.
- **Integration role:** Complements build APIs using `BuildID`.
- **Risks/study notes:** Empty result type; caller only gets success/failure.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/build_prune.go`
- **Purpose:** Prunes BuildKit/build cache and returns prune report.
- **Important symbols/config:** `BuildCachePruneOptions` (`All`, space constraints, `Filters`), API-compat branch for `keep-storage` vs `reserved-space`.
- **Dependencies/integration:** Uses `versions` helpers and `build.CachePruneReport`.
- **Risks/study notes:** `int64` cast to `int` for query serialization could be risky on narrow arch; compatibility TODO tied to old API support.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/checkpoint_create.go`
- **Purpose:** Creates container checkpoint.
- **Important symbols:** `CheckpointCreateOptions` (`CheckpointID/Dir`, `Exit`), `trimID`.
- **Dependencies/integration:** Sends `checkpoint.CreateRequest` to `/containers/{id}/checkpoints`.
- **Risks/study notes:** Feature is experimental at API level; empty result placeholder.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/checkpoint_list.go`
- **Purpose:** Lists checkpoints for a container.
- **Important symbols:** `CheckpointListOptions.CheckpointDir`, `CheckpointListResult.Items`.
- **Dependencies/integration:** GET `/containers/{id}/checkpoints`, decodes `[]checkpoint.Summary`.
- **Risks/study notes:** No `trimID` call here unlike other methods; relies on server-side handling.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/checkpoint_remove.go`
- **Purpose:** Removes a named checkpoint.
- **Important symbols:** `CheckpointRemoveOptions` (`CheckpointID`, `CheckpointDir`), `trimID`.
- **Dependencies/integration:** DELETE `/containers/{id}/checkpoints/{checkpoint}`.
- **Risks/study notes:** Empty result; no local validation for empty checkpoint name.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/client.go`
- **Purpose:** Core client construction, transport setup, API version negotiation, dialer behavior.
- **Important symbols/config:** `Client`, `New`, `MaxAPIVersion=1.54`, `MinAPIVersion=1.40`, `DummyHost`, `CheckRedirect`, `ParseHostURL`, `Dialer`.
- **Dependencies/integration:** `go-connections/sockets`, OTel transport wrapping, `versions`, `containerd/errdefs`.
- **Risks/study notes:** Mixed protocol/transport layering noted by TODO; TLS path in `dialerFromTransport` intentionally bypasses custom dialer; negotiation state is mutable/shared.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/client_interfaces.go`
- **Purpose:** Defines large interface surface for API client capabilities.
- **Important symbols:** `APIClient`, sub-interfaces per domain (container/image/network/swarm/etc.), `HijackDialer`.
- **Integration role:** Contract used by callers/mocks; groups stable vs experimental checkpoint API.
- **Risks/study notes:** Interface breadth is high; implementation drift risk when adding methods.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/client_options.go`
- **Purpose:** Functional options for configuring client host/TLS/version/headers/tracing/hooks.
- **Important symbols/config:** `Opt`, `FromEnv`, `WithHost`, `WithTLSClientConfig(FromEnv)`, `WithAPIVersion(FromEnv)`, `WithResponseHook`.
- **Dependencies/integration:** `tlsconfig`, `sockets`, OTel options.
- **Risks/study notes:** `WithTLSClientConfigFromEnv` replaces entire `http.Client` (explicit FIXME); header duplicate canonicalization checks are strict.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/client_responsehook.go`
- **Purpose:** RoundTripper wrapper to execute response hooks.
- **Important symbols:** `responseHookTransport`, `RoundTrip`.
- **Integration role:** Injected in `New` when hooks configured.
- **Risks/study notes:** Hooks run synchronously and can affect latency; hooks must not consume body.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/client_unix.go`
- **Purpose:** Non-Windows defaults/shims.
- **Important symbols:** `DefaultDockerHost=unix:///var/run/docker.sock`, `dialPipeContext` returns `EAFNOSUPPORT`.
- **Integration role:** Build-tag selected platform default.
- **Risks/study notes:** Named pipe dial intentionally unsupported here.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/client_windows.go`
- **Purpose:** Windows defaults and npipe dial.
- **Important symbols:** `DefaultDockerHost=npipe:////./pipe/docker_engine`, `winio.DialPipeContext`.
- **Integration role:** Windows build target support.
- **Risks/study notes:** Depends on `go-winio`; npipe permissions can fail for non-elevated users.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/config_create.go`
- **Purpose:** Creates Swarm config objects.
- **Important symbols:** `ConfigCreateOptions.Spec`, decodes `swarm.ConfigCreateResponse.ID`.
- **Integration role:** Swarm config management API.
- **Risks/study notes:** Minimal validation; server enforces spec semantics.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/config_inspect.go`
- **Purpose:** Fetches config plus raw JSON payload.
- **Important symbols:** `ConfigInspectResult{Config, Raw}`, `decodeWithRaw`, `trimID`.
- **Integration role:** Useful for both typed and raw diff/forward compatibility.
- **Risks/study notes:** Caller must handle potential schema evolution in `Raw`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/config_list.go`
- **Purpose:** Lists configs with filter support.
- **Important symbols:** `ConfigListOptions.Filters`, `updateURLValues`.
- **Integration role:** Standard list pattern for Swarm objects.
- **Risks/study notes:** Filter serialization panics if marshal fails (from `Filters` implementation).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/config_remove.go`
- **Purpose:** Removes Swarm config by ID.
- **Important symbols:** `trimID`, DELETE `/configs/{id}`.
- **Integration role:** Lifecycle operation.
- **Risks/study notes:** Empty result struct; failure details only via error.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/config_update.go`
- **Purpose:** Updates config with optimistic version.
- **Important symbols:** `ConfigUpdateOptions{Version, Spec}`, query `version`.
- **Integration role:** Concurrency-safe update flow with Swarm version.
- **Risks/study notes:** Caller must supply current version to avoid conflict.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_attach.go`
- **Purpose:** Hijacked attach to container stdio/log streams.
- **Important symbols/config:** `ContainerAttachOptions`, `postHijacked`, stream multiplexing docs.
- **Dependencies/integration:** `HijackedResponse`; compatible with `stdcopy`.
- **Risks/study notes:** Caller must close hijacked connection; TTY/non-TTY framing differences are easy to misuse.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_commit.go`
- **Purpose:** Commits container to image/tag.
- **Important symbols:** `ContainerCommitOptions`, reference parsing, digest-reference rejection.
- **Dependencies/integration:** `distribution/reference`, `container.CommitResponse`.
- **Risks/study notes:** Rejects digested target; name/tag normalization may surprise callers.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_copy.go`
- **Purpose:** Implements stat/copy to/from container archive endpoints.
- **Important symbols/config:** `ContainerStatPath`, `CopyToContainer`, `CopyFromContainer`, `X-Docker-Container-Path-Stat`.
- **Dependencies/integration:** TAR-based content semantics, base64+JSON header decode.
- **Risks/study notes:** Path normalization uses `filepath.ToSlash`; malformed stat header yields copy errors.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_create.go`
- **Purpose:** Creates containers with config composition/validation.
- **Important symbols/config:** `ContainerCreate`, `formatPlatform`, capability normalization helpers.
- **Dependencies/integration:** Uses `container.CreateRequest`, optional `HostConfig/NetworkingConfig`.
- **Risks/study notes:** Requires exactly one image source (`Image` vs `Config.Image`); capability normalization doesn’t validate support.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_create_opts.go`
- **Purpose:** Request/response types for container create.
- **Important symbols:** `ContainerCreateOptions`, shortcut `Image` field, `ContainerCreateResult`.
- **Integration role:** Stable typed API boundary.
- **Risks/study notes:** Conflicting image fields handled in `ContainerCreate`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_diff.go`
- **Purpose:** Returns filesystem changes since container start.
- **Important symbols:** `ContainerDiff`, GET `/changes`, `[]container.FilesystemChange`.
- **Integration role:** Debug/inspection feature.
- **Risks/study notes:** No options currently consumed.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_diff_opts.go`
- **Purpose:** Option/result wrappers for diff API.
- **Important symbols:** empty `ContainerDiffOptions`, `ContainerDiffResult.Changes`.
- **Integration role:** Future-proofs method signature.
- **Risks/study notes:** Placeholder-only options can confuse users expecting controls.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_exec.go`
- **Purpose:** Full exec lifecycle: create/start/attach/inspect/resize helpers.
- **Important symbols/config:** `ExecCreate/Start/Attach/Inspect`, `ConsoleSize`, `getConsoleSize` validation.
- **Dependencies/integration:** `postHijacked` for attach; `container.Exec*` request/response types.
- **Risks/study notes:** Console size invalid without TTY; attach stream multiplexing rules mirror container attach.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_export.go`
- **Purpose:** Streams exported container filesystem tar.
- **Important symbols:** `ContainerExportResult io.ReadCloser`, `newCancelReadCloser`.
- **Integration role:** Backup/migration workflows.
- **Risks/study notes:** Caller must close stream; long-running exports depend on context handling.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_inspect.go`
- **Purpose:** Inspects container and preserves raw JSON.
- **Important symbols/config:** `ContainerInspectOptions.Size`, `ContainerInspectResult{Container, Raw}`.
- **Integration role:** Runtime/state introspection endpoint.
- **Risks/study notes:** Size computation can be expensive.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_kill.go`
- **Purpose:** Sends signal/kill to container.
- **Important symbols:** `ContainerKillOptions.Signal`, POST `/kill`.
- **Integration role:** Forceful lifecycle control.
- **Risks/study notes:** Signal semantics vary by runtime/OS.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_list.go`
- **Purpose:** Lists containers with core filters.
- **Important symbols/config:** `All`, `Limit`, `Size`, `Filters`; deprecated `Latest/Since/Before`.
- **Integration role:** Common inventory API.
- **Risks/study notes:** Deprecated fields are non-functional; callers should migrate to filters.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_logs.go`
- **Purpose:** Retrieves/streams container logs.
- **Important symbols/config:** since/until parsing via `timestamp`, `Tail`, `Follow`, `Details`, multiplexing docs.
- **Integration role:** Observability/log consumption API.
- **Risks/study notes:** Invalid time input returns parse error; framing differs with TTY.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_pause.go`
- **Purpose:** Pauses container process execution.
- **Important symbols:** POST `/pause`, placeholder options/result.
- **Integration role:** Runtime control primitive.
- **Risks/study notes:** No local checks for state compatibility.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_prune.go`
- **Purpose:** Prunes unused containers.
- **Important symbols:** `ContainerPruneOptions.Filters`, decodes `container.PruneReport`.
- **Integration role:** Cleanup/GC flow.
- **Risks/study notes:** Error message text capitalization inconsistent with other prune methods.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_remove.go`
- **Purpose:** Removes container with optional force/volume/link flags.
- **Important symbols:** query flags `v`, `link`, `force`.
- **Integration role:** Lifecycle deletion endpoint.
- **Risks/study notes:** Force may destroy running workloads; no confirmation layer.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_rename.go`
- **Purpose:** Renames a container with client-side validation.
- **Important symbols:** trims/validates `NewName`, rejects blank or `/`.
- **Integration role:** Prevents older daemon corner case before request.
- **Risks/study notes:** Validation stricter to maintain backward compatibility behavior.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_resize.go`
- **Purpose:** Resizes TTY for container and exec.
- **Important symbols:** `ContainerResize`, `ExecResize`, query `h/w`.
- **Integration role:** Interactive terminal tooling support.
- **Risks/study notes:** Uses `uint` while backend expects `uint32` (documented FIXME).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_restart.go`
- **Purpose:** Restarts container with optional signal/timeout.
- **Important symbols/config:** `Timeout *int` semantics (`nil`, `-1`, `0`, positive), `Signal`.
- **Integration role:** Controlled restart operation.
- **Risks/study notes:** Timeout meaning is nuanced; caller misuse can cause abrupt kills.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_start.go`
- **Purpose:** Starts container, optionally from checkpoint.
- **Important symbols:** `CheckpointID`, `CheckpointDir`.
- **Integration role:** Start path with CRIU-related hooks.
- **Risks/study notes:** Checkpoint options only valid when daemon supports restore workflow.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_stats.go`
- **Purpose:** Streams or snapshots container resource stats.
- **Important symbols/config:** `Stream`, `IncludePreviousSample`, `one-shot` query behavior.
- **Integration role:** Metrics collection API.
- **Risks/study notes:** Version quirks noted for old daemons (`stream`+`one-shot` conflict).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_stop.go`
- **Purpose:** Graceful stop with timeout/signal controls.
- **Important symbols/config:** same timeout semantics as restart.
- **Integration role:** Normal shutdown path.
- **Risks/study notes:** Negative timeout means no forced kill; could hang indefinitely.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_top.go`
- **Purpose:** Returns process table from container namespace.
- **Important symbols:** `ps_args` from joined `Arguments`, `container.TopResponse`.
- **Integration role:** Runtime diagnostics.
- **Risks/study notes:** Argument joining is shell-like string; quoting nuance left to daemon parsing.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_unpause.go`
- **Purpose:** Resumes paused container.
- **Important symbols:** POST `/unpause`.
- **Integration role:** Complements pause API.
- **Risks/study notes:** Empty options/result placeholders.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_update.go`
- **Purpose:** Updates container resources/restart policy.
- **Important symbols:** `ContainerUpdateOptions`, maps to `container.UpdateConfig`.
- **Integration role:** Runtime mutation endpoint.
- **Risks/study notes:** Partial update behavior depends on nil pointers and daemon defaults.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/container_wait.go`
- **Purpose:** Async wait API returning result/error channels.
- **Important symbols/config:** `ContainerWaitOptions.Condition`, goroutine decode path, proxy plaintext error handling.
- **Integration role:** Synchronization primitive for lifecycle orchestration.
- **Risks/study notes:** Channels are not both closed on completion here; callers must handle one-shot semantics carefully.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/distribution_inspect.go`
- **Purpose:** Queries registry-backed digest/manifest metadata for an image.
- **Important symbols:** optional `EncodedRegistryAuth`, `registry.DistributionInspect`.
- **Integration role:** Used by service image pinning and platform resolution.
- **Risks/study notes:** Empty imageRef treated as not-found; requires registry connectivity/auth.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/envvars.go`
- **Purpose:** Defines env var constants and security-focused docs.
- **Important symbols:** `DOCKER_HOST`, `DOCKER_API_VERSION`, `DOCKER_CERT_PATH`, `DOCKER_TLS_VERIFY`.
- **Integration role:** Shared config contract for `FromEnv` option family.
- **Risks/study notes:** Strong warning that remote daemon API access is root-equivalent.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/errors.go`
- **Purpose:** Error typing/translation helpers and API-version guard.
- **Important symbols:** `errConnectionFailed`, `IsErrConnectionFailed`, `objectNotFoundError`, `requiresVersion`, `httpErrorFromStatusCode`.
- **Integration role:** Harmonizes transport/API errors into `errdefs` categories.
- **Risks/study notes:** `requiresVersion` triggers negotiation side effects before feature checks.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/filters.go`
- **Purpose:** Typed filter builder and query serializer.
- **Important symbols:** `Filters`, `Add`, `Clone`, `updateURLValues`.
- **Integration role:** Reused across list/prune/search endpoints.
- **Risks/study notes:** `updateURLValues` panics on JSON marshal failure (assumed impossible for builtin types).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/hijack.go`
- **Purpose:** Implements HTTP upgrade/hijack transport for attach/exec/proxy flows.
- **Important symbols:** `postHijacked`, `DialHijack`, `setupHijackConn`, `HijackedResponse`, `CloseWrite`.
- **Dependencies/integration:** Uses raw conn + OTel transport round-trip.
- **Risks/study notes:** Manual TCP keepalive tuning; protocol upgrade errors can be subtle.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_build.go`
- **Purpose:** Starts image build and maps options to query params.
- **Important symbols/config:** `ImageBuild`, `imageBuildOptionsToQuery`, `X-Registry-Config`, tar content-type.
- **Dependencies/integration:** Build options depend on daemon/BuildKit capabilities.
- **Risks/study notes:** Multiple platforms explicitly rejected client-side; many legacy flags retained.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_build_opts.go`
- **Purpose:** Rich option model for build requests plus stream result wrapper.
- **Important symbols:** `ImageBuildOptions`, `ImageBuildOutput`, `ImageBuildResult.Body`.
- **Integration role:** Primary API surface for build features.
- **Risks/study notes:** Large struct mixes legacy and BuildKit-only fields; compatibility testing is important.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_history.go`
- **Purpose:** Fetches image layer history with optional platform selection.
- **Important symbols:** `ImageHistoryWithPlatform`, version gate `1.48`.
- **Integration role:** Query-building + option-application pattern reused in image APIs.
- **Risks/study notes:** Option rejects duplicate platform assignment.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_history_opts.go`
- **Purpose:** Functional option types and result type for history API.
- **Important symbols:** `ImageHistoryOption`, `imageHistoryOpts`, `ImageHistoryResult`.
- **Integration role:** Encapsulates API-only options without expanding method args.
- **Risks/study notes:** Minimal; straightforward option container.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_import.go`
- **Purpose:** Imports image from source stream/remote into daemon.
- **Important symbols:** `ImageImport`, `fromSrc/repo/tag/message/platform/changes` query mapping.
- **Dependencies/integration:** Reference validation via `distribution/reference`.
- **Risks/study notes:** Source semantics (`SourceName="-"`) must be correct for streamed uploads.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_import_opts.go`
- **Purpose:** Source and option structs for import endpoint.
- **Important symbols:** `ImageImportSource`, `ImageImportOptions`.
- **Integration role:** Separates source stream and metadata controls.
- **Risks/study notes:** `Tag` noted deprecated; callers should avoid relying on it long-term.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_inspect.go`
- **Purpose:** Inspect image with optional manifests/platform and raw-response capture.
- **Important symbols/config:** `ImageInspect`, version gates (`manifests>=1.48`, `platform>=1.49`), `opts.raw`.
- **Integration role:** Advanced inspect path for multi-platform metadata.
- **Risks/study notes:** Reads whole body into buffer; potential memory cost for large payloads.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_inspect_opts.go`
- **Purpose:** Functional options for inspect behaviors.
- **Important symbols:** `ImageInspectWithRawResponse`, `ImageInspectWithManifests`, `ImageInspectWithPlatform`.
- **Integration role:** Keeps inspect method extensible.
- **Risks/study notes:** No conflict validation between manifests/platform options (server-side behavior decides).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_list.go`
- **Purpose:** Lists images with filters and optional manifests/identity enrichment.
- **Important symbols/config:** `Manifests` gated by negotiated version (`>=1.47`), `Identity` requires `>=1.54`.
- **Integration role:** Backward-compatible option degradation by API version.
- **Risks/study notes:** `Manifests` silently ignored on old daemons; `Identity` hard-fails if too old.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_list_opts.go`
- **Purpose:** Option/result types for image listing.
- **Important symbols:** `All`, `Filters`, `SharedSize`, `Manifests`, `Identity`.
- **Integration role:** Declarative list configuration.
- **Risks/study notes:** Some flags depend on newer API support handled in caller.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_load.go`
- **Purpose:** Loads tarred image(s) into daemon with optional platform filtering.
- **Important symbols/config:** quiet flag, `ImageLoadWithPlatforms` version gate `>=1.48`.
- **Integration role:** Import pipeline for saved images.
- **Risks/study notes:** Stream must be closed; platform filtering only meaningful for multi-platform archives.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_load_opts.go`
- **Purpose:** Functional options for image load.
- **Important symbols:** `ImageLoadWithQuiet`, `ImageLoadWithPlatforms` (single-set guard).
- **Integration role:** Avoids method signature growth.
- **Risks/study notes:** Duplicate platform option application returns error.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_prune.go`
- **Purpose:** Prunes unused images.
- **Important symbols:** `ImagePruneOptions.Filters`, `image.PruneReport`.
- **Integration role:** Image cleanup API.
- **Risks/study notes:** Error strings differ style-wise from other files; functional behavior simple.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_pull.go`
- **Purpose:** Pulls image with auth fallback and JSON stream response.
- **Important symbols/config:** `ImagePullResponse` (`JSONMessages`, `Wait`), `tryImageCreate`, `getAPITagFromNamedRef`.
- **Dependencies/integration:** `internal.NewJSONMessageStream`, registry auth callback pattern.
- **Risks/study notes:** Multiple platforms currently rejected; legacy tag/digest API translation still required.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_pull_opts.go`
- **Purpose:** Pull options including auth and privilege callback.
- **Important symbols:** `All`, `RegistryAuth`, `PrivilegeFunc`, `Platforms`.
- **Integration role:** Input model for pull retries and platform selection.
- **Risks/study notes:** Comment typo (`ia`) only cosmetic; multi-platform depends on daemon/client support path.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_push.go`
- **Purpose:** Pushes image/tag with auth fallback and streamed progress.
- **Important symbols/config:** rejects digest refs, optional platform (`>=1.46`), sends `http.NoBody` for old-daemon compatibility.
- **Integration role:** Mirrors pull flow with `internal.NewJSONMessageStream`.
- **Risks/study notes:** Pushing without tag defaults through reference normalization; platform push behavior is specific to manifest subsets.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_push_opts.go`
- **Purpose:** Push option struct.
- **Important symbols:** `All`, `RegistryAuth`, `PrivilegeFunc`, optional single `Platform`.
- **Integration role:** Controls full-repo vs tag push and auth escalation path.
- **Risks/study notes:** Platform push available only on newer API (enforced in caller).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_remove.go`
- **Purpose:** Removes image(s) with force/prune/platform filters.
- **Important symbols:** `force`, `noprune`, `platforms` query encoding.
- **Integration role:** Delete endpoint wrapper returning per-item delete responses.
- **Risks/study notes:** Platform-targeted remove requires correct platform encoding and daemon support.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_remove_opts.go`
- **Purpose:** Option/result types for image remove.
- **Important symbols:** `Platforms`, `Force`, `PruneChildren`, `Items []image.DeleteResponse`.
- **Integration role:** Declarative remove controls.
- **Risks/study notes:** `PruneChildren` inverted into `noprune` query in caller.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_save.go`
- **Purpose:** Streams one or more images as tar archive.
- **Important symbols/config:** `names` query, optional platform(s) (`>=1.48`).
- **Integration role:** Export path complementing `ImageLoad`.
- **Risks/study notes:** Caller must close stream; platform filter only affects multi-platform images.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_save_opts.go`
- **Purpose:** Functional options for save endpoint.
- **Important symbols:** `ImageSaveWithPlatforms`, duplicate-set guard.
- **Integration role:** Extensible option pattern.
- **Risks/study notes:** TODO indicates unclear documented behavior for non-matching single-platform cases.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_search.go`
- **Purpose:** Searches remote registry via daemon with optional auth retry.
- **Important symbols:** `term`, `limit`, `Filters`, `PrivilegeFunc`.
- **Integration role:** Registry discovery API.
- **Risks/study notes:** Results unsorted; auth retry path must close previous response carefully (handled).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_search_opts.go`
- **Purpose:** Option/result wrappers for search.
- **Important symbols:** `ImageSearchResult.Items`, auth + filters + limit fields.
- **Integration role:** Stable typed inputs.
- **Risks/study notes:** Behavior depends on registry backend and daemon mediator.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/image_tag.go`
- **Purpose:** Adds/updates tag for source image reference.
- **Important symbols:** source validation, target normalization, digest-tag rejection.
- **Integration role:** Local image metadata operation.
- **Risks/study notes:** Uses raw `source` in path after parse validation; tag defaults via `TagNameOnly`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/login.go`
- **Purpose:** Authenticates registry credentials via daemon `/auth`.
- **Important symbols:** `RegistryLoginOptions`, `registry.AuthConfig/AuthResponse`.
- **Integration role:** Credential verification path for registry operations.
- **Risks/study notes:** Sensitive fields in memory; no additional redaction in this layer.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/network_connect.go`
- **Purpose:** Connects container endpoint to network.
- **Important symbols:** trims network/container IDs, `network.ConnectRequest`.
- **Integration role:** Runtime networking manipulation.
- **Risks/study notes:** Endpoint config compatibility depends on driver/network type.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/network_create.go`
- **Purpose:** Creates networks including config-only/config-from flows.
- **Important symbols/config:** `NetworkCreateOptions` comprehensive network settings; response warning adaptation.
- **Integration role:** Provisioning primitive for container/service networking.
- **Risks/study notes:** Misconfigurations (IPAM/scope/ingress) are only server-validated.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/network_disconnect.go`
- **Purpose:** Disconnects container from network.
- **Important symbols:** `NetworkDisconnectOptions{Container,Force}`, request body struct.
- **Integration role:** Network lifecycle control.
- **Risks/study notes:** Force disconnect may impact live traffic.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/network_inspect.go`
- **Purpose:** Inspect network with optional verbose/scope and raw capture.
- **Important symbols:** `NetworkInspectOptions`, `decodeWithRaw`.
- **Integration role:** Diagnostics/metadata retrieval.
- **Risks/study notes:** Scope param semantics daemon-dependent.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/network_inspect_opts.go`
- **Purpose:** Option struct for network inspect.
- **Important symbols:** `Scope`, `Verbose`.
- **Integration role:** Future-safe argument container.
- **Risks/study notes:** No local validation.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/network_list.go`
- **Purpose:** Lists networks with filters.
- **Important symbols:** `NetworkListResult.Items`, `Filters`.
- **Integration role:** Inventory endpoint wrapper.
- **Risks/study notes:** Straightforward; filter encoding shared via `Filters`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/network_list_opts.go`
- **Purpose:** Option struct for network listing.
- **Important symbols:** `Filters`.
- **Integration role:** Consistent option API.
- **Risks/study notes:** None beyond filter semantics.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/network_prune.go`
- **Purpose:** Prunes unused networks.
- **Important symbols:** `NetworkPruneOptions.Filters`, `network.PruneReport`.
- **Integration role:** GC endpoint for networking resources.
- **Risks/study notes:** Error text not normalized (“Error retrieving…”).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/network_remove.go`
- **Purpose:** Removes network by ID/name.
- **Important symbols:** `trimID("network", ...)`, DELETE call.
- **Integration role:** Network teardown.
- **Risks/study notes:** Empty options/result placeholders.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/node_inspect.go`
- **Purpose:** Inspects swarm node and returns raw payload.
- **Important symbols:** full body read then decode, `NodeInspectResult{Node,Raw}`.
- **Integration role:** Swarm node diagnostics.
- **Risks/study notes:** Reads entire response into memory (usually small, but unbounded by client).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/node_list.go`
- **Purpose:** Lists swarm nodes with filters.
- **Important symbols:** `NodeListOptions.Filters`, decode `[]swarm.Node`.
- **Integration role:** Swarm management listing.
- **Risks/study notes:** Standard list pattern.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/node_remove.go`
- **Purpose:** Removes swarm node, optionally force.
- **Important symbols:** query `force=1`.
- **Integration role:** Swarm membership management.
- **Risks/study notes:** Force removal can destabilize cluster if misused.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/node_update.go`
- **Purpose:** Updates node spec with version gate via request version param.
- **Important symbols:** `NodeUpdateOptions{Version,Spec}`.
- **Integration role:** Swarm node config mutation.
- **Risks/study notes:** Requires current object version to avoid conflict.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/ping.go`
- **Purpose:** `_ping` logic, API negotiation orchestration, and header parsing.
- **Important symbols/config:** `PingOptions{NegotiateAPIVersion,ForceNegotiate}`, `PingResult`, `SwarmStatus`, HEAD->GET fallback.
- **Integration role:** Foundation for lazy version negotiation used across client.
- **Risks/study notes:** Negotiation mutates shared client version; old-daemon fallback behavior is critical for compatibility.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_create.go`
- **Purpose:** Creates plugin from tar context.
- **Important symbols:** tar `Content-Type`, query `name`.
- **Integration role:** Plugin lifecycle provisioning.
- **Risks/study notes:** Server-side validation does heavy lifting; result is placeholder.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_disable.go`
- **Purpose:** Disables installed plugin.
- **Important symbols:** optional `force`.
- **Integration role:** Plugin state control.
- **Risks/study notes:** Disabling active plugin may affect dependent workloads.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_enable.go`
- **Purpose:** Enables plugin with timeout.
- **Important symbols:** query `timeout`.
- **Integration role:** Complements plugin install/upgrade flows.
- **Risks/study notes:** Timeout semantics depend on daemon behavior.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_inspect.go`
- **Purpose:** Inspects plugin and preserves raw payload.
- **Important symbols:** `PluginInspectResult{Plugin,Raw}`, `decodeWithRaw`.
- **Integration role:** Diagnostics and tooling introspection.
- **Risks/study notes:** None significant beyond schema changes.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_install.go`
- **Purpose:** Installs plugin with privilege negotiation, optional config args, optional auto-enable.
- **Important symbols/config:** `PluginInstallOptions` callbacks, `checkPluginPermissions`, pipe copy goroutine, cleanup on failure.
- **Dependencies/integration:** `/plugins/privileges`, `/plugins/pull`, then `PluginSet`/`PluginEnable`.
- **Risks/study notes:** Complex async flow; `retErr` usage in deferred cleanup path is subtle and worth close review in tests.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_list.go`
- **Purpose:** Lists installed plugins with filters.
- **Important symbols:** decodes `plugin.ListResponse` into result slice.
- **Integration role:** Plugin inventory API.
- **Risks/study notes:** Straightforward list wrapper.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_push.go`
- **Purpose:** Pushes plugin to registry and returns stream.
- **Important symbols:** `registry.AuthHeader`, response `io.ReadCloser`.
- **Integration role:** Distribution path for plugins.
- **Risks/study notes:** Caller must close returned stream.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_remove.go`
- **Purpose:** Removes plugin, optionally force.
- **Important symbols:** query `force`.
- **Integration role:** Plugin teardown endpoint.
- **Risks/study notes:** Force removal may bypass safety checks.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_set.go`
- **Purpose:** Updates plugin settings via args list.
- **Important symbols:** POST `/plugins/{name}/set` with `[]string`.
- **Integration role:** Post-install configuration path.
- **Risks/study notes:** Argument schema is plugin-specific and not client-validated.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/plugin_upgrade.go`
- **Purpose:** Upgrades plugin with privilege check and auth.
- **Important symbols:** shares `pluginOptions` methods with install path, returns response body stream.
- **Integration role:** Update path for plugin artifacts.
- **Risks/study notes:** Returns raw body without wrapper helpers; caller must manage stream lifecycle.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/request.go`
- **Purpose:** HTTP request core: build/send/do, JSON prep, error mapping, header logic, response draining.
- **Important symbols/config:** `sendRequest`, `doRequest`, `checkResponseErr`, `jsonEncode`, `ensureReaderClosed`, `addHeaders`.
- **Dependencies/integration:** Central utility used by nearly all client methods.
- **Risks/study notes:** Many heuristic string matches in connection error decoration; `ensureReaderClosed` only drains 512 bytes by design.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/secret_create.go`
- **Purpose:** Creates Swarm secret.
- **Important symbols:** `SecretCreateOptions.Spec`, decodes response ID.
- **Integration role:** Secret lifecycle API.
- **Risks/study notes:** Uses `swarm.ConfigCreateResponse` type for decode (shared shape).

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/secret_inspect.go`
- **Purpose:** Inspects secret with raw payload capture.
- **Important symbols:** `SecretInspectResult{Secret,Raw}`, `trimID`.
- **Integration role:** Secret introspection.
- **Risks/study notes:** Standard decode-with-raw pattern.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/secret_list.go`
- **Purpose:** Lists secrets with filters.
- **Important symbols:** `SecretListOptions.Filters`, result items.
- **Integration role:** Swarm secret inventory.
- **Risks/study notes:** Straightforward list path.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/secret_remove.go`
- **Purpose:** Removes secret by ID.
- **Important symbols:** `trimID`, DELETE endpoint.
- **Integration role:** Secret teardown.
- **Risks/study notes:** Empty options/result placeholders.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/secret_update.go`
- **Purpose:** Updates secret with versioned write.
- **Important symbols:** query `version`, `SecretSpec`.
- **Integration role:** Concurrency-safe mutation.
- **Risks/study notes:** Caller must provide current metadata version.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/service_create.go`
- **Purpose:** Creates Swarm service, validates spec, optionally resolves image digest/platform from registry.
- **Important symbols/config:** `ServiceCreateOptions`, `validateServiceSpec`, `resolveContainerSpecImage`, `imageWithTagString`, warning aggregation.
- **Dependencies/integration:** Uses `DistributionInspect`; sets registry auth header.
- **Risks/study notes:** Registry lookup failures degrade to warnings (not hard errors) and may cause heterogeneous image versions across nodes.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/service_inspect.go`
- **Purpose:** Inspects service, optional `insertDefaults`.
- **Important symbols:** `ServiceInspectOptions.InsertDefaults`, raw capture.
- **Integration role:** Service config/runtime introspection.
- **Risks/study notes:** Always sends `insertDefaults` param as formatted bool.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/service_list.go`
- **Purpose:** Lists services with filters and optional status counts.
- **Important symbols:** `Status` query flag.
- **Integration role:** Service inventory endpoint.
- **Risks/study notes:** Status enrichment may cost extra server work.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/service_logs.go`
- **Purpose:** Streams service logs with timestamp/filter controls.
- **Important symbols/config:** same option shape as container logs; uses `timestamp.GetTimestamp`.
- **Integration role:** Swarm-level log consumption.
- **Risks/study notes:** TODO notes missing detailed stream-format documentation.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/service_remove.go`
- **Purpose:** Removes service by ID.
- **Important symbols:** DELETE `/services/{id}`.
- **Integration role:** Service lifecycle teardown.
- **Risks/study notes:** Placeholder option/result types only.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/service_update.go`
- **Purpose:** Updates service with version check, optional rollback and registry-auth source behavior.
- **Important symbols/config:** `ServiceUpdateOptions` (`RegistryAuthFrom`, `Rollback`, `QueryRegistry`), digest/platform resolution helpers reused from create.
- **Dependencies/integration:** Posts spec to `/services/{id}/update`, aggregates daemon + local warnings.
- **Risks/study notes:** Rollback mode ignores provided spec server-side; query-registry failures become warnings.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/swarm_get_unlock_key.go`
- **Purpose:** Retrieves manager unlock key.
- **Important symbols:** `SwarmGetUnlockKeyResult.Key`.
- **Integration role:** Swarm security/operations.
- **Risks/study notes:** Sensitive secret material; callers should handle carefully.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/swarm_init.go`
- **Purpose:** Initializes new swarm cluster.
- **Important symbols/config:** `SwarmInitOptions` (addresses, pool, autolock, availability), decodes NodeID string.
- **Integration role:** Cluster bootstrap endpoint.
- **Risks/study notes:** Misconfigured listen/advertise/data-path values can produce broken cluster topology.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/swarm_inspect.go`
- **Purpose:** Inspects swarm object.
- **Important symbols:** `SwarmInspectResult.Swarm`.
- **Integration role:** Cluster state retrieval.
- **Risks/study notes:** Basic decode wrapper.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/swarm_join.go`
- **Purpose:** Joins node to existing swarm.
- **Important symbols/config:** join token, remote addrs, availability.
- **Integration role:** Cluster membership endpoint.
- **Risks/study notes:** Token secrecy and remote address correctness are critical.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/swarm_leave.go`
- **Purpose:** Leaves swarm with optional force.
- **Important symbols:** query `force`.
- **Integration role:** Membership exit flow.
- **Risks/study notes:** Force leave can strand cluster resources/tasks.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/swarm_unlock.go`
- **Purpose:** Unlocks autolocked swarm using key.
- **Important symbols:** `SwarmUnlockOptions.Key`, `swarm.UnlockRequest`.
- **Integration role:** Post-restart recovery/security flow.
- **Risks/study notes:** Key mishandling compromises cluster security.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/swarm_update.go`
- **Purpose:** Updates swarm spec and rotates tokens/manager unlock key flags.
- **Important symbols/config:** `rotateWorkerToken`, `rotateManagerToken`, `rotateManagerUnlockKey`.
- **Integration role:** Cluster reconfiguration/security rotation endpoint.
- **Risks/study notes:** Rotations can invalidate existing join credentials.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/system_disk_usage.go`
- **Purpose:** Fetches and normalizes system disk usage across containers/images/volumes/build cache.
- **Important symbols/config:** `DiskUsageOptions`, rich `DiskUsageResult` sub-structs, legacy conversion path for API `<1.52`.
- **Dependencies/integration:** `system.DiskUsage` new schema + legacy ad-hoc fields.
- **Risks/study notes:** Version-conditional parsing is a compatibility hotspot; reclaimable calculations differ by object semantics.

### `sources/virtualization-containers/moby/vendor/github.com/moby/moby/client/system_events.go`
- **Purpose:** Streams daemon events asynchronously via channels.
- **Important symbols/config:** `EventsListOptions`, `EventsResult{Messages,Err}`, content negotiation headers, timestamp parsing.
- **Dependencies/integration:** `internal.NewJSONStreamDecoder` with content-type aware decoding.
- **Risks/study notes:** Caller must cancel context to stop stream; startup synchronization via `started` channel avoids race on immediate errors.

