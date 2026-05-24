# Research: sources/virtualization-containers/podman/pkg/api/server/register_distribution.go

Source group: `group-034671-09f3be9c4f86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/api/server/doc.go`
- **Purpose:** Package-level API contract + swagger metadata for Podman REST service (compat + libpod).
- **Important symbols/config:** Build tag `!remote`; `swagger:meta`; documented defaults (`Schemes`, `Version`, `Produces/Consumes`), service socket examples, versioned URL style (`/v6.0.0/...`).
- **Dependencies:** `go-swagger` generation expectations are described (including `omitempty` and complex-type/null caveats).
- **Integration role:** Entry doc for generated API docs and client expectations.
- **Risks:** Doc/version drift (`Version: 5.0.0` in comments vs runtime API evolution); consumers may misread omitted fields/null placeholders.
- **Study notes:** Treat this as documentation source-of-truth for API shape, not runtime behavior.

### `sources/virtualization-containers/podman/pkg/api/server/handler_api.go`
- **Purpose:** Common wrapper for handlers; sets API headers/CORS and optional buffered streaming writer.
- **Important symbols/config:** `APIHandler`, `StreamBufferedAPIHandler`, `apiWrapper`, `VersionedPath`, `BufferedResponseWriter` (`8192` buffer, supports `Hijack`/`Flush`).
- **Dependencies:** `version.APIVersion`, `logrus`, `net/http`, runtime OS for `Server` header.
- **Integration role:** Core middleware-like entry for nearly all registered endpoints.
- **Risks:** `ParseForm` errors only logged; buffered streaming can delay data until flush; wrapper assumes downstream handles status/body correctness.
- **Study notes:** Critical for response headers (`API-Version`, `Libpod-API-Version`, CORS) and streaming compatibility behavior.

### `sources/virtualization-containers/podman/pkg/api/server/handler_logging.go`
- **Purpose:** Request/response payload trace logging middleware.
- **Important symbols/config:** `apiLogger` (trace-level text formatter), `loggingHandler()`, `responseWriter.Write()` logs response body.
- **Dependencies:** `mux` middleware model, `io.TeeReader` for request body duplication, `logrus`.
- **Integration role:** Deep observability for API traffic with `X-Reference-Id` correlation.
- **Risks:** Logging body content can expose secrets and inflate logs; trace-level overhead on large streams.
- **Study notes:** Useful in debugging sessions; should be carefully controlled by log level/policy.

### `sources/virtualization-containers/podman/pkg/api/server/handler_panic.go`
- **Purpose:** Panic recovery middleware with stack trace logging.
- **Important symbols/config:** `panicHandler()`, `defer recover()`, 1 MiB stack buffer, `utils.InternalServerError`.
- **Dependencies:** `runtime.Stack`, `logrus`, `utils` error responder.
- **Integration role:** Last-resort safety to prevent handler panic from silently disappearing.
- **Risks:** If response already started, error response may be partial/invalid; logs may include sensitive state.
- **Study notes:** Key for production hardening and postmortem debugging.

### `sources/virtualization-containers/podman/pkg/api/server/handler_rid.go`
- **Purpose:** Correlation ID injection plus Apache-style access logging wrapper.
- **Important symbols/config:** `referenceIDHandler()`, `X-Reference-Id`, UUID fallback or `%p` connection pointer from `types.ConnKey`.
- **Dependencies:** `gorilla/handlers` combined logging, `uuid`, `logrus`, API `types.ConnKey`.
- **Integration role:** Standardizes per-request tracing across middleware/handlers/logs.
- **Risks:** Pointer-derived IDs may be less stable/readable; header trust from client input can permit spoofed IDs.
- **Study notes:** Important for correlating request, response, and trace logs end-to-end.

### `sources/virtualization-containers/podman/pkg/api/server/register_archive.go`
- **Purpose:** Registers archive copy/extract endpoints for containers (compat + libpod).
- **Important symbols/config:** `registerArchiveHandlers`; routes for `/containers/{name}/archive` and `/libpod/containers/{name}/archive`; supports `GET/PUT/HEAD`.
- **Dependencies:** `compat.Archive`, `mux`, `http`.
- **Integration role:** File transfer API surface into/out of container filesystems.
- **Risks:** Path/query semantics and tar extraction safety depend entirely on downstream handler validation.
- **Study notes:** Includes non-versioned compat routes for Docker clients.

