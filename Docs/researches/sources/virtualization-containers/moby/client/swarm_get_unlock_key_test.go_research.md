# Research: sources/virtualization-containers/moby/client/swarm_get_unlock_key_test.go

Source group: `group-032344-30984ffb7e6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/client/hijack.go`
- **Role:** Implements HTTP connection upgrade/hijack flows (`postHijacked`, `DialHijack`, `setupHijackConn`) used for attach/exec-style streaming; depends on `net/http`, `net.Conn`, and `otelhttp` transport wrapping.
- **Key points:** Preserves buffered bytes via `hijackedConn`, conditionally exposes `CloseWrite`, enables TCP keepalive to reduce idle timeout breakage, and returns `HijackedResponse` with media-type probing; risk is protocol fragility around `101 Switching Protocols` and transport/header assumptions.

## `sources/virtualization-containers/moby/client/hijack_test.go`
- **Role:** Validates TLS hijack path and `CloseWrite` behavior through a hijacking `httptest` TLS server.
- **Key points:** Confirms upgraded stream echo works, `resp.Conn` supports `CloseWriter`, and post-`CloseWrite` writes fail; good regression coverage for half-close semantics and buffered upgrade handling.

## `sources/virtualization-containers/moby/client/image_build.go`
- **Role:** Implements `ImageBuild` API call and option-to-query encoding for `/build`; integrates auth header setup (`X-Registry-Config`) and tar content posting.
- **Key points:** `imageBuildOptionsToQuery` maps many build knobs (resource limits, build args, cache, platform, outputs), performs JSON serialization for complex options, and rejects multiple platforms; risk is API compatibility drift and silently ignored fields on older daemons.

## `sources/virtualization-containers/moby/client/image_build_opts.go`
- **Role:** Defines `ImageBuildOptions`, `ImageBuildOutput`, and `ImageBuildResult` data contract used by build client method.
- **Key points:** Notable symbol is `BuildArgs map[string]*string` (distinguishes empty vs unset); includes BuildKit-related fields (`Outputs`, `SessionID`, `Version`) and platform list; study note: many fields are pass-through and rely on server behavior/version.

## `sources/virtualization-containers/moby/client/image_build_test.go`
- **Role:** Table-driven verification of build query/header encoding and response plumbing.
- **Key points:** Covers auth header base64, content type, bool switches, resource options, JSON options (`buildargs`, `ulimits`), and internal error mapping; risk gap: limited validation of newer fields like `Outputs`/`Platforms` incompatibilities.

## `sources/virtualization-containers/moby/client/image_history.go`
- **Role:** Implements image history retrieval with optional platform functional option.
- **Key points:** Enforces API version gate (`1.48`) for platform, uses `encodePlatform`, decodes into `ImageHistoryResult.Items`; risk is caller confusion if platform support differs by daemon version.

## `sources/virtualization-containers/moby/client/image_history_opts.go`
- **Role:** Declares option pattern (`ImageHistoryOption`) and result wrapper for history API.
- **Key points:** `ImageHistoryWithPlatform` is guarded against double-set; clean extensibility point for future options.

## `sources/virtualization-containers/moby/client/image_history_test.go`
- **Role:** Tests error conversion and successful history decode with platform query.
- **Key points:** Verifies exact platform JSON query encoding and minimal item mapping; useful for regression on option wiring.

## `sources/virtualization-containers/moby/client/image_import.go`
- **Role:** Implements image import (`/images/create`) from local stream or remote source with optional metadata.
- **Key points:** Validates repo reference, sets `fromSrc/repo/tag/message/platform/changes`, wraps response with cancel-aware closer; risk: platform filtering semantics depend on daemon behavior.

## `sources/virtualization-containers/moby/client/image_import_opts.go`
- **Role:** Defines import source/options DTOs (`ImageImportSource`, `ImageImportOptions`).
- **Key points:** `SourceName` `"-"` convention is critical for streamed source; `Tag` marked deprecated.

