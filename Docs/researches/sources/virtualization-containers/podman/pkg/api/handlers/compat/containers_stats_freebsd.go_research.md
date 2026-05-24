# Research: sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_stats_freebsd.go

Source group: `group-034664-a4ccefc596da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/auth.go`
- **Purpose:** Docker-compat `/auth` login endpoint; validates registry credentials without persisting them.
- **Key symbols/config:** `Auth()`, `registry.AuthConfig`, `auth.LoginOptions{NoWriteBack:true}`, localhost-only TLS skip toggle via `DockerInsecureSkipTLSVerify`.
- **Dependencies/integration:** Uses request-scoped `*libpod.Runtime` (`api.RuntimeKey`), `common/pkg/auth`, and compat response helpers in `utils`.
- **Risks/study notes:** Failed auth is returned as `500` with embedded `401 Unauthorized` text (Docker-compat choice, but semantically surprising). Localhost TLS bypass is prefix-based and intentionally test-oriented.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/changes.go`
- **Purpose:** Docker-compat container/image filesystem diff endpoint.
- **Key symbols/config:** `Changes()`, query `parent`, `diffType` mapped to `define.DiffAll|DiffContainer|DiffImage`.
- **Dependencies/integration:** Calls `runtime.GetDiff(parent, id, diffType)` and returns JSON array from libpod.
- **Risks/study notes:** Strict `diffType` validation; unknown values fail fast with `400`.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers.go`
- **Purpose:** Core Docker-compat container lifecycle/list/inspect/update adapters plus Podman→Docker shape conversion.
- **Key symbols/config:** Handlers like `RemoveContainer`, `ListContainers`, `KillContainer`, `RenameContainer`, `UpdateContainer`; converters `LibpodToContainer`, `LibpodToContainerJSON`; helper `formatCapabilities`.
- **Dependencies/integration:** Mixes direct `libpod` calls with `abi.ContainerEngine` to reuse domain logic; version gates via `apiutil` (e.g., health in API `>=1.52`); uses moby types for wire compatibility.
- **Risks/study notes:** Many Docker-behavior shims (state mapping, paused/running semantics, log/config normalization). JSON marshal/unmarshal bridges are convenient but brittle/perf-heavy. There are known TODO/FIXME spots (e.g., host config field visibility, annotations).

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_archive.go`
- **Purpose:** Docker-compat archive copy API (`GET/HEAD/PUT` on container paths).
- **Key symbols/config:** `Archive()`, `handleHeadAndGet()`, `handlePut()`, header `X-Docker-Container-Path-Stat`.
- **Dependencies/integration:** Uses `abi.ContainerEngine` copy/stat methods and `pkg/copy` metadata encoding.
- **Risks/study notes:** Error classification includes string matching (`"copier: put: error creating file"`) for compatibility; stat header may be emitted even when a symlink resolution error exists.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_attach.go`
- **Purpose:** Docker-style attach (stream/logs/stdin/stdout/stderr, optional detach keys).
- **Key symbols/config:** `AttachContainer()`, `libpod.HTTPAttachStreams`, hijack flow via `hijackChan`, idle tracker close on upgraded connection.
- **Dependencies/integration:** `ctr.HTTPAttach(...)` performs protocol/hijack handling.
- **Risks/study notes:** After hijack, HTTP status-based error reporting is impossible; failures are only logged. Validation enforces at least one stream and one of `Stream|Logs`.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_create.go`
- **Purpose:** Docker create-container endpoint translated into Podman specgen/ABI create flow.
- **Key symbols/config:** `CreateContainer()`, heavy translator `cliOpts(...)`, `addField(...)`.
- **Dependencies/integration:** Uses `libimage` lookup, `specgenutil.FillOutSpecGen`, `abi.ContainerEngine.ContainerCreate`, network parsing via `specgen.ParseNetworkFlag`.
- **Risks/study notes:** Very dense compatibility logic (network mode defaults, endpoint config semantics, volume duplication suppression, rootless memory-swappiness rules). Potential edge fragility around map-iteration order (MAC placement comment explicitly notes nondeterminism).

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_export.go`
- **Purpose:** Export container filesystem as tar.
- **Key symbols/config:** `ExportContainer()`, `con.Export(w)`, content type `application/x-tar`.
- **Dependencies/integration:** Direct `libpod` container lookup/export.
- **Risks/study notes:** Minimal wrapper; response code relies on first write unless error path triggers explicit error writer.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_logs.go`
- **Purpose:** Docker-compatible logs endpoint with follow/since/until/tail/timestamps and optional multiplexed headers.
- **Key symbols/config:** `LogsFromContainer()`, `logs.LogOptions`, 8-byte Docker stream header framing.
- **Dependencies/integration:** `runtime.Log(...)` async channel + waitgroup; uses `ctnr.Inspect(false)` to decide TTY header behavior.
- **Risks/study notes:** Stream-time filtering (`until`) also enforced in loop. Unknown device entries are logged and skipped. Header/body writes continue even after partial write errors (logged only).

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_pause.go`
- **Purpose:** Pause container endpoint.
- **Key symbols/config:** `PauseContainer()`, `con.Pause()`, always `204` on success.
- **Dependencies/integration:** Direct `libpod` lookup + pause.
- **Risks/study notes:** Comment indicates already-paused should not error for compat expectations.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_prune.go`
- **Purpose:** Prune unused containers with Docker/libpod response-shape differences.
- **Key symbols/config:** `PruneContainers()`, `PruneContainersHelper()`, filter generation via `GeneratePruneContainerFilterFuncs`.
- **Dependencies/integration:** Uses `runtime.PruneContainers` and aggregates results.
- **Risks/study notes:** Docker expects stop-on-first-error behavior; implementation concatenates multiple libpod errors and returns `500`.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_restart.go`
- **Purpose:** Restart endpoint with Docker/libpod timeout parameter mapping.
- **Key symbols/config:** `RestartContainer()`, query `t` vs `timeout`, `entities.RestartOptions`.
- **Dependencies/integration:** Delegates to `abi.ContainerEngine.ContainerRestart`.
- **Risks/study notes:** First report error drives final response; semantics depend on single-name use here.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_start.go`
- **Purpose:** Start container endpoint.
- **Key symbols/config:** `StartContainer()`, optional `detachKeys` (accepted but unsupported), `con.Start(ctx, true)`.
- **Dependencies/integration:** Direct container start via libpod.
- **Risks/study notes:** Returns `304 Not Modified` if already running (Docker-compatible behavior).

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_stats.go`
- **Purpose:** Stats streaming/snapshot endpoint with Docker/libpod JSON differences.
- **Key symbols/config:** `StatsContainer()`, `defaultStatsPeriod=5s`, query `stream` + `one-shot`.
- **Dependencies/integration:** Uses per-platform helpers `statsContainerJSON`/`getPreCPUStats`; runtime container stats + online CPUs.
- **Risks/study notes:** Uses `goto` loop and `time.Sleep`; long-lived request behavior depends on client cancel. `stream=true` with `one-shot=true` is explicitly rejected.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_stats_freebsd.go`
- **Purpose:** FreeBSD-specific stats JSON shaping.
- **Key symbols/config:** FreeBSD `getPreCPUStats`/`statsContainerJSON`; mostly CPU + IDs, empty memory stats.
- **Dependencies/integration:** Consumed by common `StatsContainer()` flow.
- **Risks/study notes:** Linux-only fields intentionally sparse/zeroed; consumers expecting rich cgroup metrics must handle absence.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_stats_linux.go`
- **Purpose:** Linux-specific stats composition from inspect + cgroup + system data.
- **Key symbols/config:** `statsContainerJSON`, `toBlkioStatEntry`, memory limit capping to host mem total.
- **Dependencies/integration:** Uses `common/pkg/cgroups`, `opencontainers/cgroups`, container inspect/cgroup path.
- **Risks/study notes:** Several marshal/unmarshal conversions for blkio entries; error logging is noisy but mostly non-fatal in helper conversion.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_stop.go`
- **Purpose:** Stop endpoint with Docker/libpod timeout semantics and stopped-container short-circuit.
- **Key symbols/config:** `StopContainer()`, `util.ConvertTimeout` for Docker `t=-1` handling.
- **Dependencies/integration:** State checked via direct container lookup, action via `abi.ContainerEngine.ContainerStop`.
- **Risks/study notes:** Returns `304` when already stopped/exited, matching Docker behavior.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_top.go`
- **Purpose:** Process listing endpoint, optionally streaming periodic snapshots.
- **Key symbols/config:** `TopContainer()`, query `ps_args`, `delay`, `stream`; old-client workaround for comma-separated args.
- **Dependencies/integration:** Calls `c.Top(args)` then maps text rows into Docker `ContainerTopOKBody`.
- **Risks/study notes:** Command field stitching assumes last column is command when token counts overflow titles.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/containers_unpause.go`
- **Purpose:** Unpause container endpoint.
- **Key symbols/config:** `UnpauseContainer()`, `con.Unpause()`.
- **Dependencies/integration:** Direct libpod call.
- **Risks/study notes:** Straight-through handler; no special conflict mapping.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/events.go`
- **Purpose:** Streams event feed for both compat and libpod endpoints.
- **Key symbols/config:** `GetEvents()`, `events.ReadOptions`, compat rewrites (`remove->delete`, `died->die`).
- **Dependencies/integration:** `runtime.Events(...)` emits `events.ReadResult` channel; JSON encoder flush loop.
- **Risks/study notes:** Version-gated field removal for API `>=1.52` (status/id/from blanking). Event read errors are logged and skipped rather than terminating stream.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/exec.go`
- **Purpose:** Exec session lifecycle: create, inspect, start/attach, remove.
- **Key symbols/config:** `ExecCreateHandler`, `ExecStartHandler`, etc.; `libpod.ExecConfig`; detach/hijack split; `ExitCommand` wiring.
- **Dependencies/integration:** Uses `runtime.GetExecSessionContainer`, `specgenutil.CreateExitCommandArgs`, idle tracker on hijacked connections.
- **Risks/study notes:** Environment parsing strictly requires `key=value`; non-running container yields `409` on start; paused-container path has explicit compat message.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/images.go`
- **Purpose:** Broad Docker image API surface: inspect/list/load/save/import/pull/commit/export.
- **Key symbols/config:** `mergeNameAndTagOrDigest`, `imageDataToImageInspect`, handlers `GetImage`, `GetImages`, `CreateImageFromImage`, etc.
- **Dependencies/integration:** Heavy use of `abi.ImageEngine`, `libimage`, auth helpers, version gates in response shaping.
- **Risks/study notes:** Extensive normalization to Docker Hub and legacy field compatibility (`VirtualSize`, `ContainerConfig`, `SharedSize`). Many temp-file workflows; failure handling must preserve cleanup.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/images_build.go`
- **Purpose:** Docker-compatible and local-API image build pipeline with rich query parsing and streamed build output.
- **Key symbols/config:** `BuildQuery`, `BuildContext`, `buildImage(...)`, `createBuildOptions(...)`, `executeBuild(...)`, context extractors.
- **Dependencies/integration:** Integrates buildah options, auth/system contexts, Docker/local path rules, additional build contexts (url/image/localpath), response sender stream protocol.
- **Risks/study notes:** Most complex compat path; high surface for parsing/compat drift. Security-sensitive path handling (local API path validation, secret relocation outside context). Multiple temporary artifacts and cleanup closure must run reliably.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/images_history.go`
- **Purpose:** Returns image layer history in Docker shape.
- **Key symbols/config:** `HistoryImage()`, ID prefixing (`sha256:` for compat).
- **Dependencies/integration:** `runtime.LibimageRuntime().LookupImage(...).History(ctx)`.
- **Risks/study notes:** Simple adapter; correctness depends on image normalization and libimage history fidelity.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/images_prune.go`
- **Purpose:** Prune images with Docker report format.
- **Key symbols/config:** `PruneImages()`, filter map flattening to `key=value`, `handlers.ImagesPruneReport`.
- **Dependencies/integration:** `abi.ImageEngine.Prune`.
- **Risks/study notes:** Like container prune, aggregates multiple errors into one `500` string for Docker-compat constraints.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/images_push.go`
- **Purpose:** Docker-compatible push with progress stream and final digest summary/aux payload.
- **Key symbols/config:** `PushImage()`, `entities.ImagePushOptions{Progress: chan ...}`, final `Aux` digest payload.
- **Dependencies/integration:** `abi.ImageEngine.Push`, auth extraction, version-gated legacy error field.
- **Risks/study notes:** Concurrent push goroutine + select loop; status code must be decided before streaming. Source image must be local storage reference by design.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/images_remove.go`
- **Purpose:** Remove image endpoint with Docker-like response objects.
- **Key symbols/config:** `RemoveImage()`, options include `DisableForceRemoveContainers: true`.
- **Dependencies/integration:** `abi.ImageEngine.Remove`.
- **Risks/study notes:** Maps storage/libpod errors to Docker-style 404/409. Response order is deleted then untagged entries.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/images_save.go`
- **Purpose:** Small helper to copy request body into temp file and close it.
- **Key symbols/config:** `SaveFromBody(f, r)`.
- **Dependencies/integration:** Used by image import/load handlers.
- **Risks/study notes:** Closes file internally; callers should not close again without checking.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/images_search.go`
- **Purpose:** Registry image search endpoint with optional auth/filter/tls/list-tags.
- **Key symbols/config:** `SearchImages()`, `entities.ImageSearchOptions`.
- **Dependencies/integration:** `abi.ImageEngine.Search`, auth helper handling.
- **Risks/study notes:** Docker-compat branch returns image-not-found when search result list is empty; filter conversion only uses first value per key.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/images_tag.go`
- **Purpose:** Tag image endpoint.
- **Key symbols/config:** `TagImage()`, requires `repo`, optional `tag` default `latest`, manifest-list-aware lookup.
- **Dependencies/integration:** `libimage.LookupImageOptions{ManifestList:true}`, `newImage.Tag(...)`.
- **Risks/study notes:** Query params read via `r.Form.Get`; handler assumes form parsing path managed by net/http.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/info.go`
- **Purpose:** Docker-style `/info` payload construction from podman runtime/system info.
- **Key symbols/config:** `GetInfo()`, helpers `getServiceConfig`, `getSecOpts`, `getDefaultAddressPools`, etc.
- **Dependencies/integration:** pulls from `runtime.Info()`, config, version, sysinfo, registries config.
- **Risks/study notes:** Some fields are placeholders or synthetic (`ID` as random UUID per call, empty commits, limited plugin details). Container state counting ignores per-container errors.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/networks.go`
- **Purpose:** Docker-compat network CRUD/connect/disconnect/prune/list/inspect.
- **Key symbols/config:** `normalizeNetworkName`, `convertLibpodNetworktoDockerNetwork`, handlers `CreateNetwork`, `Connect`, etc.
- **Dependencies/integration:** libnetwork types + `abi.ContainerEngine` + runtime direct connect/disconnect.
- **Risks/study notes:** Option compatibility is selective; unsupported options become warning strings or ignored. Endpoint conversion relies on first interface semantics when deriving container endpoint data.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/ping.go`
- **Purpose:** Health/capability ping endpoint with Docker-compatible headers.
- **Key symbols/config:** `Ping()`, sets `Builder-Version=1`, experimental true, `Libpod-Buildah-Version`.
- **Dependencies/integration:** Shared behavior expected across compat/libpod URL trees.
- **Risks/study notes:** Always `200`; body `"OK"` only for `GET` (not `HEAD`).

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/resize.go`
- **Purpose:** Resize TTY for container attach or exec session.
- **Key symbols/config:** `ResizeTTY()`, query `h`, `w`, `running`; path-based branch between `/containers/` and `/exec/`.
- **Dependencies/integration:** Uses `ctnr.AttachResize` / `ctnr.ExecResize` and exec-session container lookup.
- **Risks/study notes:** Status codes differ by mode (`200` container, `201` exec) for compat reasons; path substring dispatch is simple and assumes routing discipline.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/secrets.go`
- **Purpose:** Docker-compat secret list/inspect/create/remove (+ update unsupported).
- **Key symbols/config:** `ListSecrets`, `InspectSecret`, `CreateSecret`, `UpdateSecret`; compat adds synthetic `Version.Index=1`.
- **Dependencies/integration:** `abi.ContainerEngine` secret operations; filter parsing via `util.PrepareFilters`.
- **Risks/study notes:** `CreateSecret` ignores base64 decode error (`decoded, _ := ...`), so malformed payload may silently become empty/partial data.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/system.go`
- **Purpose:** `/system/df` adapter to Docker disk-usage payload (legacy and modern variants).
- **Key symbols/config:** `GetDiskUsage()`, version gate on `<1.52` legacy format and `<1.44` virtual size.
- **Dependencies/integration:** `abi.ContainerEngine.SystemDf` then maps containers/images/volumes.
- **Risks/study notes:** Many fields are minimally populated placeholders; image ID/tag mapping may not match all Docker expectations in edge cases.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/types.go`
- **Purpose:** Shared stats wire structs for compat endpoints.
- **Key symbols/config:** `CPUStats`, `Stats`, `StatsJSON`, `DockerStatsJSON` (difference is JSON tag `Id` vs `id`).
- **Dependencies/integration:** Used by container stats handlers and OS-specific converters.
- **Risks/study notes:** Struct layering is intentional for compatibility; changes here affect multiple endpoints’ wire contracts.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/unsupported.go`
- **Purpose:** Generic 404 for unsupported compat paths.
- **Key symbols/config:** `UnsupportedHandler()`, returns `errorhandling.ErrorModel{Message: ...}`.
- **Dependencies/integration:** Central fallback handler in routing.
- **Risks/study notes:** Logs unsupported path at info level; no method-specific behavior.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/version.go`
- **Purpose:** Docker-compat `/version` payload based on Podman/runtime component info.
- **Key symbols/config:** `VersionHandler()`, component list (Podman Engine, Conmon, OCI runtime), compat API version fields.
- **Dependencies/integration:** `define.GetVersion`, `runtime.Info`, `version.APIVersion` maps.
- **Risks/study notes:** Platform string composition is custom (`os/arch/distribution-version`); consumers may rely on exact formatting.

## `sources/virtualization-containers/podman/pkg/api/handlers/compat/volumes.go`
- **Purpose:** Docker-compatible volume CRUD/list/prune endpoints with filter and semantics translation.
- **Key symbols/config:** `ListVolumes`, `CreateVolume`, `RemoveVolume`, `PruneVolumes`; explicit Docker-vs-libpod `force` behavior note.
- **Dependencies/integration:** direct `libpod` volume APIs + filter generators + parse helpers.
- **Risks/study notes:** `RemoveVolume` intentionally diverges from libpod force semantics to match Docker expectations. Prune aggregates multiple errors into a single failure string.