### `sources/virtualization-containers/podman/pkg/api/server/register_artifacts.go`
- **Purpose:** Registers OCI artifact lifecycle endpoints (inspect/list/pull/remove/add/push/extract).
- **Important symbols/config:** `registerArtifactHandlers`; many `/libpod/artifacts/...` routes using `{name:.*}` for flexible refs; batch remove endpoint.
- **Dependencies:** `libpod` artifact handlers.
- **Integration role:** Extends API beyond classic images/containers to OCI artifacts.
- **Risks:** `{name:.*}` route matching can be order-sensitive; auth/tls behavior relies on handler parsing of query/header fields.
- **Study notes:** Good map of newly added artifact API surface and parameter conventions.

### `sources/virtualization-containers/podman/pkg/api/server/register_auth.go`
- **Purpose:** Auth-check endpoint registration for compat API.
- **Important symbols/config:** `/auth` (versioned + non-versioned), `compat.Auth`.
- **Dependencies:** `compat` handler.
- **Integration role:** Docker-compatible auth probe path.
- **Risks:** Minimal in registration layer; semantics/security in handler.
- **Study notes:** Example of dual-path pattern maintained for Docker clients.

### `sources/virtualization-containers/podman/pkg/api/server/register_containers.go`
- **Purpose:** Largest container endpoint router for compat and libpod namespaces.
- **Important symbols/config:** `registerContainersHandlers`; broad CRUD + lifecycle + attach/logs/stats/top/wait/checkpoint/restore/changes/init/update; selective `StreamBufferedAPIHandler` use for stats/top.
- **Dependencies:** `compat` and `libpod` handlers, `mux/http`.
- **Integration role:** Central container control plane routing.
- **Risks:** Very large route table raises maintenance/drift risk; mixed compat/libpod behavior differences and deprecated paths require careful client handling.
- **Study notes:** Watch for duplicated semantics with different status codes/params across compat vs libpod.

### `sources/virtualization-containers/podman/pkg/api/server/register_distribution.go`
- **Purpose:** Registers Docker distribution inspect endpoint as unsupported.
- **Important symbols/config:** `/distribution/{name}/json` -> `compat.UnsupportedHandler` (versioned + unversioned).
- **Dependencies:** `compat.UnsupportedHandler`.
- **Integration role:** Explicitly signals unimplemented Docker API segment.
- **Risks:** Client feature detection must handle unsupported responses cleanly.
- **Study notes:** Placeholder/compat guard rather than functional implementation.

### `sources/virtualization-containers/podman/pkg/api/server/register_events.go`
- **Purpose:** Registers event streaming endpoints.
- **Important symbols/config:** compat `/events` uses `StreamBufferedAPIHandler`; libpod `/libpod/events` uses normal `APIHandler`.
- **Dependencies:** `compat.GetEvents`.
- **Integration role:** System event feed for automation and monitoring.
- **Risks:** Streaming correctness depends on buffering/flush behavior and client parser expectations.
- **Study notes:** Notable difference in buffering strategy between compat and libpod routes.

### `sources/virtualization-containers/podman/pkg/api/server/register_exec.go`
- **Purpose:** Registers exec session endpoints (create/start/resize/inspect/remove) for compat and libpod.
- **Important symbols/config:** shared handlers (`compat.Exec*`); compat has non-versioned aliases; libpod remove endpoint uses POST `/libpod/exec/{id}/remove`.
- **Dependencies:** `compat` exec handlers.
- **Integration role:** In-container command execution API.
- **Risks:** Hijack/TTY behavior and session lifecycle complexity live in handlers; route semantics differ from Docker in some details.
- **Study notes:** Useful cross-check for interactive stream protocol expectations.

### `sources/virtualization-containers/podman/pkg/api/server/register_generate.go`
- **Purpose:** Registers generator endpoints (systemd unit files and kube YAML).
- **Important symbols/config:** `/libpod/generate/{name}/systemd`, `/libpod/generate/kube`.
- **Dependencies:** `libpod.GenerateSystemd`, `libpod.GenerateKube`.
- **Integration role:** Bridges runtime objects to deployment/service descriptors.
- **Risks:** Generated artifacts may depend on many query knobs; poor input validation would surface here via handlers.
- **Study notes:** Focus area for ops tooling that converts Podman state into reusable manifests.

