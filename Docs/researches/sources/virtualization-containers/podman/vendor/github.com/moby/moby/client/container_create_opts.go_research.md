# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_create_opts.go

Source group: `group-035353-76ae10e79a03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/LICENSE`
- **Purpose/role:** Apache-2.0 license text governing use, modification, redistribution, patent grant, and liability limits for this vendored client package.
- **Key points/risk/study notes:** Redistribution requires preserving notices and including license; patent-litigation termination clause applies; no runtime integration, but compliance is mandatory for downstream redistribution.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/README.md`
- **Purpose/role:** Entry doc for the Go Docker Engine API client; shows minimal `client.New(...).ContainerList(...)` usage.
- **Key points/risk/study notes:** Highlights env-based config and API negotiation behavior; useful onboarding reference but not normative vs code-level behavior.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/auth.go`
- **Purpose/role:** `staticAuth()` wraps a fixed encoded registry auth string into `registry.RequestAuthConfig`.
- **Dependencies/integration/risk:** Used by pull/push/auth-retry flows; no validation of auth payload, so caller must ensure proper base64-encoded header value.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/build_cancel.go`
- **Purpose/role:** Implements `Client.BuildCancel` via `POST /build/cancel?id=...`.
- **Integration/risk/study notes:** Minimal placeholder opts/result types; depends on common request plumbing; no client-side validation of build ID.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/build_prune.go`
- **Purpose/role:** Implements build cache pruning and decodes `build.CachePruneReport`.
- **Key symbols/config:** `BuildCachePruneOptions` includes size knobs and `Filters`; version-conditional query key (`keep-storage` vs `reserved-space`) via `versions`.
- **Risk/study notes:** API compatibility branch (`<=1.47`) is critical; int64→int conversion for query could be edge-prone on extreme values.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/checkpoint_create.go`
- **Purpose/role:** Creates container checkpoints with `POST /containers/{id}/checkpoints`.
- **Dependencies/integration/risk:** Uses `trimID` and `checkpoint.CreateRequest`; experimental daemon feature dependency means runtime errors if feature disabled.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/checkpoint_list.go`
- **Purpose/role:** Lists container checkpoints, optional external checkpoint dir.
- **Integration/risk/study notes:** Decodes `[]checkpoint.Summary`; path lacks explicit `trimID` normalization compared with sibling methods.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/checkpoint_remove.go`
- **Purpose/role:** Deletes named checkpoint for a container.
- **Integration/risk/study notes:** Optional `dir` query parameter; no explicit check for empty `CheckpointID` before path construction.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/client.go`
- **Purpose/role:** Core client construction, transport setup, API version negotiation, host parsing, dialer behavior, UA generation.
- **Key symbols/config:** `Client`, `MaxAPIVersion=1.54`, `MinAPIVersion=1.40`, `DummyHost`, `New`, `ParseHostURL`, `checkVersion`, `negotiateAPIVersion`.
- **Dependencies/integration/risk:** Integrates with sockets config, OpenTelemetry transport wrapping, optional response hooks; negotiation and scheme/proto handling are central cross-cutting behavior; fallback dial behavior differs for TLS vs non-TLS and OS protocols.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/client_interfaces.go`
- **Purpose/role:** Defines the top-level `APIClient` contract and sub-interfaces per domain (container/image/network/swarm/etc.).
- **Integration/risk/study notes:** Provides stable vs experimental surface (`CheckpointAPIClient`); essential for mocking/abstraction boundaries, and for tracking API surface additions.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/client_options.go`
- **Purpose/role:** Functional options system for client config (`FromEnv`, TLS, host/version overrides, tracing, hooks, timeout, headers).
- **Key symbols/config:** `clientConfig`, `Opt`, env-driven options, `WithHTTPClient` clone semantics, header canonicalization with duplicate detection.
- **Risk/study notes:** `WithTLSClientConfigFromEnv` replaces whole HTTP client/transport (documented FIXME); precedence nuances between env/manual API version fields should be watched.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/client_responsehook.go`
- **Purpose/role:** `responseHookTransport` wrapper that invokes configured hooks on successful round trips.
- **Integration/risk/study notes:** Hook order is preserved; hook misuse (reading/closing body) can break downstream consumers.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/client_unix.go`
- **Purpose/role:** Non-Windows defaults: `DefaultDockerHost=unix:///var/run/docker.sock`.
- **Integration/risk/study notes:** `dialPipeContext` returns `EAFNOSUPPORT`; keeps cross-platform call sites compile-safe.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/client_windows.go`
- **Purpose/role:** Windows defaults: named pipe host and pipe dial implementation.
- **Dependencies/risk:** Uses `go-winio`; Windows-only connection path semantics differ substantially from Unix socket behavior.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/config_create.go`
- **Purpose/role:** Creates swarm config objects and returns created ID.
- **Integration/risk/study notes:** Thin wrapper around `/configs/create`; decode errors are passed directly without enrichment.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/config_inspect.go`
- **Purpose/role:** Inspects config by ID and captures both typed and raw JSON.
- **Dependencies/risk:** Depends on `trimID` + shared `decodeWithRaw`; useful for consumers needing full forward-compatible payloads.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/config_list.go`
- **Purpose/role:** Lists swarm configs with `Filters`.
- **Integration/risk/study notes:** Query filter encoding uses shared `Filters.updateURLValues`; empty/invalid filters panic only if JSON marshal fails (unexpected).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/config_remove.go`
- **Purpose/role:** Removes config by ID.
- **Risk/study notes:** Placeholder opts/result preserve future API expandability; currently no optional behavior.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/config_update.go`
- **Purpose/role:** Updates config spec with optimistic version query parameter.
- **Integration/risk:** Requires correct `swarm.Version`; stale version yields daemon conflict errors.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_attach.go`
- **Purpose/role:** Hijacked attach connection to container IO streams/logs.
- **Key symbols/config:** `ContainerAttachOptions` controls stream/stdi/o/logs/detach keys; returns `HijackedResponse`.
- **Risk/study notes:** Caller must close hijacked connection and demux non-TTY output (stdcopy framing).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_commit.go`
- **Purpose/role:** Commits container filesystem to image with optional ref/tag and metadata.
- **Dependencies/integration:** Uses distribution/reference parsing and rejects digest targets; sends changes and pause flag.
- **Risk/study notes:** Reference normalization/tag extraction is strict; bad refs fail client-side before request.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_copy.go`
- **Purpose/role:** Implements stat/copy in/out archive operations for container filesystem paths.
- **Key symbols/config:** `ContainerStatPath`, `CopyToContainer`, `CopyFromContainer`, `getContainerPathStatFromHeader`.
- **Risk/study notes:** Requires TAR content for upload; path stat depends on base64 header decode (`X-Docker-Container-Path-Stat`), which is a frequent interoperability failure point.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_create.go`
- **Purpose/role:** Container creation request assembly and response decode.
- **Key symbols/config:** `ContainerCreateOptions` compatibility shortcut (`Image` vs `Config.Image`), platform formatting, capability normalization.
- **Risk/study notes:** Enforces image presence and mutual exclusivity; capability normalization is non-validating (normalizes/sorts/dedupes but does not check kernel support).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_create_opts.go`
- **Purpose/role:** Data model for container create input/output.
- **Integration/risk/study notes:** Keeps API surface stable; `Image` shortcut can conflict with `Config.Image` if caller misuses.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_diff.go`
- **Purpose/role:** Gets filesystem changes (`/containers/{id}/changes`).
- **Integration/risk/study notes:** Simple decode path; options currently unused but future-proofed.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_diff_opts.go`
- **Purpose/role:** Option/result structs for diff API.
- **Study notes:** Placeholder options indicate intentional API shape stability.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_exec.go`
- **Purpose/role:** Full exec lifecycle: create/start/attach/inspect/resize console sizing validation.
- **Key symbols/config:** `ExecCreateOptions`, `ExecStartOptions`, `ExecAttachOptions`, `ExecInspectResult`, `getConsoleSize`.
- **Risk/study notes:** Console size only valid with TTY (client-side enforced); attach uses hijack semantics and same multiplexing caveats as container attach.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_export.go`
- **Purpose/role:** Streams container export tarball as cancel-aware read closer.
- **Integration/risk/study notes:** Caller must consume/close stream; no extra metadata, pure archive stream endpoint wrapper.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_inspect.go`
- **Purpose/role:** Inspects container, optional size calculation, includes raw payload.
- **Risk/study notes:** Size flag can be expensive daemon-side; documentation typo references `ConfigInspect` but function is container inspect.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_kill.go`
- **Purpose/role:** Sends signal/kill request for container.
- **Integration/risk/study notes:** Signal string passed through without local validation.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_list.go`
- **Purpose/role:** Lists containers with filter/all/size/limit toggles.
- **Risk/study notes:** Deprecated fields (`Latest`, `Since`, `Before`) are intentionally non-functional compatibility baggage.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_logs.go`
- **Purpose/role:** Streams container logs with since/until/tail/follow/details options.
- **Dependencies/integration:** Uses timestamp parser helper and returns cancel-aware stream.
- **Risk/study notes:** Non-TTY stream is multiplexed; invalid timestamp strings fail client-side.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_pause.go`
- **Purpose/role:** Pauses container process.
- **Study notes:** No options yet; endpoint wrapper only.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_prune.go`
- **Purpose/role:** Prunes unused containers and returns reclaim report.
- **Risk/study notes:** Error message casing/formatting inconsistent with some peers (“Error retrieving disk usage”).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_remove.go`
- **Purpose/role:** Removes container with optional force/volume/link flags.
- **Risk/study notes:** Force behavior is daemon-side; client only maps flags to query.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_rename.go`
- **Purpose/role:** Renames container with pre-validation for blank/canonical `/`.
- **Risk/study notes:** Includes daemon-version compatibility validation workaround (pre-v29 name handling).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_resize.go`
- **Purpose/role:** Resizes TTY for container and exec.
- **Risk/study notes:** Uses `uint` client-side though API accepts uint32 (documented FIXME); potential overflow mismatch on unusual platforms.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_restart.go`
- **Purpose/role:** Restarts container with optional timeout and signal.
- **Integration/risk:** Timeout pointer semantics are important (`nil` default vs explicit 0/-1/positive).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_start.go`
- **Purpose/role:** Starts container, optionally from checkpoint.
- **Risk/study notes:** Checkpoint fields depend on daemon experimental restore support.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_stats.go`
- **Purpose/role:** Retrieves container stats stream or one-shot sample.
- **Key config:** `Stream` and `IncludePreviousSample` toggles map to `stream`/`one-shot` query behavior.
- **Risk/study notes:** Old daemon incompatibility with simultaneous stream/one-shot is explicitly handled.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_stop.go`
- **Purpose/role:** Graceful stop with optional signal/timeout control.
- **Risk/study notes:** Same pointer-timeout semantics as restart; misuse can cause immediate kill or indefinite wait.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_top.go`
- **Purpose/role:** Retrieves in-container process table view.
- **Risk/study notes:** `Arguments` joined as a single `ps_args` string; shell-like expectations depend on daemon parsing.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_unpause.go`
- **Purpose/role:** Resumes paused container.
- **Study notes:** Minimal endpoint wrapper with placeholder options/result.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_update.go`
- **Purpose/role:** Updates container resources and restart policy.
- **Risk/study notes:** Nil pointers preserve fields; partial updates rely on daemon merge semantics.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/container_wait.go`
- **Purpose/role:** Async wait API returning channels for result/error.
- **Key behavior:** Starts goroutine after request headers acknowledged; handles proxy/plaintext truncation by tee-buffering and syntax-error fallback.
- **Risk/study notes:** Caller must consume channels correctly to avoid goroutine/resource issues in higher-level code.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/distribution_inspect.go`
- **Purpose/role:** Calls registry-backed distribution inspect endpoint.
- **Integration/risk:** Optional auth header injection; empty `imageRef` mapped to client-side not-found error.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/envvars.go`
- **Purpose/role:** Central constants and security docs for supported env vars (`DOCKER_HOST`, `DOCKER_API_VERSION`, TLS vars).
- **Study notes:** Important operational/security guidance lives in comments; no runtime logic here.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/errors.go`
- **Purpose/role:** Error typing/classification: connection errors, not-found formatting, API-version gating helper, HTTP status mapping.
- **Integration/risk:** `requiresVersion` is widely used for feature flags; `httpErrorFromStatusCode` maps status to containerd errdefs for typed handling.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/filters.go`
- **Purpose/role:** Filter-map utility with add/clone/query encoding.
- **Risk/study notes:** `updateURLValues` panics on marshal failure (assumed impossible for builtin map types); callers should treat `Filters` as mutable maps.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/hijack.go`
- **Purpose/role:** Implements HTTP upgrade/hijack protocol for attach/exec and generic dial-hijack.
- **Key symbols/config:** `setupHijackConn`, `HijackedResponse`, `CloseWrite` behavior wrappers.
- **Risk/study notes:** Keepalive tuning for long-lived TCP streams; strict `101 Switching Protocols` required; caller responsibility for close semantics remains critical.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_build.go`
- **Purpose/role:** Sends build context tar + build options translation to query params.
- **Dependencies/integration:** Encodes `AuthConfigs` to `X-Registry-Config`; extensive option-to-query conversion with JSON-encoded subfields.
- **Risk/study notes:** Multi-platform build currently client-restricted to one platform; some legacy/experimental flags remain for compatibility.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_build_opts.go`
- **Purpose/role:** Full option model for image build and build result wrapper.
- **Risk/study notes:** Several fields have nuanced semantics (`BuildArgs` uses `*string`, `Outputs` BuildKit-only, `BuildID` for cancel correlation).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_history.go`
- **Purpose/role:** Retrieves image history with optional platform selection.
- **Integration/risk:** Platform requires API `>=1.48`; functional option prevents duplicate platform assignment.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_history_opts.go`
- **Purpose/role:** Functional option types and result wrapper for history API.
- **Study notes:** Minimal but establishes extensible options pattern used across image APIs.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_import.go`
- **Purpose/role:** Imports image from stream/source name with optional tagging/changes/platform.
- **Integration/risk:** Validates target ref; uses `/images/create` semantics and returns progress stream, requiring caller close/consume.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_import_opts.go`
- **Purpose/role:** Data structs for import source/options.
- **Risk/study notes:** `Tag` marked deprecated; `SourceName` must be `"-"` when streaming source reader.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_inspect.go`
- **Purpose/role:** Inspects image with optional manifests/platform and optional raw response capture.
- **Integration/risk:** Version-gated options (`manifests>=1.48`, `platform>=1.49`); full body copy+unmarshal allows raw retention but adds memory overhead for large payloads.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_inspect_opts.go`
- **Purpose/role:** Functional options for inspect (raw buffer, manifests, platform).
- **Study notes:** API option layering keeps backward compatibility while exposing new query toggles.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_list.go`
- **Purpose/role:** Lists images with filters/all/shared-size and optional manifests/identity.
- **Risk/study notes:** Manifest behavior is version-conditional; identity requires `>=1.54` and implicitly forces manifests query.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_list_opts.go`
- **Purpose/role:** Option/result structs for image list.
- **Study notes:** `Identity` is newer and dependent on daemon capability.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_load.go`
- **Purpose/role:** Loads image tar stream with optional quiet/platform selection.
- **Integration/risk:** Platform option gated to `>=1.48`; returns cancel-aware progress stream.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_load_opts.go`
- **Purpose/role:** Functional options for load API.
- **Risk/study notes:** `ImageLoadWithPlatforms` errors on repeated set; platform filtering only meaningful for multi-platform archives.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_prune.go`
- **Purpose/role:** Prunes images and decodes prune report.
- **Study notes:** Similar pattern to container/network prune; text errors are plain formatted.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_pull.go`
- **Purpose/role:** Pulls image, with optional auth retry callback; returns JSON message stream abstraction.
- **Key symbols/config:** `ImagePullResponse`, `tryImageCreate`, `getAPITagFromNamedRef`.
- **Risk/study notes:** Multi-platform currently restricted to one requested platform client-side; auth fallback executes only on unauthorized classification.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_pull_opts.go`
- **Purpose/role:** Pull options model (all tags, auth, privilege callback, platforms).
- **Study notes:** Platform comment implies multi-platform intent, but implementation currently limits to one.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_push.go`
- **Purpose/role:** Pushes image/tag with optional platform targeting and auth retry.
- **Integration/risk:** Rejects digest references; forces request body even when empty to preserve compatibility with older daemon auth parsing.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_push_opts.go`
- **Purpose/role:** Option model for push.
- **Risk/study notes:** `Platform` pushes single manifest variant when provided; requires daemon support (`>=1.46` in implementation).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_remove.go`
- **Purpose/role:** Deletes image(s) with force/prune-children/platform scoping.
- **Integration/risk:** Platform list encoded via `encodePlatforms`; behavior may vary across daemon versions for multi-platform references.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_remove_opts.go`
- **Purpose/role:** Remove options/result data model.
- **Study notes:** `PruneChildren` inversion maps to `noprune` query in implementation.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_save.go`
- **Purpose/role:** Exports images as tar stream, optionally platform-filtered.
- **Risk/study notes:** Platform filtering requires `>=1.48`; stream is cancel-aware and caller must close.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_save_opts.go`
- **Purpose/role:** Functional options for save operation.
- **Study notes:** Duplicate platform-setting guarded; open TODO about exact single-platform error semantics.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_search.go`
- **Purpose/role:** Registry search endpoint wrapper with auth retry and filters/limit.
- **Risk/study notes:** Retry path fetches new auth via callback; search ordering is daemon/registry-defined (unspecified).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_search_opts.go`
- **Purpose/role:** Search options/result data model.
- **Study notes:** Mirrors pull/push privilege callback pattern for unauthorized retries.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/image_tag.go`
- **Purpose/role:** Tags source image to target repository:tag.
- **Risk/study notes:** Strong client-side reference validation; refuses digest target tagging.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/login.go`
- **Purpose/role:** Registry login endpoint call (`/auth`) returning auth response.
- **Integration/risk:** Sends credentials directly in request body; error behavior delegated to common response parser.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/network_connect.go`
- **Purpose/role:** Connects container to network with optional endpoint settings.
- **Risk/study notes:** Both network and container IDs are trimmed/validated; endpoint schema owned by daemon API types.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/network_create.go`
- **Purpose/role:** Creates network with rich options (driver, scope, IPAM, labels, config-only/reference).
- **Integration/risk:** Converts single warning string to slice; config-only semantics depend on daemon-side validity checks.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/network_disconnect.go`
- **Purpose/role:** Disconnects container from network with optional force.
- **Risk/study notes:** Straight wrapper around request struct; force semantics entirely daemon-defined.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/network_inspect.go`
- **Purpose/role:** Inspects network with optional verbose/scope, includes raw JSON.
- **Study notes:** Uses shared raw decode helper for forward-compatible consumers.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/network_inspect_opts.go`
- **Purpose/role:** Option model for network inspect.
- **Study notes:** Simple struct; no local validation.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/network_list.go`
- **Purpose/role:** Lists networks with filters.
- **Integration/risk:** Standard decode path; filter encoding central via `Filters`.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/network_list_opts.go`
- **Purpose/role:** List options model for networks.
- **Study notes:** Minimal scaffolding for API extensibility.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/network_prune.go`
- **Purpose/role:** Prunes unused networks, returns prune report.
- **Risk/study notes:** Error text differs from other prune methods; otherwise standard pattern.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/network_remove.go`
- **Purpose/role:** Removes network by ID.
- **Study notes:** Placeholder opts/result, future-compatible signature.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/node_inspect.go`
- **Purpose/role:** Swarm node inspect with raw body retention.
- **Integration/risk:** Reads full body into memory before decode; acceptable for small payloads but not streaming-friendly.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/node_list.go`
- **Purpose/role:** Lists swarm nodes with filters.
- **Study notes:** Typical list/decode pattern.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/node_remove.go`
- **Purpose/role:** Removes node with optional force.
- **Risk/study notes:** Force removal should be used carefully in swarm operations; client does no additional guardrails.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/node_update.go`
- **Purpose/role:** Updates node spec with required version.
- **Study notes:** Optimistic concurrency via version query is mandatory for safe updates.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/ping.go`
- **Purpose/role:** Ping endpoint logic, including HEAD→GET fallback and API version negotiation orchestration.
- **Key symbols/config:** `PingOptions`, `PingResult`, `SwarmStatus`, `ForceNegotiate`, `newPingResult`.
- **Risk/study notes:** Negotiation lock prevents races; ping header parsing drives global client version behavior for all version-gated APIs.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_create.go`
- **Purpose/role:** Creates plugin from tar context.
- **Integration/risk:** Requires tar content-type; thin wrapper with empty result.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_disable.go`
- **Purpose/role:** Disables plugin, optional force.
- **Study notes:** ID/name normalized via `trimID`.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_enable.go`
- **Purpose/role:** Enables plugin with timeout query.
- **Risk/study notes:** Timeout meaning is daemon-defined; client just forwards integer.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_inspect.go`
- **Purpose/role:** Inspects plugin and preserves raw payload.
- **Integration/risk:** Uses shared decode-with-raw helper.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_install.go`
- **Purpose/role:** Full plugin install flow: privileges fetch, optional auth retry, optional permission acceptance callback, pull, optional set args and enable.
- **Dependencies/integration:** Uses pipe to stream daemon output while post-processing install steps; reuses generic permission interface (`pluginOptions`).
- **Risk/study notes:** Async goroutine and deferred cleanup are subtle; failure paths may attempt plugin deletion; permission callback decisions are security-critical.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_list.go`
- **Purpose/role:** Lists installed plugins with filters.
- **Study notes:** Decodes daemon list response alias type.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_push.go`
- **Purpose/role:** Pushes plugin to registry with auth header.
- **Risk/study notes:** Returns raw stream body directly; caller must close.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_remove.go`
- **Purpose/role:** Removes plugin, optional force.
- **Study notes:** Straight endpoint wrapper.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_set.go`
- **Purpose/role:** Sets plugin runtime args.
- **Risk/study notes:** Args forwarded verbatim; validation deferred to daemon/plugin.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/plugin_upgrade.go`
- **Purpose/role:** Upgrades plugin with permission/auth flow similar to install.
- **Integration/risk:** Relies on `checkPluginPermissions`; returns raw response stream, no local post-upgrade enable/set orchestration unlike install path.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/request.go`
- **Purpose/role:** Core HTTP request/response machinery: method helpers, request building, header layering, JSON encoding, connection error decoration, API error parsing, body drain/close.
- **Key symbols/config:** `sendRequest`, `doRequest`, `checkResponseErr`, `prepareJSONRequest`, `addHeaders`, `ensureReaderClosed`.
- **Risk/study notes:** This file is central for correctness; subtle behaviors include TLS/permission diagnostics, body-size cap for error messages, content-type-dependent error parsing, and connection reuse via drain.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/secret_create.go`
- **Purpose/role:** Creates swarm secret and returns ID.
- **Risk/study notes:** Uses `swarm.ConfigCreateResponse` type for secret create response structure compatibility.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/secret_inspect.go`
- **Purpose/role:** Secret inspect with typed + raw output.
- **Study notes:** Standard pattern with `trimID` and `decodeWithRaw`.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/secret_list.go`
- **Purpose/role:** Lists secrets with filters.
- **Risk/study notes:** Standard list decoding; no pagination client-side.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/secret_remove.go`
- **Purpose/role:** Removes secret by ID.
- **Study notes:** Placeholder opts/result for API growth.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/secret_update.go`
- **Purpose/role:** Updates secret with versioned optimistic concurrency.
- **Risk/study notes:** Requires correct version token; daemon enforces conflict handling.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/service_create.go`
- **Purpose/role:** Creates swarm service with spec validation, tag normalization, optional registry digest/platform resolution, and warning aggregation.
- **Key symbols/config:** `ServiceCreateOptions`, `validateServiceSpec`, `imageDigestAndPlatforms`, `digestWarning`.
- **Risk/study notes:** Registry resolution failures degrade to warnings (not hard errors), potentially causing divergent node pulls; ARM architecture workaround intentionally relaxes placement constraint.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/service_inspect.go`
- **Purpose/role:** Inspects service with `insertDefaults` query option and raw payload capture.
- **Risk/study notes:** Boolean serialized via `fmt.Sprintf("%v")`; semantics depend on daemon defaults behavior.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/service_list.go`
- **Purpose/role:** Lists services with filters and optional status counts.
- **Study notes:** `status=true` is additive daemon work; useful for scheduler-state summaries.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/service_logs.go`
- **Purpose/role:** Streams service logs with similar options to container logs.
- **Risk/study notes:** `Until` exists in options but not applied in query in this implementation (noteworthy behavior gap); stream format docs are TODO.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/service_remove.go`
- **Purpose/role:** Removes service by ID.
- **Study notes:** Thin wrapper; no options currently.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/service_update.go`
- **Purpose/role:** Updates swarm service with version, auth source, rollback, optional registry resolution, warnings.
- **Integration/risk:** Shares spec validation and digest/platform resolution logic with create; rollback mode ignores provided spec daemon-side.
- **Study notes:** Query flags and auth header composition are central compatibility points for CLI parity.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/swarm_get_unlock_key.go`
- **Purpose/role:** Retrieves swarm manager unlock key.
- **Risk/study notes:** Sensitive output; callers should handle key material securely.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/swarm_init.go`
- **Purpose/role:** Initializes swarm with networking, token-lock, availability, address-pool controls.
- **Integration/risk:** Uses `swarm.InitRequest`; incorrect advertise/listen/data-path config can cause cluster connectivity issues.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/swarm_inspect.go`
- **Purpose/role:** Retrieves swarm cluster state object.
- **Study notes:** Basic inspect wrapper.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/swarm_join.go`
- **Purpose/role:** Joins node to existing swarm.
- **Risk/study notes:** Join token treated as secret; client comments note sensitivity but no redaction logic here.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/swarm_leave.go`
- **Purpose/role:** Leaves swarm, optional force.
- **Study notes:** Force leave can destabilize cluster if misused; client does no policy checks.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/swarm_unlock.go`
- **Purpose/role:** Unlocks locked swarm managers using unlock key.
- **Risk/study notes:** Key handling sensitivity similar to unlock-key retrieval.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/swarm_update.go`
- **Purpose/role:** Updates swarm spec and token/unlock-key rotation flags.
- **Integration/risk:** Versioned update semantics apply; rotation flags are high-impact cluster-security operations.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/system_disk_usage.go`
- **Purpose/role:** Implements `/system/df` client with modern typed response mapping and legacy (<1.52) compatibility synthesis.
- **Key symbols/config:** `DiskUsageOptions`, per-object usage structs, legacy conversion helpers.
- **Risk/study notes:** Version branching + derived reclaimable/active calculations are logic-heavy and important for reporting correctness; verbose flag controls item payload cloning.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/client/system_events.go`
- **Purpose/role:** Streams daemon events asynchronously via channels, with time/filter query builder and content-type-aware decoder.
- **Integration/risk:** Goroutine lifecycle tied to context cancellation; callers must consume `Err` and cancel context to avoid hanging streams.
- **Study notes:** Accept header advertises JSON lines/NDJSON/JSON sequence, improving interoperability with daemon media type variations.