## `sources/virtualization-containers/moby/client/image_import_test.go`
- **Role:** Table tests import query formation and response reading.
- **Key points:** Covers baseline, changes/message/tag, and platform encoding; validates end-to-end body read/close discipline.

## `sources/virtualization-containers/moby/client/image_inspect.go`
- **Role:** Implements image inspect with optional manifests/platform and optional raw-buffer capture.
- **Key points:** Guards empty ID as not-found error, version-gates manifests (`1.48`) and platform (`1.49`), supports raw response copy via user-supplied buffer; risk is memory usage from full-body buffering.

## `sources/virtualization-containers/moby/client/image_inspect_opts.go`
- **Role:** Option API for inspect (`ImageInspectWithRawResponse`, `...WithManifests`, `...WithPlatform`).
- **Key points:** Encapsulates API toggles in `imageInspectOptions`; clear version-dependent feature flags.

## `sources/virtualization-containers/moby/client/image_inspect_test.go`
- **Role:** Verifies not-found/internal errors, empty ID short-circuit, normal inspect decode, and platform query behavior.
- **Key points:** Good coverage for pre-request validation and platform propagation; does not deeply test manifests option path.

## `sources/virtualization-containers/moby/client/image_list.go`
- **Role:** Lists images with filters and optional shared size/manifests/identity enrichments.
- **Key points:** Negotiates/checks API version for `Manifests` and `Identity` (`1.54`), forces manifests when identity requested; risk is subtle version negotiation behavior under connection failures.

## `sources/virtualization-containers/moby/client/image_list_opts.go`
- **Role:** Defines list input/output structs for image listing.
- **Key points:** `Identity` depends on manifests, `Filters` uses shared filter encoder across client.

## `sources/virtualization-containers/moby/client/image_list_test.go`
- **Role:** Tests error mapping, connection-negotiation regression, and option/query translation.
- **Key points:** Confirms filter JSON and identity/manifests query interplay; regression protects against masking connection errors.

## `sources/virtualization-containers/moby/client/image_load.go`
- **Role:** Loads tar images (`/images/load`) with quiet and platform options.
- **Key points:** Defaults `quiet=0`, version-gates platform (`1.48`), sends tar content type, returns cancel-aware stream wrapper; risk is multi-platform behavior variance server-side.

## `sources/virtualization-containers/moby/client/image_load_opts.go`
- **Role:** Functional options for load operations.
- **Key points:** `ImageLoadWithPlatforms` rejects duplicate option application; keeps option state simple and explicit.

## `sources/virtualization-containers/moby/client/image_load_test.go`
- **Role:** Verifies load query/header generation for quiet and platform combinations.
- **Key points:** Confirms multiple platform query values and response passthrough; useful contract test for encoding format.

## `sources/virtualization-containers/moby/client/image_prune.go`
- **Role:** Implements image prune call and prune report decoding.
- **Key points:** Applies filters via shared `Filters` encoder and wraps decode errors with custom message; risk: error text is generic/non-typed beyond HTTP classification.

## `sources/virtualization-containers/moby/client/image_prune_test.go`
- **Role:** Table tests prune filters and response decode.
- **Key points:** Ensures dangling/label filter serialization and reclaimed space parsing.

## `sources/virtualization-containers/moby/client/image_pull.go`
- **Role:** Pulls images with auth retry path and returns JSON message stream abstraction.
- **Key points:** Parses normalized refs, derives `fromImage`/`tag`, optional single platform constraint, retries on unauthorized via `PrivilegeFunc`; risk: TODO-noted API legacy behavior around digest/tag semantics.

## `sources/virtualization-containers/moby/client/image_pull_opts.go`
- **Role:** Declares pull options including auth and privilege callback.
- **Key points:** `Platforms` suggests multi-platform intent but client currently restricts to one for compatibility.