### `sources/virtualization-containers/podman/pkg/api/server/register_healthcheck.go`
- **Purpose:** Registers on-demand container healthcheck execution endpoint.
- **Important symbols/config:** GET `/libpod/containers/{name:.*}/healthcheck`.
- **Dependencies:** `libpod.RunHealthCheck`.
- **Integration role:** Exposes healthcheck trigger/report in API.
- **Risks:** Runtime-state dependent responses (e.g., 409 when not running/no healthcheck) can surprise generic clients.
- **Study notes:** Straightforward single-route module.

### `sources/virtualization-containers/podman/pkg/api/server/register_images.go`
- **Purpose:** Comprehensive image API route registration (compat + libpod), including build/pull/push/load/import/export/tag/prune/search/history/inspect.
- **Important symbols/config:** Query-qualified split routes for `/images/create` (`fromImage` vs `fromSrc`), streaming build endpoints (`StreamBufferedAPIHandler` for compat `/build`), many `{name:.*}` routes, TODO note about missing params.
- **Dependencies:** heavy use of both `compat` and `libpod` handlers.
- **Integration role:** Full image lifecycle API surface, including newer local path build/load endpoints.
- **Risks:** Very high complexity and option volume; route ordering/query matching and compat/libpod behavior divergence are key regression areas.
- **Study notes:** Important to map which endpoints are pure compat wrappers vs libpod-native implementations.

### `sources/virtualization-containers/podman/pkg/api/server/register_info.go`
- **Purpose:** Registers system info endpoints.
- **Important symbols/config:** compat `/info` (with unversioned alias), libpod `/libpod/info`.
- **Dependencies:** `compat.GetInfo`, `libpod.GetInfo`.
- **Integration role:** Capability/config discovery baseline endpoint.
- **Risks:** Different response schemas between compat and libpod can confuse clients expecting one shape.
- **Study notes:** Standard discovery route set used early by clients.

### `sources/virtualization-containers/podman/pkg/api/server/register_kube.go`
- **Purpose:** Registers kube play/down/generate/apply API endpoints.
- **Important symbols/config:** Dual route forms (`/libpod/play/kube` and `/libpod/kube/play`), content-type-dependent behavior for play, cluster-apply endpoint.
- **Dependencies:** `libpod` kube handlers.
- **Integration role:** Kubernetes interoperability layer from Podman API.
- **Risks:** Tar/yaml parsing complexity and cluster credentials handling are security-sensitive in handlers.
- **Study notes:** Includes both local object generation and remote cluster apply workflows.

### `sources/virtualization-containers/podman/pkg/api/server/register_manifest.go`
- **Purpose:** Registers manifest list/index management endpoints with version-split behavior.
- **Important symbols/config:** `v3` vs `v4` subrouters (`PathPrefix` with version regex), deprecated v3 operations (`ManifestPushV3`, `ManifestAddV3`, etc.) and v4 replacements (`ManifestModify`, new push path form).
- **Dependencies:** `libpod` manifest handlers, `mux` subrouters.
- **Integration role:** Backward compatibility bridge across API major behavior changes.
- **Risks:** Version-regex routing correctness is critical; non-atomic multi-image modify noted explicitly.
- **Study notes:** Strong example of compatibility strategy encoded at router level.

### `sources/virtualization-containers/podman/pkg/api/server/register_monitor.go`
- **Purpose:** Registers unsupported monitor endpoint.
- **Important symbols/config:** `/monitor` versioned/unversioned -> `compat.UnsupportedHandler`.
- **Dependencies:** `compat.UnsupportedHandler`.
- **Integration role:** Explicit non-support marker for Docker parity.
- **Risks:** Client fallback logic required.
- **Study notes:** Minimal placeholder module.

### `sources/virtualization-containers/podman/pkg/api/server/register_networks.go`
- **Purpose:** Registers network CRUD/connectivity/prune endpoints for compat and libpod.
- **Important symbols/config:** `registerNetworkHandlers`; parallel endpoint families (`/networks...` and `/libpod/networks...`), plus `exists` and `update` libpod-specific routes.
- **Dependencies:** `compat` + `libpod` network handlers.
- **Integration role:** Networking control plane exposure through REST.
- **Risks:** Subtle schema/status differences between compat/libpod; connect/disconnect side effects on running containers.
- **Study notes:** Good place to compare Docker network semantics vs Podman-specific extensions.

