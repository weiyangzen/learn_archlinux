# Research: sources/virtualization-containers/podman/pkg/api/handlers/libpod/containers_create.go

Source group: `group-034666-05dfcf7bcc9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/artifacts.go`
- Purpose: HTTP handlers for artifact lifecycle (`inspect`, `list`, `pull`, `rm`, `add`, `push`, `extract`) in non-remote Linux/FreeBSD builds.
- Important symbols/configuration: `artifactAddRequestQuery`, `addArtifactHelper`, query flags like `tlsVerify`, `retry`, `retryDelay`, `append`, `replace`, `annotations`.
- Dependencies: `abi.ImageEngine`, `auth.GetCredentials`, `localapi.ValidatePathForLocalAPI`, `domain_utils.ParseAnnotations`, `errcode.ErrorCoder`, `layout.ImageNotFoundError`.
- Integration role: Adapts API inputs to `entities.Artifact*Options`, normalizes auth/TLS semantics, maps domain errors to HTTP responses.
- Risks: `panic` paths on unexpected `OptionalBool`; mixed query key casing (`retryDelay` vs `retrydelay` across handlers) can confuse clients; local-file upload endpoint relies on server-side filesystem access and path validation.
- Study notes: Compare artifact pull/push error mapping with image pull/push behavior for consistency and confirm OpenAPI query names.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/containers.go`
- Purpose: Core container endpoints (exists/list/inspect/wait/mount/unmount/checkpoint/restore/init/update).
- Important symbols/configuration: `UInt64OrMinusOne`, `WirePOSIXRlimit`, `updateEntitiesWire`, `parseRLimits`, `restartPolicy`/`restartRetries` validation.
- Dependencies: `abi.ContainerEngine`, `runtime.LookupContainer`, `compat.SaveFromBody`, `specgenutil.UpdateMajorAndMinorNumbers`, OCI `specs.POSIXRlimit`.
- Integration role: Bridges API query/body formats to domain operations; preserves backward compatibility (`last` alias, v4 inspect payload compatibility).
- Risks: Numeric conversion paths for limits are subtle (`-1` mapped to `^uint64(0)`); several parse failures return `500` where client input errors might be expected; checkpoint/restore temp-file flow depends on robust cleanup.
- Study notes: Review API contract for error codes on malformed query/filter inputs and verify update semantics when both body/resource and query restart options are set.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/containers_create.go`
- Purpose: Container creation handler using `SpecGenerator`.
- Important symbols/configuration: `specGeneratorWire` workaround for `r_limits` negative values, defaulting from runtime config (`NoHosts`, `Privileged`, health log defaults), `sg.Passwd` default true.
- Dependencies: `generate.CompleteSpec`, `generate.MakeContainer`, `generate.ExecuteCreate`, `specgenutil.LimitToSwap`, `storage.ErrImageUnknown`.
- Integration role: Converts API JSON to fully-resolved spec, applies defaults/fixes, then executes create pipeline.
- Risks: Memory swap conversion uses `strconv.Itoa(int(*Swap))` (possible narrowing concerns on large values); many failures mapped to `500` unless explicit image-not-found.
- Study notes: Trace `CompleteSpec` defaulting interactions with server config for remote clients.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/containers_stats.go`
- Purpose: Streaming/non-streaming container stats endpoint.
- Important symbols/configuration: query defaults `Stream=true`, `Interval=5`, `All=false`; first-message gating before writing response headers.
- Dependencies: `abi.ContainerEngine.ContainerStats`, `json.Encoder`, `http.Flusher`, `logrus`.
- Integration role: Streams stats channel output directly over JSON, stopping naturally on channel close/disconnect.
- Risks: If first stat carries error, response returns container-not-found with empty name; long-lived streams depend on client consumption and flush behavior.
- Study notes: Compare with pod stats endpoint for consistency in stream framing.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/generate.go`
- Purpose: Handlers for `generate systemd` and `generate kube`.
- Important symbols/configuration: systemd defaults (`StopTimeout` from `containers.conf`, prefix/separator defaults), kube default `Replicas=1`, fallback `KubeGenerateType` from config.
- Dependencies: `config.Default`, `abi.ContainerEngine.GenerateSystemd/GenerateKube`.
- Integration role: Converts query options to generation options and returns generated units/YAML stream.
- Risks: `GenerateKube` comment notes content-type mismatch (`application/x-tar` vs YAML media type).
- Study notes: Verify API clients’ expectations around returned MIME type and streaming reader handling.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/healthcheck.go`
- Purpose: Trigger and report container healthcheck status.
- Important symbols/configuration: maps `define.HealthCheck*` statuses to HTTP (`404`, `409`, `500`).
- Dependencies: `runtime.HealthCheck`, `define.HealthCheckResults`.
- Integration role: Thin status translation layer from runtime healthcheck to API response.
- Risks: Conflict statuses for “not defined” and “stopped” are same (`409`), which may limit client differentiation unless body inspected.
- Study notes: Confirm swagger/docs explicitly document these status mappings.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/images.go`
- Purpose: Broad image management handlers (exists/tree/inspect/prune/export/load/import/commit/untag/remove/scp/resolve).
- Important symbols/configuration: temp-file/dir export paths, `define` format constants, commit streaming via `channel.Writer`, remove exit-code-to-HTTP mapping.
- Dependencies: `abi.ImageEngine`, `runtime.LibimageRuntime`, `buildah`, `manifest`, `shortnames`, `localapi.ValidatePathForLocalAPI`, archive/chroot tar helpers.
- Integration role: Main API surface for image storage and registry workflows with backward-compatible behavior.
- Risks: Large handler surface increases inconsistency risk in status codes and query names; multiple temp artifact paths demand careful cleanup; streamed commit uses goroutine/context coordination that can hide errors after headers are sent.
- Study notes: Map each endpoint to domain-engine method for traceability; audit query schema names for casing consistency.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/images_pull.go`
- Purpose: Pull images with quiet, compat, or progressive streaming modes.
- Important symbols/configuration: `maximalStreamingDelay` (5s), mutually-exclusive flags (`compatMode`, `pullProgress`, `quiet`), registry-only reference check.
- Dependencies: `libimage.PullOptions`, `auth`, `config.ParsePullPolicy`, `channel.Writer`, progress channel (`types.ProgressProperties`).
- Integration role: Handles pull auth/policy/retry options and multiplexes progress/log/final status into API reports.
- Risks: Dual streaming channels and delayed-header logic are complex; once streaming starts, precise HTTP error codes are no longer possible; behavior differs by mode.
- Study notes: Validate client UX around delayed first output and mixed `Stream`/`Progress` report semantics.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/images_push.go`
- Purpose: Image push endpoint with quiet and streamed output modes.
- Important symbols/configuration: defaults `TLSVerify=true`, `Quiet=true` for backward compatibility; auto-enables `ForceCompressionFormat` when `compressionFormat` set without explicit force flag.
- Dependencies: `abi.ImageEngine.Push`, `auth`, `channel.Writer`, storage-reference parsing and registry-reference validation helpers.
- Integration role: Normalizes query/auth settings and emits push logs + final digest/error.
- Risks: Uses path-suffix trimming (`/push`) to derive source name; quiet default may surprise clients expecting progress.
- Study notes: Cross-check with manifest push endpoint for consistent option naming/behavior.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/info.go`
- Purpose: Return daemon/system info.
- Important symbols/configuration: none beyond `containerEngine.Info`.
- Dependencies: `abi.ContainerEngine`.
- Integration role: Minimal passthrough endpoint for aggregated runtime info.
- Risks: None obvious in handler; error surface entirely delegated to engine.
- Study notes: Useful anchor for compatibility checks across API versions.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/kube.go`
- Purpose: Kube workflows: play, play-down, generate alias, apply.
- Important symbols/configuration: `extractPlayReader` content-type handling (text/yaml/json/tar), `PlayKubeOptions` flags (`build`, `start`, `tlsVerify`, networking/logging/auth options).
- Dependencies: `chrootarchive.Untar`, `auth`, `abi.ContainerEngine.PlayKube/PlayKubeDown/KubeApply`, `net.ParseIP`, `net.ParseMAC`.
- Integration role: Ingests YAML or tar bundle plus options, prepares context directory, and dispatches to engine.
- Risks: `extractPlayReader` reads full payload into memory; strict tar expectation (`play.yaml` at root); any content-type mismatch yields hard failure.
- Study notes: Review body-size safeguards and tar extraction safety assumptions.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/kube_test.go`
- Purpose: Unit tests for `extractPlayReader` basic content-type behavior.
- Important symbols/configuration: verifies no-content-type passthrough, supported text-ish MIME types, and unsupported MIME error string.
- Dependencies: `testing`, `testify/assert`.
- Integration role: Guards parsing behavior in kube play ingestion path.
- Risks: No test coverage for tar extraction branch (`application/x-tar`) or malformed tar.
- Study notes: Add tests for tar with/without `play.yaml` and large payload handling.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/manifests.go`
- Purpose: Manifest list lifecycle (create/exists/inspect/add/remove/push/modify/delete), including legacy v3-compatible handlers.
- Important symbols/configuration: `ManifestModify` supports JSON or multipart (first part JSON + artifact files), operation switch (`update/remove/annotate`), annotation normalization from legacy fields.
- Dependencies: `abi.ImageEngine`, `runtime.LibimageRuntime.LookupManifestList`, `auth`, `channel.Writer`, `domainUtils.ParseAnnotations`, `reference.ParseNormalizedNamed`.
- Integration role: Central orchestrator for manifest metadata/images/artifacts and registry push flows with backward compatibility.
- Risks: Multipart artifact extraction is concurrent and filesystem-heavy; partial-success conflict semantics (`409`) require careful client handling; many code paths with mixed error classes.
- Study notes: Trace lifecycle of uploaded artifact files under graph root and validate cleanup/persistence expectations.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/networks.go`
- Purpose: Network CRUD/connect/exists/prune endpoints.
- Important symbols/configuration: version gating (`>=4.0.0`) on many endpoints; query options `force`, `ignoreIfExists`, filters.
- Dependencies: `abi.ContainerEngine` network methods, `types.Network`, `util.PrepareFilters`, runtime `ConnectContainerToNetwork`.
- Integration role: Maps API requests to network engine operations and standardizes not-found/conflict behavior.
- Risks: `RemoveNetwork` assumes `reports[0]` exists; inspect path handles `errs` separately from `err`, making behavior dependent on engine contract shape.
- Study notes: Confirm report slice non-empty guarantees from `NetworkRm`.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/play.go`
- Purpose: Backward-compatible alias handlers for kube play/down.
- Important symbols/configuration: `PlayKube` and `PlayKubeDown` just delegate.
- Dependencies: `kube.go` handlers.
- Integration role: Route compatibility shim.
- Risks: None in this file; behavior entirely inherited.
- Study notes: Keep alias coverage in routing tests if endpoints are versioned differently.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/pods.go`
- Purpose: Pod lifecycle and utility endpoints (create/list/inspect/start/stop/restart/delete/pause/unpause/top/kill/stats/prune/exists).
- Important symbols/configuration: pod create specgen-to-infra transformation, timeout handling, streaming `PodTop`/`PodStats`, partial-failure handling via per-container error aggregation.
- Dependencies: runtime pod APIs, `abi.ContainerEngine.PodPs/PodStats`, `specgenutil.FillOutSpecGen`, `generate.MakePod`, `util.ParseSignal`.
- Integration role: Full pod control surface, blending direct runtime calls with engine calls.
- Risks: Extensive state-conditional behavior may produce varied status codes; streaming loops (`top`, `stats`) rely on client disconnect and timing; mixed partial-failure semantics (`200` vs `409`) require careful clients.
- Study notes: Build a matrix of pod state transitions vs response code for start/stop/kill/restart.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/quadlets.go`
- Purpose: Quadlet management (list/print/exists/install/remove single/remove batch).
- Important symbols/configuration: content-type validation for install (multipart vs tar), single-quadlet-per-request validation, options `replace`, `reload-systemd`, `force`, `ignore`.
- Dependencies: `abi.ContainerEngine` quadlet methods, `quadlet.IsExtSupported`, `chrootarchive.Untar`, multipart processing helpers.
- Integration role: API façade over quadlet file ingest and systemd-integrated install/remove operations.
- Risks: Multipart helper defers `part.Close()`/`file.Close()` in loop (resource accumulation until function return); filename handling may allow nested paths depending on multipart names; error classification for “no such” relies on string match.
- Study notes: Review path sanitization and bounded-resource handling for large multipart uploads.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/secrets.go`
- Purpose: Secret create and existence endpoints.
- Important symbols/configuration: query-to-options mapping (`driver`, `driveropts`, `labels`, `replace`, `ignore`).
- Dependencies: `abi.ContainerEngine.SecretCreate/SecretExists`, `secrets.ErrNoSuchSecret`.
- Integration role: Minimal bridge for secret storage backend via container engine.
- Risks: Handler mostly returns `500` on create failures without granular mapping.
- Study notes: Check whether secret creation should validate required fields before engine call.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/swagger_spec.go`
- Purpose: Serve swagger YAML from default or `PODMAN_SWAGGER_SPEC` env path.
- Important symbols/configuration: `DefaultPodmanSwaggerSpec`, content type `text/yaml`.
- Dependencies: `fileutils.Exists`, `http.ServeFile`, `os.LookupEnv`.
- Integration role: Documentation endpoint for API schema delivery.
- Risks: Missing file currently treated as internal server error (not `404`), which may be intentional but can mislead clients.
- Study notes: Confirm desired status semantics for absent spec path in packaging scenarios.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/system.go`
- Purpose: System-level maintenance endpoints (`prune`, `df`, `check`).
- Important symbols/configuration: prune flags (`all`, `volumes`, `external`, `build`) and check option `unreferenced_layer_max_age` parsed as duration.
- Dependencies: `abi.ContainerEngine.SystemPrune/SystemDf/SystemCheck`, `util.PrepareFilters`.
- Integration role: Exposes global cleanup/diagnostic operations through unified option structs.
- Risks: Invalid filter/parse handling maps to `400` (good), but deeper engine failures all map `500`.
- Study notes: Verify compatibility between CLI/system commands and API option names.

## `sources/virtualization-containers/podman/pkg/api/handlers/libpod/volumes.go`
- Purpose: Volume lifecycle endpoints (create/inspect/list/prune/remove/exists/export/import).
- Important symbols/configuration: label merge (`Label` + `Labels`), parsed `Options` via `parse.VolumeOptions`, prune filter normalization, remove `force`/`timeout`.
- Dependencies: runtime volume APIs, `abi.ContainerEngine.VolumeList/VolumeExists`, `filters.GeneratePruneVolumeFilters`, `util.NormalizeVolumePruneFilters`.
- Integration role: Converts API payload to libpod volume create/remove/filter primitives and report formats.
- Risks: Some query parse errors return `500` instead of `400`; import/export rely on tar stream correctness with limited pre-validation.
- Study notes: Audit status-code consistency for client input errors and check prune filter parity with CLI behavior.