## `sources/virtualization-containers/moby/client/image_pull_test.go`
- **Role:** Exhaustive tests for parse errors, auth retry logic, tag derivation, and response stream behavior.
- **Key points:** Covers many reference forms and stream cancellation/close idempotency; strong regression safety for auth fallback flow.

## `sources/virtualization-containers/moby/client/image_push.go`
- **Role:** Pushes images with auth retry and optional platform target.
- **Key points:** Rejects digest references, normalizes tag behavior, version-gates platform (`1.46`), always sends request body (`http.NoBody`) for old-daemon compatibility; risk: platform JSON marshaling errors bubble as invalid input.

## `sources/virtualization-containers/moby/client/image_push_opts.go`
- **Role:** Defines push options and auth callback contract.
- **Key points:** `Platform` is pointer and omitempty; supports selective manifest push semantics.

## `sources/virtualization-containers/moby/client/image_push_test.go`
- **Role:** Validates reference rules, unauthorized retry behavior, URL/query normalization, and successful stream reads.
- **Key points:** Confirms digest push prohibition and tag derivation across registry/name variants.

## `sources/virtualization-containers/moby/client/image_remove.go`
- **Role:** Deletes images with force/prune/platform controls and parses delete responses.
- **Key points:** Encodes `noprune` inverse from `PruneChildren`, serializes multiple platforms using `encodePlatforms`; risk: platform support may vary without explicit version gate here.

## `sources/virtualization-containers/moby/client/image_remove_opts.go`
- **Role:** Defines remove options/result DTO.
- **Key points:** Includes platform-scoped remove list and standard force/prune toggles.

## `sources/virtualization-containers/moby/client/image_remove_test.go`
- **Role:** Tests error mapping, query parameters, and delete response decoding.
- **Key points:** Confirms `force`/`noprune` behavior and platform query encoding.

## `sources/virtualization-containers/moby/client/image_save.go`
- **Role:** Exports one or more images as tar stream (`/images/get`) with optional platform selection.
- **Key points:** Applies version gate for platform (`1.48`) and returns cancel-aware `ReadCloser`; risk: large stream handling is caller-managed.

## `sources/virtualization-containers/moby/client/image_save_opts.go`
- **Role:** Option API for save platform filtering.
- **Key points:** Prevents duplicate platform option assignment; TODO notes docs ambiguity for single-platform images.

## `sources/virtualization-containers/moby/client/image_save_test.go`
- **Role:** Tests save query generation for names and one/many platforms plus response streaming.
- **Key points:** Verifies exact platform JSON query forms.

## `sources/virtualization-containers/moby/client/image_search.go`
- **Role:** Performs remote registry search with limit/filters/auth and unauthorized retry callback.
- **Key points:** Uses `tryImageSearch` helper with `X-Registry-Auth` header and decodes search results list; risk: sorting/order left to registry (unspecified).

## `sources/virtualization-containers/moby/client/image_search_opts.go`
- **Role:** Declares search result and options types.
- **Key points:** Includes `PrivilegeFunc` retry contract and shared filter support.

## `sources/virtualization-containers/moby/client/image_search_test.go`
- **Role:** Covers internal/unauthorized failures, privilege callback error path, successful retry, and filter encoding.
- **Key points:** Good auth fallback contract coverage.

## `sources/virtualization-containers/moby/client/image_tag.go`
- **Role:** Implements image retagging by validating source/target references and posting `/images/{source}/tag`.
- **Key points:** Rejects digest targets, defaults missing tag via `TagNameOnly`, sets `repo` and `tag` query; risk: error messaging tightly coupled to reference parser behavior.

## `sources/virtualization-containers/moby/client/image_tag_test.go`
- **Role:** Strong validation suite for invalid refs/tags/namespaces and successful tagging query construction.
- **Key points:** Includes long-tag edge case and hex source acceptance; relies on distribution parser correctness.