### `sources/virtualization-containers/podman/pkg/api/server/register_ping.go`
- **Purpose:** Registers ping/liveness protocol endpoint(s).
- **Important symbols/config:** `/_ping` and `/libpod/_ping` with GET/HEAD, versioned + unversioned routing.
- **Dependencies:** `compat.Ping`.
- **Integration role:** Health check and capability header discovery (`API-Version`, `Libpod-API-Version`, etc.).
- **Risks:** Header consistency depends on wrapper and ping handler interplay.
- **Study notes:** One of the first endpoints most clients call.

### `sources/virtualization-containers/podman/pkg/api/server/register_plugins.go`
- **Purpose:** Registers unsupported plugins endpoint.
- **Important symbols/config:** `/plugins` versioned/unversioned to `compat.UnsupportedHandler`.
- **Dependencies:** `compat.UnsupportedHandler`.
- **Integration role:** Docker API surface compatibility signaling.
- **Risks:** None in router; clients must tolerate unsupported response.
- **Study notes:** Placeholder module.

### `sources/virtualization-containers/podman/pkg/api/server/register_pods.go`
- **Purpose:** Registers libpod pod lifecycle and introspection endpoints.
- **Important symbols/config:** list/create/prune/delete/inspect/exists/kill/pause/restart/start/stop/unpause/top/stats routes under `/libpod/pods`.
- **Dependencies:** `libpod` pod handlers.
- **Integration role:** Pod-level orchestration API (grouped container control).
- **Risks:** Stateful operations can return mixed success/conflict semantics; streaming stats/top complexity in handlers.
- **Study notes:** Pod endpoints are libpod-only (no docker compat equivalents here).

### `sources/virtualization-containers/podman/pkg/api/server/register_quadlets.go`
- **Purpose:** Registers Quadlet management endpoints (list/get/install/remove/exists).
- **Important symbols/config:** `/libpod/quadlets` APIs include tar/multipart install and batch/single delete with `reload-systemd`.
- **Dependencies:** `libpod` quadlet handlers.
- **Integration role:** API management of systemd-quadlet application definitions.
- **Risks:** File upload/install and systemd reload operations are privileged/safety-critical in handlers.
- **Study notes:** Newer operational feature set; important for declarative service deployment workflows.

### `sources/virtualization-containers/podman/pkg/api/server/register_secrets.go`
- **Purpose:** Registers secret management endpoints for both libpod and Docker-compat paths.
- **Important symbols/config:** libpod `/libpod/secrets/...` plus compat `/secrets...`; create/list/inspect/exists/delete/update operations.
- **Dependencies:** mixed `libpod` and `compat` secret handlers.
- **Integration role:** Secret lifecycle APIs supporting Swarm-like compat and Podman-native behavior.
- **Risks:** Secret material exposure risk (`showsecret` option); compat and libpod schema differences.
- **Study notes:** Confirm request/response differences before writing shared client code.

### `sources/virtualization-containers/podman/pkg/api/server/register_swagger.go`
- **Purpose:** Registers endpoint serving swagger spec document.
- **Important symbols/config:** GET `/libpod/swagger`; comment clarifies “spec only, no UI”.
- **Dependencies:** `libpod.ServeSwagger`.
- **Integration role:** Machine-readable API contract distribution.
- **Risks:** Spec freshness must track route/handler evolution.
- **Study notes:** Useful for client generation and compatibility audits.

### `sources/virtualization-containers/podman/pkg/api/server/register_swarm.go`
- **Purpose:** Routes Swarm-related paths to explicit “unsupported” responder.
- **Important symbols/config:** `noSwarm` handler; `PathPrefix` for configs/nodes/secrets/services/swarm/tasks (versioned and unversioned); returns `503`.
- **Dependencies:** `logrus`, `utils.Error`.
- **Integration role:** Clear negative capability signal for unsupported Docker Swarm APIs.
- **Risks:** Potential overlap with non-swarm paths if prefixes are broadened in future.
- **Study notes:** Intentional `503 ServiceUnavailable` allows clients to fallback rather than treat as server crash.