## `sources/virtualization-containers/moby/client/login.go`
- **Role:** Registry auth endpoint wrapper (`/auth`) returning `registry.AuthResponse`.
- **Key points:** Packs provided credentials/token fields into `registry.AuthConfig`; integration is basic request/JSON decode path.

## `sources/virtualization-containers/moby/client/network_connect.go`
- **Role:** Connects container to network via `/networks/{id}/connect`.
- **Key points:** Validates/normalizes IDs with `trimID`, builds `network.ConnectRequest`; risk: nil endpoint config is accepted and server-defined behavior.

## `sources/virtualization-containers/moby/client/network_connect_test.go`
- **Role:** Tests internal/invalid-arg errors and request payload for nil vs non-nil endpoint configs.
- **Key points:** Good guardrail around preflight ID validation and payload shape.

## `sources/virtualization-containers/moby/client/network_create.go`
- **Role:** Creates networks from high-level options mapped to `network.CreateRequest`.
- **Key points:** Handles optional `ConfigFrom` reference, decodes `CreateResponse`, normalizes warning string into slice; risk: option compatibility is mostly daemon-enforced.

## `sources/virtualization-containers/moby/client/network_create_test.go`
- **Role:** Tests error mapping, connection regression path, and successful create decode.
- **Key points:** Confirms warning propagation and basic option passthrough.

## `sources/virtualization-containers/moby/client/network_disconnect.go`
- **Role:** Disconnects container from network via `/disconnect`.
- **Key points:** Uses `trimID` on both IDs and sends `network.DisconnectRequest` with `Force`; minimal wrapper with server-side semantics.

## `sources/virtualization-containers/moby/client/network_disconnect_test.go`
- **Role:** Validates ID errors and request payload correctness for disconnect.
- **Key points:** Asserts force flag and container field encoding.

## `sources/virtualization-containers/moby/client/network_inspect.go`
- **Role:** Inspects network with optional `verbose` and `scope` query params.
- **Key points:** Returns both typed struct and raw JSON via `decodeWithRaw`; risk: response close is delegated to helper behavior.

## `sources/virtualization-containers/moby/client/network_inspect_opts.go`
- **Role:** Defines inspect options container.
- **Key points:** Only `Scope` and `Verbose` currently; straightforward extension point.

## `sources/virtualization-containers/moby/client/network_inspect_test.go`
- **Role:** Comprehensive behavior tests for empty ID, verbose mode, scoped not-found, unknown network, and 500 mapping.
- **Key points:** Verifies client avoids request on empty IDs and properly converts daemon status errors.

## `sources/virtualization-containers/moby/client/network_list.go`
- **Role:** Lists networks with filter query encoding.
- **Key points:** Simple GET + JSON decode to `NetworkListResult.Items`; relies on shared filter serializer.

## `sources/virtualization-containers/moby/client/network_list_opts.go`
- **Role:** Filter options DTO for network listing.
- **Key points:** Keeps API thin and consistent with other list endpoints.

## `sources/virtualization-containers/moby/client/network_list_test.go`
- **Role:** Tests error mapping and filter query serialization cases.
- **Key points:** Validates expected `filters` JSON and decode of summary list.

## `sources/virtualization-containers/moby/client/network_prune.go`
- **Role:** Prunes unused networks and decodes prune report.
- **Key points:** Shared filter encoding and custom decode-error text; integration mirrors image prune pattern.

## `sources/virtualization-containers/moby/client/network_prune_test.go`
- **Role:** Table tests filter permutations and prune report decoding.
- **Key points:** Confirms dangling/label filter handling and deleted-network list parsing.

## `sources/virtualization-containers/moby/client/network_remove.go`
- **Role:** Deletes a network by ID/name.
- **Key points:** Uses `trimID` validation then DELETE call; no extra options today.

## `sources/virtualization-containers/moby/client/network_remove_test.go`
- **Role:** Ensures internal and invalid-arg errors plus successful delete request path.
- **Key points:** Verifies no outbound request for empty/whitespace IDs.

## `sources/virtualization-containers/moby/client/node_inspect.go`
- **Role:** Inspects swarm node and returns typed + raw payload.
- **Key points:** Reads full body to preserve raw bytes then decodes from buffer; risk: extra memory copy for large payloads.

## `sources/virtualization-containers/moby/client/node_inspect_test.go`
- **Role:** Tests internal/not-found/invalid-ID paths and success decode.
- **Key points:** Confirms empty ID short-circuit before HTTP call.

## `sources/virtualization-containers/moby/client/node_list.go`
- **Role:** Lists swarm nodes with filters.
- **Key points:** Standard GET + JSON decode flow into `NodeListResult`.

## `sources/virtualization-containers/moby/client/node_list_test.go`
- **Role:** Tests node list filter query encoding and response decode.
- **Key points:** Covers empty and label-filter cases.

## `sources/virtualization-containers/moby/client/node_remove.go`
- **Role:** Removes a swarm node with optional `force=1`.
- **Key points:** `trimID` validation and DELETE call; integrates with swarm admin operations.

## `sources/virtualization-containers/moby/client/node_remove_test.go`
- **Role:** Validates error mapping and force query serialization.
- **Key points:** Confirms expected URL and force values.

## `sources/virtualization-containers/moby/client/node_update.go`
- **Role:** Updates node spec with optimistic concurrency via `version` query.
- **Key points:** Requires trimmed node ID and posts `swarm.NodeSpec`; risk: caller must supply correct version index.

## `sources/virtualization-containers/moby/client/node_update_test.go`
- **Role:** Tests internal/invalid-ID errors and successful update request.
- **Key points:** Basic endpoint and version-path coverage.

## `sources/virtualization-containers/moby/client/ping.go`
- **Role:** Implements daemon ping and API version negotiation logic with locking/race safety.
- **Key points:** Uses HEAD fast-path then GET fallback, parses headers into `PingResult` (`Api-Version`, `Swarm`, `Builder-Version`), negotiates client API unless fixed/manual; risk is subtle behavior when ping headers are missing or daemon unhealthy.

## `sources/virtualization-containers/moby/client/ping_test.go`
- **Role:** Exercises ping success/failure paths, header parsing, and HEAD->GET fallback mechanics.
- **Key points:** Covers swarm header parsing, connection-error handling, and request method sequencing across status codes.

## `sources/virtualization-containers/moby/client/plugin_create.go`
- **Role:** Creates plugin from tar context (`/plugins/create`).
- **Key points:** Sets tar content type and `name` query; thin wrapper without post-processing.

## `sources/virtualization-containers/moby/client/plugin_disable.go`
- **Role:** Disables plugin with optional force.
- **Key points:** Validates plugin name via `trimID` and posts `/disable`.

## `sources/virtualization-containers/moby/client/plugin_disable_test.go`
- **Role:** Tests disable error mapping and happy-path request.
- **Key points:** Includes invalid name/whitespace guard coverage.

## `sources/virtualization-containers/moby/client/plugin_enable.go`
- **Role:** Enables plugin with timeout query.
- **Key points:** Always sends `timeout` (`strconv.Itoa`), validates plugin name.

## `sources/virtualization-containers/moby/client/plugin_enable_test.go`
- **Role:** Validates enable error conversion and success path.
- **Key points:** Confirms endpoint invocation with trimmed name.

## `sources/virtualization-containers/moby/client/plugin_inspect.go`
- **Role:** Inspects plugin and returns typed plus raw JSON output.
- **Key points:** Uses `decodeWithRaw`; trimID pre-validation for plugin name.

## `sources/virtualization-containers/moby/client/plugin_inspect_test.go`
- **Role:** Tests inspect internal error, empty ID short-circuit, and successful decode.
- **Key points:** Validates request suppression for invalid IDs.

## `sources/virtualization-containers/moby/client/plugin_install.go`
- **Role:** Complex plugin install pipeline: privilege discovery, optional auth retry, pull, optional set args, optional enable.
- **Key points:** Key symbols are `PluginInstallOptions`, `checkPluginPermissions`, `pluginOptions` interface, async `io.Pipe` forwarding, and conditional cleanup intent; risk areas include goroutine error propagation, deferred deletion path tied to `retErr`, and multi-step partial-failure consistency.

## `sources/virtualization-containers/moby/client/plugin_list.go`
- **Role:** Lists installed plugins with filters.
- **Key points:** Decodes API response into `plugin.ListResponse`/`[]plugin.Plugin`; standard list endpoint wrapper.

## `sources/virtualization-containers/moby/client/plugin_list_test.go`
- **Role:** Verifies list error mapping and filter serialization.
- **Key points:** Covers enabled/capability filters and decoded item count.

## `sources/virtualization-containers/moby/client/plugin_push.go`
- **Role:** Pushes plugin to registry with auth header.
- **Key points:** Validates plugin name and returns response body stream directly; caller owns close/read lifecycle.

## `sources/virtualization-containers/moby/client/plugin_push_test.go`
- **Role:** Tests push error mapping, invalid IDs, and auth header forwarding.
- **Key points:** Confirms expected endpoint and header value.

## `sources/virtualization-containers/moby/client/plugin_remove.go`
- **Role:** Removes plugin with optional force.
- **Key points:** Uses query `force=1` and standard DELETE call after ID trim.

## `sources/virtualization-containers/moby/client/plugin_remove_test.go`
- **Role:** Ensures remove error handling and successful delete behavior.
- **Key points:** Includes whitespace ID validation.

## `sources/virtualization-containers/moby/client/plugin_set.go`
- **Role:** Applies plugin settings args via `/plugins/{name}/set`.
- **Key points:** Thin wrapper around posting `[]string` args with ID validation.

## `sources/virtualization-containers/moby/client/plugin_set_test.go`
- **Role:** Covers error mapping and successful set call with args.
- **Key points:** Guards invalid plugin names.

## `sources/virtualization-containers/moby/client/plugin_upgrade.go`
- **Role:** Upgrades plugin after privilege check/auth handling.
- **Key points:** Reuses `checkPluginPermissions` contract via `pluginOptions` methods, validates `RemoteRef`, posts `/upgrade`; risk: unlike install, this path is simpler but still depends on external permission callback behavior.

## `sources/virtualization-containers/moby/client/request.go`
- **Role:** Core HTTP transport layer for all client API calls: request building, JSON preparation, header policy, error mapping, and response draining.
- **Key points:** Important symbols: `sendRequest`, `doRequest`, `checkResponseErr`, `prepareJSONRequest`, `jsonEncode`, `ensureReaderClosed`; dependencies include `net/http`, `net`, OS error handling, daemon error schema. Major risks are string-based TLS error heuristics, large/error-body handling limits, and subtle connection reuse semantics.

## `sources/virtualization-containers/moby/client/request_test.go`
- **Role:** Regression-heavy tests for host header behavior, error decoding across formats, context cancellation propagation, and JSON request preparation.
- **Key points:** Covers malformed/HTML/non-schema JSON errors, body size guard, and header mutation safety; strong foundation for transport correctness.

## `sources/virtualization-containers/moby/client/secret_create.go`
- **Role:** Creates swarm secret and returns new ID.
- **Key points:** Posts `swarm.SecretSpec` to `/secrets/create`, decodes response ID; integration mirrors config-like create flow.

## `sources/virtualization-containers/moby/client/secret_create_test.go`
- **Role:** Tests internal error mapping and successful secret ID decode.
- **Key points:** Basic endpoint contract coverage.

## `sources/virtualization-containers/moby/client/secret_inspect.go`
- **Role:** Inspects secret with raw JSON capture.
- **Key points:** Uses `trimID` and `decodeWithRaw`; thin inspect wrapper.

## `sources/virtualization-containers/moby/client/secret_inspect_test.go`
- **Role:** Validates not-found/internal/invalid-ID behaviors and success decode.
- **Key points:** Ensures no request for empty IDs.

## `sources/virtualization-containers/moby/client/secret_list.go`
- **Role:** Lists secrets with optional filters.
- **Key points:** Shared filter encoding and direct JSON decode to `[]swarm.Secret`.

## `sources/virtualization-containers/moby/client/secret_list_test.go`
- **Role:** Tests filter query serialization and list decoding.
- **Key points:** Covers empty and label-filter cases.

## `sources/virtualization-containers/moby/client/secret_remove.go`
- **Role:** Removes secret by ID.
- **Key points:** ID validation via `trimID`; returns empty result on successful DELETE.

## `sources/virtualization-containers/moby/client/secret_remove_test.go`
- **Role:** Verifies remove error mapping and successful endpoint invocation.
- **Key points:** Includes whitespace/empty ID validation.

## `sources/virtualization-containers/moby/client/secret_update.go`
- **Role:** Updates secret spec with required version query.
- **Key points:** Uses optimistic concurrency (`version` string) and posts updated spec.

## `sources/virtualization-containers/moby/client/secret_update_test.go`
- **Role:** Tests update error mapping and basic success path.
- **Key points:** Confirms invalid IDs are rejected pre-request.

## `sources/virtualization-containers/moby/client/service_create.go`
- **Role:** Creates swarm service with spec validation, image tag normalization, optional registry digest/platform resolution, and warning aggregation.
- **Key points:** Important symbols: `validateServiceSpec`, `resolveContainerSpecImage`, `imageDigestAndPlatforms`, `imageWithDigestString`; depends on distribution inspect API and registry auth header. Risks include registry lookup failures (non-fatal warnings), arm architecture workaround side effects, and runtime/spec mismatch errors.

## `sources/virtualization-containers/moby/client/service_create_test.go`
- **Role:** Tests errors, connection regression, creation success, platform propagation from distribution metadata, and digest pinning behavior.
- **Key points:** Strong coverage for image normalization edge cases and warning-prone registry resolution scenarios.

## `sources/virtualization-containers/moby/client/service_inspect.go`
- **Role:** Retrieves service details with `insertDefaults` query toggle.
- **Key points:** Uses `trimID`, boolean query stringification, and `decodeWithRaw` typed/raw output.

## `sources/virtualization-containers/moby/client/service_inspect_test.go`
- **Role:** Verifies internal/not-found/invalid-ID errors and successful inspect decode.
- **Key points:** Basic contract coverage around ID validation.

## `sources/virtualization-containers/moby/client/service_list.go`
- **Role:** Lists services with filters and optional task status inclusion.
- **Key points:** `status=true` query enables server-side desired/running task counts; otherwise standard list decode.

## `sources/virtualization-containers/moby/client/service_list_test.go`
- **Role:** Tests list query encoding and decode under empty/label-filter scenarios.
- **Key points:** Confirms `filters` serialization correctness.

## `sources/virtualization-containers/moby/client/service_logs.go`
- **Role:** Streams service logs with rich query options (`stdout/stderr/since/timestamps/details/follow/tail`).
- **Key points:** Validates service ID, normalizes `since` via timestamp parser, suppresses default/`all` tail, returns cancel-aware stream wrapper; risks are format ambiguity (TODO noted) and caller-side multiplex handling expectations.

## `sources/virtualization-containers/moby/client/service_logs_example_test.go`
- **Role:** Usage example for creating client, requesting logs, and streaming to stdout with context timeout.
- **Key points:** Demonstrates close/error handling pattern for `ServiceLogsResult`.

## `sources/virtualization-containers/moby/client/service_logs_test.go`
- **Role:** Validates logs option encoding, invalid `since` parsing failure, ID validation, and stream read behavior.
- **Key points:** Captures special handling for `tail=all` omission and explicit `tail=0` forwarding.

## `sources/virtualization-containers/moby/client/service_remove.go`
- **Role:** Removes service by ID.
- **Key points:** `trimID` pre-validation then DELETE call; no current options.

## `sources/virtualization-containers/moby/client/service_remove_test.go`
- **Role:** Covers internal/not-found/invalid-ID errors and success path.
- **Key points:** Confirms error type mapping for missing services.

## `sources/virtualization-containers/moby/client/service_update.go`
- **Role:** Updates service spec with version, optional rollback/auth-source options, optional registry query-based image pinning, and warning aggregation.
- **Key points:** Shares validation/digest-resolution helpers with create path, sets registry auth header when present; risk is user confusion when `Rollback` ignores provided spec and when registry resolution partially fails.

## `sources/virtualization-containers/moby/client/service_update_test.go`
- **Role:** Tests update errors, connection regression, and version query encoding.
- **Key points:** Verifies version string behavior across zero/non-zero `swarm.Version.Index`.

## `sources/virtualization-containers/moby/client/swarm_get_unlock_key.go`
- **Role:** Fetches swarm unlock key from `/swarm/unlockkey`.
- **Key points:** Straight GET + JSON decode into simple result struct.

## `sources/virtualization-containers/moby/client/swarm_get_unlock_key_test.go`
- **Role:** Tests unlock-key error mapping and success decode.
- **Key points:** Confirms returned key passthrough.

## `sources/virtualization-containers/moby/client/swarm_init.go`
- **Role:** Initializes swarm cluster using `swarm.InitRequest` mapping from client options.
- **Key points:** Supports networking/lock/availability/default pool settings and decodes resulting node ID; integration entrypoint for swarm bootstrap.

## `sources/virtualization-containers/moby/client/swarm_init_test.go`
- **Role:** Verifies init internal error conversion and successful node ID response decode.
- **Key points:** Basic endpoint contract test.

## `sources/virtualization-containers/moby/client/swarm_inspect.go`
- **Role:** Inspects current swarm state.
- **Key points:** Thin GET wrapper decoding `swarm.Swarm`.

## `sources/virtualization-containers/moby/client/swarm_inspect_test.go`
- **Role:** Tests inspect error mapping and successful cluster ID decode.
- **Key points:** Confirms `/swarm` path contract.

## `sources/virtualization-containers/moby/client/swarm_join.go`
- **Role:** Joins node to swarm using join request payload.
- **Key points:** Maps join token/addresses/availability directly to `swarm.JoinRequest`; minimal wrapper.

## `sources/virtualization-containers/moby/client/swarm_join_test.go`
- **Role:** Validates join error mapping and successful request path.
- **Key points:** Basic join API contract coverage.

## `sources/virtualization-containers/moby/client/swarm_leave.go`
- **Role:** Leaves swarm with optional force.
- **Key points:** Encodes `force=1` query when requested; standard POST flow.

## `sources/virtualization-containers/moby/client/swarm_leave_test.go`
- **Role:** Tests leave error conversion and force query serialization.
- **Key points:** Confirms optional force behavior.

## `sources/virtualization-containers/moby/client/swarm_unlock.go`
- **Role:** Unlocks swarm using provided unlock key.
- **Key points:** Posts `swarm.UnlockRequest` payload; no response body processing.

## `sources/virtualization-containers/moby/client/swarm_unlock_test.go`
- **Role:** Tests unlock error mapping and successful post call.
- **Key points:** Simple endpoint contract check.

## `sources/virtualization-containers/moby/client/swarm_update.go`
- **Role:** Updates swarm spec/settings with version and token/key rotation flags.
- **Key points:** Serializes all rotate flags as query booleans and posts `swarm.Spec`; caller must provide correct version for conflict avoidance.

## `sources/virtualization-containers/moby/client/swarm_update_test.go`
- **Role:** Tests update error conversion and successful endpoint invocation.
- **Key points:** Minimal coverage; useful baseline for request path stability.

