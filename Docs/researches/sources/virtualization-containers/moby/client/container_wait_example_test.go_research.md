# Research: sources/virtualization-containers/moby/client/container_wait_example_test.go

Source group: `group-032343-8b7c5d7d8c35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: group-032343-8b7c5d7d8c35

### FILE: `sources/virtualization-containers/moby/client/LICENSE`
- **Purpose:** Apache-2.0 license text governing use, modification, distribution, patent grant, and liability disclaimers.
- **Key terms/config:** Sections 2–4 (copyright/patent/redistribution), Section 3 patent-termination trigger, NOTICE handling rules.
- **Deps/integration/risk/study:** Legal artifact used for downstream compliance; risk is redistribution non-compliance (NOTICE, attribution, modified-file notices). Study Apache-2.0 obligations before vendoring/redistributing this module.

### FILE: `sources/virtualization-containers/moby/client/README.md`
- **Purpose:** High-level introduction and quickstart for the Go Docker Engine client.
- **Key symbols/config:** `client.New`, `client.FromEnv`, `client.WithUserAgent`, `ContainerList`; env-based host/API config and auto API negotiation.
- **Deps/integration/risk/study:** Integrates CLI-like operations into Go apps; risk is examples omitting production concerns (timeouts/error handling/retries). Use pkg.go.dev as authoritative API reference.

### FILE: `sources/virtualization-containers/moby/client/auth.go`
- **Purpose:** Wraps static auth payload into callback form.
- **Key symbols/config:** `staticAuth(registryAuth string) registry.RequestAuthConfig`.
- **Deps/integration/risk/study:** Depends on `api/types/registry`; used where call-sites expect lazy auth provider. Risk is static token reuse/staleness; study where dynamic refresh auth is preferred.

### FILE: `sources/virtualization-containers/moby/client/build_cancel.go`
- **Purpose:** Implements build cancellation endpoint call.
- **Key symbols/config:** `BuildCancel`, query param `id`, POST `/build/cancel`.
- **Deps/integration/risk/study:** Thin wrapper over `cli.post`; integrates with build lifecycle tooling. Risk: no local validation of empty `id`; relies on daemon error semantics.

### FILE: `sources/virtualization-containers/moby/client/build_prune.go`
- **Purpose:** Prunes build cache and decodes prune report.
- **Key symbols/config:** `BuildCachePruneOptions` (`All`, `ReservedSpace`, `MaxUsedSpace`, `MinFreeSpace`, `Filters`), API-version switch between `keep-storage` and `reserved-space`.
- **Deps/integration/risk/study:** Depends on `api/types/build`, `versions`; integrates cleanup/GC flows. Risks: `int64`→`int` conversion, version-compat branching complexity, decode error path. Study issue note for planned legacy param removal.

### FILE: `sources/virtualization-containers/moby/client/checkpoint_create.go`
- **Purpose:** Creates container checkpoint.
- **Key symbols/config:** `CheckpointCreateOptions`, `trimID`, POST `/containers/{id}/checkpoints`.
- **Deps/integration/risk/study:** Depends on `api/types/checkpoint`; experimental feature integration. Risk: only container ID validated; checkpoint fields not prevalidated.

### FILE: `sources/virtualization-containers/moby/client/checkpoint_create_test.go`
- **Purpose:** Verifies checkpoint create success and error mapping.
- **Key symbols/config:** `WithMockClient`, `assertRequest`, `cerrdefs` type checks.
- **Deps/integration/risk/study:** Ensures trimID and HTTP behavior; risk coverage gap for `CheckpointDir` path semantics.

### FILE: `sources/virtualization-containers/moby/client/checkpoint_list.go`
- **Purpose:** Lists checkpoints for a container.
- **Key symbols/config:** `CheckpointListOptions.CheckpointDir`, GET `/containers/{id}/checkpoints`, JSON decode to `[]checkpoint.Summary`.
- **Deps/integration/risk/study:** Depends on checkpoint API types; integrates inspect/list workflows. Risk: no `trimID` call here unlike other container ops (inconsistency).

### FILE: `sources/virtualization-containers/moby/client/checkpoint_list_test.go`
- **Purpose:** Tests list success and error/not-found mappings.
- **Key symbols/config:** URL assertion, response decode length assertion.
- **Deps/integration/risk/study:** Confirms endpoint contract; study inconsistency with ID trimming not covered explicitly.

### FILE: `sources/virtualization-containers/moby/client/checkpoint_remove.go`
- **Purpose:** Deletes named checkpoint for container.
- **Key symbols/config:** `CheckpointRemoveOptions` (`CheckpointID`, `CheckpointDir`), DELETE `/containers/{id}/checkpoints/{checkpoint}`.
- **Deps/integration/risk/study:** Uses `trimID`; integrates checkpoint lifecycle cleanup. Risk: `CheckpointID` not locally validated before path concat.

### FILE: `sources/virtualization-containers/moby/client/checkpoint_remove_test.go`
- **Purpose:** Validates remove path/method and error handling.
- **Key symbols/config:** trimID invalid-input checks; internal error mapping.
- **Deps/integration/risk/study:** Good coverage of input hygiene for container ID; gap for empty checkpoint ID path edge case.

### FILE: `sources/virtualization-containers/moby/client/client.go`
- **Purpose:** Core client construction, transport setup, API version negotiation, dialing, user-agent, host parsing.
- **Key symbols/config:** `Client`, `New`, `MaxAPIVersion=1.54`, `MinAPIVersion=1.40`, `DummyHost`, `CheckRedirect`, `ParseHostURL`, `Dialer`.
- **Deps/integration/risk/study:** Central integration hub with sockets, TLS, OTel, version helpers. Risks: transport layering complexity, negotiation state races if misused, protocol/scheme coupling legacy noted in TODOs. Study `checkVersion`/`negotiateAPIVersion` flow first.

### FILE: `sources/virtualization-containers/moby/client/client_example_test.go`
- **Purpose:** Executable usage example.
- **Key symbols/config:** `New(FromEnv, WithUserAgent)`, `ContainerList`.
- **Deps/integration/risk/study:** Documents intended public usage pattern; no assertions, so educational not correctness-focused.

### FILE: `sources/virtualization-containers/moby/client/client_interfaces.go`
- **Purpose:** Declares compositional API interfaces for all client capability groups.
- **Key symbols/config:** `APIClient`, `stableAPIClient`, feature interfaces (`ContainerAPIClient`, `ImageAPIClient`, etc.), `CheckpointAPIClient` marked experimental.
- **Deps/integration/risk/study:** Defines contract boundaries for consumers/mocks. Risk: interface growth increases compatibility burden; study grouping to understand package surface.

### FILE: `sources/virtualization-containers/moby/client/client_mock_test.go`
- **Purpose:** Shared testing harness for mocked HTTP behavior.
- **Key symbols/config:** `WithMockClient`, `WithBaseMockClient`, `assertRequest`, ping/header defaults, `errorMock`.
- **Deps/integration/risk/study:** Underpins most unit tests; risk is mock behavior diverging from daemon semantics. Study default ping/header injection since it affects negotiation tests.

### FILE: `sources/virtualization-containers/moby/client/client_options.go`
- **Purpose:** Implements client functional options (host, TLS, versions, headers, timeout, tracing, hooks).
- **Key symbols/config:** `Opt`, `FromEnv`, `WithHost`, `WithTLSClientConfig*`, `WithAPIVersion*`, `WithHTTPClient`, `WithResponseHook`.
- **Deps/integration/risk/study:** Major configuration layer; ties env vars to transport and version policy. Risks: `WithTLSClientConfigFromEnv` replacing client object (noted FIXME), precedence subtleties for env/manual version. Study option order and precedence rules carefully.

### FILE: `sources/virtualization-containers/moby/client/client_options_test.go`
- **Purpose:** Validates option behavior, precedence, header handling, cloning semantics, hooks.
- **Key symbols/config:** matrix tests for API version formats, env override priority, user-agent and headers, response hook chaining.
- **Deps/integration/risk/study:** High-value behavioral spec for configuration API; gaps mainly around complex TLS/network failures.

### FILE: `sources/virtualization-containers/moby/client/client_responsehook.go`
- **Purpose:** HTTP transport wrapper invoking response hooks after round trip.
- **Key symbols/config:** `responseHookTransport`, `RoundTrip`.
- **Deps/integration/risk/study:** Integrates optional observability/inspection hooks. Risk: hooks can panic or mutate responses unexpectedly; no recovery layer.

### FILE: `sources/virtualization-containers/moby/client/client_test.go`
- **Purpose:** Core client behavior tests (creation, env config, URL pathing, negotiation, redirects, host parsing).
- **Key symbols/config:** `TestNegotiateAPIVersion*`, `TestParseHostURL`, `TestClientRedirect`.
- **Deps/integration/risk/study:** Canonical behavior spec for negotiation and connectivity errors. Study this file to understand expected precedence and fallback behavior.

### FILE: `sources/virtualization-containers/moby/client/client_unix.go`
- **Purpose:** Non-Windows defaults and named-pipe stub.
- **Key symbols/config:** `DefaultDockerHost = unix:///var/run/docker.sock`, `dialPipeContext` returns `EAFNOSUPPORT`.
- **Deps/integration/risk/study:** Build-tag split for platform behavior; low risk, but important for portability expectations.

### FILE: `sources/virtualization-containers/moby/client/client_windows.go`
- **Purpose:** Windows defaults and npipe dial implementation.
- **Key symbols/config:** `DefaultDockerHost = npipe:////./pipe/docker_engine`, `winio.DialPipeContext`.
- **Deps/integration/risk/study:** Windows integration point; dependency on `go-winio`. Risk: named-pipe timeout/availability issues.

### FILE: `sources/virtualization-containers/moby/client/config_create.go`
- **Purpose:** Creates Swarm config objects.
- **Key symbols/config:** `ConfigCreateOptions.Spec`, POST `/configs/create`, decode `swarm.ConfigCreateResponse`.
- **Deps/integration/risk/study:** Depends on swarm types; integrates Swarm management APIs. Risk: no client-side spec validation.

### FILE: `sources/virtualization-containers/moby/client/config_create_test.go`
- **Purpose:** Tests create success and internal-error mapping.
- **Key symbols/config:** request path assertion, ID decode assertion.
- **Deps/integration/risk/study:** Good path coverage; limited invalid-input edge testing.

### FILE: `sources/virtualization-containers/moby/client/config_inspect.go`
- **Purpose:** Retrieves config and raw JSON payload.
- **Key symbols/config:** `trimID`, GET `/configs/{id}`, `decodeWithRaw`.
- **Deps/integration/risk/study:** Supports typed + raw consumers. Risk: response body close behavior depends on `decodeWithRaw` internals.

### FILE: `sources/virtualization-containers/moby/client/config_inspect_test.go`
- **Purpose:** Tests not-found/internal errors, empty ID validation, happy path.
- **Key symbols/config:** ensures no request on invalid IDs.
- **Deps/integration/risk/study:** Strong input validation checks; duplicated not-found test indicates conservative coverage.

### FILE: `sources/virtualization-containers/moby/client/config_list.go`
- **Purpose:** Lists Swarm configs with filters.
- **Key symbols/config:** `ConfigListOptions.Filters`, `Filters.updateURLValues`, decode `[]swarm.Config`.
- **Deps/integration/risk/study:** Integrates reusable filter abstraction; risk minimal, mostly query construction fidelity.

### FILE: `sources/virtualization-containers/moby/client/config_list_test.go`
- **Purpose:** Validates filter query encoding and decode behavior.
- **Key symbols/config:** expected `filters` JSON string checks.
- **Deps/integration/risk/study:** Important contract test for serialized filters ordering/content assumptions.

### FILE: `sources/virtualization-containers/moby/client/config_remove.go`
- **Purpose:** Removes Swarm config by ID.
- **Key symbols/config:** `trimID`, DELETE `/configs/{id}`.
- **Deps/integration/risk/study:** Simple wrapper; risk low aside from API error mapping reliance.

### FILE: `sources/virtualization-containers/moby/client/config_remove_test.go`
- **Purpose:** Tests remove success and invalid/internal error paths.
- **Key symbols/config:** URL method assertions; trimID empty-whitespace checks.
- **Deps/integration/risk/study:** Adequate smoke coverage.

### FILE: `sources/virtualization-containers/moby/client/config_update.go`
- **Purpose:** Updates Swarm config with version guard.
- **Key symbols/config:** query `version`, POST `/configs/{id}/update`, `ConfigUpdateOptions`.
- **Deps/integration/risk/study:** Depends on swarm versioning semantics; risk if caller forgets correct version (optimistic concurrency failures).

### FILE: `sources/virtualization-containers/moby/client/config_update_test.go`
- **Purpose:** Tests update endpoint call and error mapping.
- **Key symbols/config:** path assertion, invalid ID checks.
- **Deps/integration/risk/study:** Basic behavior only; doesn’t validate version query value.

### FILE: `sources/virtualization-containers/moby/client/container_attach.go`
- **Purpose:** Attaches hijacked stream to container stdio/log streams.
- **Key symbols/config:** `ContainerAttachOptions`, `postHijacked`, multiplexed stream docs (`stdcopy` format).
- **Deps/integration/risk/study:** Integrates interactive session/log streaming. Risk: caller must close hijacked conn and demux correctly; misuse causes leaks/garbled IO.

### FILE: `sources/virtualization-containers/moby/client/container_commit.go`
- **Purpose:** Commits container state into image.
- **Key symbols/config:** `ContainerCommitOptions`, reference parsing/normalization, digest-reference rejection, POST `/commit`.
- **Deps/integration/risk/study:** Depends on `distribution/reference` and container types; integration point for image workflow. Risks: invalid reference handling, pause semantics confusion.

### FILE: `sources/virtualization-containers/moby/client/container_commit_test.go`
- **Purpose:** Tests commit query mapping and error handling.
- **Key symbols/config:** asserts repo/tag/comment/author/changes/pause params.
- **Deps/integration/risk/study:** Good query contract checks; doesn’t cover digest-ref rejection path.

### FILE: `sources/virtualization-containers/moby/client/container_copy.go`
- **Purpose:** Implements stat/copy in/out via archive endpoints.
- **Key symbols/config:** `ContainerStatPath`, `CopyToContainer`, `CopyFromContainer`, `X-Docker-Container-Path-Stat` base64 JSON decoder.
- **Deps/integration/risk/study:** Central filesystem transfer integration with tar streams. Risks: header decode failures, caller responsibility for tar correctness and closing streams, path normalization assumptions.

### FILE: `sources/virtualization-containers/moby/client/container_copy_test.go`
- **Purpose:** Covers stat/copy success, not-found/internal errors, no-header failures, empty-response behavior.
- **Key symbols/config:** validates query flags (`noOverwriteDirNonDir`), content and header decode.
- **Deps/integration/risk/study:** Strong practical coverage of archive API edge behavior.

### FILE: `sources/virtualization-containers/moby/client/container_create.go`
- **Purpose:** Creates containers with image/config validation and capability normalization.
- **Key symbols/config:** `ContainerCreate`, `formatPlatform`, `normalizeCapabilities`, `normalizeCap`.
- **Deps/integration/risk/study:** Core lifecycle operation; integrates host/network/platform options. Risks: capability normalization without validation, image field dual-source ambiguity handled via explicit error.

### FILE: `sources/virtualization-containers/moby/client/container_create_opts.go`
- **Purpose:** Option/result structs for container create API.
- **Key symbols/config:** `ContainerCreateOptions` (`Config`, `HostConfig`, `NetworkingConfig`, `Platform`, `Name`, `Image` shortcut), `ContainerCreateResult`.
- **Deps/integration/risk/study:** DTO layer shaping call ergonomics; risk is user confusion between `Image` and `Config.Image` mitigated in implementation.

### FILE: `sources/virtualization-containers/moby/client/container_create_test.go`
- **Purpose:** Validates create validation rules, query/body behavior, capability normalization, connection regression.
- **Key symbols/config:** checks dual-image error, name query, AutoRemove payload, cap canonicalization.
- **Deps/integration/risk/study:** High-value spec for create semantics.

### FILE: `sources/virtualization-containers/moby/client/container_diff.go`
- **Purpose:** Retrieves filesystem changes for container.
- **Key symbols/config:** GET `/containers/{id}/changes`, decode `[]container.FilesystemChange`.
- **Deps/integration/risk/study:** Useful for audit/debug tools; low complexity wrapper.

### FILE: `sources/virtualization-containers/moby/client/container_diff_opts.go`
- **Purpose:** Defines options/result types for diff operation.
- **Key symbols/config:** `ContainerDiffOptions` placeholder, `ContainerDiffResult.Changes`.
- **Deps/integration/risk/study:** Future-proof API shape; currently no options.

### FILE: `sources/virtualization-containers/moby/client/container_diff_test.go`
- **Purpose:** Tests diff endpoint and decode, plus error/ID validation.
- **Key symbols/config:** expected change kinds and paths.
- **Deps/integration/risk/study:** Straightforward behavioral coverage.

### FILE: `sources/virtualization-containers/moby/client/container_exec.go`
- **Purpose:** Implements exec lifecycle: create/start/attach/inspect and console sizing validation.
- **Key symbols/config:** `ExecCreateOptions`, `ExecStartOptions`, `ExecAttachOptions`, `ExecInspectResult`, `getConsoleSize`.
- **Deps/integration/risk/study:** Integrates remote command execution/hijacked IO. Risks: TTY/console-size mismatch errors, caller stream handling responsibilities, partial inspect projection (TODO notes subset).

### FILE: `sources/virtualization-containers/moby/client/container_exec_test.go`
- **Purpose:** Tests exec operations, request mapping, console-size validation, connection regression.
- **Key symbols/config:** ensures invalid console size without TTY errors before request.
- **Deps/integration/risk/study:** Good functional coverage; attach path not deeply exercised here.

### FILE: `sources/virtualization-containers/moby/client/container_export.go`
- **Purpose:** Streams container filesystem export as `io.ReadCloser`.
- **Key symbols/config:** GET `/containers/{id}/export`, wraps body with `newCancelReadCloser`.
- **Deps/integration/risk/study:** Integration for backup/export flows. Risk: large stream handling and caller close discipline.

### FILE: `sources/virtualization-containers/moby/client/container_export_test.go`
- **Purpose:** Tests export success and error/ID validation.
- **Key symbols/config:** response body read assertion.
- **Deps/integration/risk/study:** Basic smoke coverage.

### FILE: `sources/virtualization-containers/moby/client/container_inspect.go`
- **Purpose:** Inspects container and returns typed + raw JSON.
- **Key symbols/config:** `ContainerInspectOptions.Size`, GET `/containers/{id}/json`, `decodeWithRaw`.
- **Deps/integration/risk/study:** Core metadata retrieval path. Risk: size calculation can be expensive (documented).

### FILE: `sources/virtualization-containers/moby/client/container_inspect_test.go`
- **Purpose:** Tests inspect success, invalid ID, not-found/internal errors.
- **Key symbols/config:** validates decoded fields.
- **Deps/integration/risk/study:** Comprehensive for base behavior.

### FILE: `sources/virtualization-containers/moby/client/container_kill.go`
- **Purpose:** Sends kill signal to container.
- **Key symbols/config:** `ContainerKillOptions.Signal`, POST `/containers/{id}/kill`.
- **Deps/integration/risk/study:** Lifecycle control primitive. Risk: no client-side signal validation.

### FILE: `sources/virtualization-containers/moby/client/container_kill_test.go`
- **Purpose:** Verifies signal query propagation and error mappings.
- **Key symbols/config:** checks `signal` query.
- **Deps/integration/risk/study:** Good request contract test.

### FILE: `sources/virtualization-containers/moby/client/container_list.go`
- **Purpose:** Lists containers with options and filter encoding.
- **Key symbols/config:** `ContainerListOptions` (`Size`, `All`, `Limit`, `Filters`), deprecated non-functional fields retained for compatibility.
- **Deps/integration/risk/study:** High-traffic listing call; integration with filter abstraction. Risk: deprecated fields silently ignored may surprise callers.

### FILE: `sources/virtualization-containers/moby/client/container_list_test.go`
- **Purpose:** Ensures option-to-query behavior, especially deprecated-field no-op and filter encoding.
- **Key symbols/config:** table-driven expected `url.Values`.
- **Deps/integration/risk/study:** Defines canonical query behavior.

### FILE: `sources/virtualization-containers/moby/client/container_logs.go`
- **Purpose:** Streams container logs with time/filter options.
- **Key symbols/config:** `ContainerLogsOptions`, timestamp parsing (`timestamp.GetTimestamp`), tail special handling (`""`/`all` omitted), GET `/containers/{id}/logs`.
- **Deps/integration/risk/study:** Integrates with log collection tooling and stdcopy demux patterns. Risks: invalid time parsing errors, stream processing/close responsibilities.

### FILE: `sources/virtualization-containers/moby/client/container_logs_example_test.go`
- **Purpose:** Example for bounded-time log streaming.
- **Key symbols/config:** context timeout, `ContainerLogs`, `io.Copy`.
- **Deps/integration/risk/study:** Demonstrates practical stream consumption pattern.

### FILE: `sources/virtualization-containers/moby/client/container_logs_test.go`
- **Purpose:** Tests logs query mapping, timestamp validation, tail semantics, error mappings.
- **Key symbols/config:** invalid `since`/`until` checks; `tail=all` omission behavior.
- **Deps/integration/risk/study:** Strong contract/spec for logs option translation.

### FILE: `sources/virtualization-containers/moby/client/container_pause.go`
- **Purpose:** Pauses container process.
- **Key symbols/config:** POST `/containers/{id}/pause`.
- **Deps/integration/risk/study:** Minimal wrapper; risk low.

### FILE: `sources/virtualization-containers/moby/client/container_pause_test.go`
- **Purpose:** Tests pause endpoint and internal-error mapping.
- **Key symbols/config:** path/method assertion.
- **Deps/integration/risk/study:** Basic coverage.

### FILE: `sources/virtualization-containers/moby/client/container_prune.go`
- **Purpose:** Prunes unused containers and decodes prune report.
- **Key symbols/config:** `ContainerPruneOptions.Filters`, POST `/containers/prune`.
- **Deps/integration/risk/study:** Cleanup integration for housekeeping. Risk: decode error wrapping is non-idiomatic capitalization/message style.

### FILE: `sources/virtualization-containers/moby/client/container_prune_test.go`
- **Purpose:** Tests prune filter serialization and report decoding.
- **Key symbols/config:** expected query keys include legacy `until/filter/filters` checks.
- **Deps/integration/risk/study:** Useful for compatibility behavior; highlights historical query-key expectations.

### FILE: `sources/virtualization-containers/moby/client/container_remove.go`
- **Purpose:** Removes container with optional force/volumes/links.
- **Key symbols/config:** `ContainerRemoveOptions`, DELETE `/containers/{id}`, query `v`, `link`, `force`.
- **Deps/integration/risk/study:** Core cleanup operation; risk minimal beyond option misuse.

### FILE: `sources/virtualization-containers/moby/client/container_remove_test.go`
- **Purpose:** Tests remove query mapping and error/not-found handling.
- **Key symbols/config:** asserts query flags presence/absence.
- **Deps/integration/risk/study:** Good option contract coverage.

### FILE: `sources/virtualization-containers/moby/client/container_rename.go`
- **Purpose:** Renames container with local new-name validation.
- **Key symbols/config:** trims `NewName`, rejects blank or bare `/`, POST `/containers/{id}/rename`.
- **Deps/integration/risk/study:** Adds client-side compatibility guard for older daemons. Risk: may reject edge names daemon might otherwise accept.

### FILE: `sources/virtualization-containers/moby/client/container_rename_test.go`
- **Purpose:** Tests rename success and error/invalid-ID paths.
- **Key symbols/config:** query `name` assertion.
- **Deps/integration/risk/study:** Does not explicitly test blank `NewName` validation branch.

### FILE: `sources/virtualization-containers/moby/client/container_resize.go`
- **Purpose:** Resizes container and exec TTY dimensions.
- **Key symbols/config:** `ContainerResizeOptions`, `ExecResizeOptions`, query params `h`,`w`.
- **Deps/integration/risk/study:** Shared TTY control integration. Risk: uses `uint` while backend expects `uint32` (FIXME); potential oversized values.

### FILE: `sources/virtualization-containers/moby/client/container_resize_test.go`
- **Purpose:** Tests resize for container/exec including extreme integer values.
- **Key symbols/config:** verifies query string conversion for zero/large values.
- **Deps/integration/risk/study:** Captures current permissive behavior around large widths/heights.

### FILE: `sources/virtualization-containers/moby/client/container_restart.go`
- **Purpose:** Restarts container with optional signal and timeout.
- **Key symbols/config:** `ContainerRestartOptions`, query `signal`, `t`.
- **Deps/integration/risk/study:** Lifecycle control integration. Risk: timeout semantics depend on daemon interpretation.

### FILE: `sources/virtualization-containers/moby/client/container_restart_test.go`
- **Purpose:** Tests restart query mapping, input validation, connection regression.
- **Key symbols/config:** checks `SIGKILL` and timeout query.
- **Deps/integration/risk/study:** Good regression coverage for negotiation vs connection errors.

### FILE: `sources/virtualization-containers/moby/client/container_start.go`
- **Purpose:** Starts container; supports checkpoint restore parameters.
- **Key symbols/config:** `ContainerStartOptions` (`CheckpointID`, `CheckpointDir`), POST `/containers/{id}/start`.
- **Deps/integration/risk/study:** Start/restore integration. Risk: only passes params; no checkpoint validation.

### FILE: `sources/virtualization-containers/moby/client/container_start_test.go`
- **Purpose:** Tests start endpoint behavior and query mapping.
- **Key symbols/config:** optional body parse if JSON content-type; checkpoint query assertion.
- **Deps/integration/risk/study:** Practical endpoint contract check.

### FILE: `sources/virtualization-containers/moby/client/container_stats.go`
- **Purpose:** Retrieves one-shot or streaming container stats.
- **Key symbols/config:** `ContainerStatsOptions` (`Stream`, `IncludePreviousSample`), query `stream`, `one-shot`.
- **Deps/integration/risk/study:** Monitoring integration point. Risks: subtle daemon-version behavior for `stream`/`one-shot`, long-lived stream resource management.

### FILE: `sources/virtualization-containers/moby/client/container_stats_test.go`
- **Purpose:** Tests stats stream query behavior and decode.
- **Key symbols/config:** verifies `stream=true/false` query.
- **Deps/integration/risk/study:** Coverage is basic; does not deeply test `IncludePreviousSample`.

### FILE: `sources/virtualization-containers/moby/client/container_stop.go`
- **Purpose:** Stops container gracefully with optional signal/timeout.
- **Key symbols/config:** `ContainerStopOptions`, query `signal`, `t`, semantics for nil/negative/zero timeout documented.
- **Deps/integration/risk/study:** Lifecycle stop primitive. Risk: semantics differ by daemon version/runtime environment.

### FILE: `sources/virtualization-containers/moby/client/container_stop_test.go`
- **Purpose:** Tests stop request mapping, invalid-ID/internal errors, connection regression.
- **Key symbols/config:** asserts signal+timeout query propagation.
- **Deps/integration/risk/study:** Good functional regression set.

### FILE: `sources/virtualization-containers/moby/client/container_top.go`
- **Purpose:** Returns process list inside container.
- **Key symbols/config:** `ContainerTopOptions.Arguments`, query `ps_args`, decode `container.TopResponse`.
- **Deps/integration/risk/study:** Useful for debugging/process introspection. Risk: argument joining as space-separated string may be shell/daemon dependent.

### FILE: `sources/virtualization-containers/moby/client/container_top_test.go`
- **Purpose:** Tests top query argument serialization and decode.
- **Key symbols/config:** expected `ps_args` and process/title outputs.
- **Deps/integration/risk/study:** Basic endpoint contract coverage.

### FILE: `sources/virtualization-containers/moby/client/container_unpause.go`
- **Purpose:** Resumes paused container.
- **Key symbols/config:** POST `/containers/{id}/unpause`.
- **Deps/integration/risk/study:** Minimal lifecycle wrapper; low risk.

### FILE: `sources/virtualization-containers/moby/client/container_unpause_test.go`
- **Purpose:** Tests unpause success and invalid/internal errors.
- **Key symbols/config:** method/path assertion.
- **Deps/integration/risk/study:** Standard coverage.

### FILE: `sources/virtualization-containers/moby/client/container_update.go`
- **Purpose:** Updates container resources/restart policy.
- **Key symbols/config:** `ContainerUpdateOptions` pointers mapped into `container.UpdateConfig`, decode warnings.
- **Deps/integration/risk/study:** Runtime reconfiguration integration. Risk: partial update semantics rely on pointer nil/non-nil correctness.

### FILE: `sources/virtualization-containers/moby/client/container_update_test.go`
- **Purpose:** Tests update endpoint call and error mapping.
- **Key symbols/config:** validates request acceptance for resources + restart policy.
- **Deps/integration/risk/study:** Basic integration check.

### FILE: `sources/virtualization-containers/moby/client/container_wait.go`
- **Purpose:** Async wait API returning channels for wait result/errors, with proxy-interrupt error recovery.
- **Key symbols/config:** `ContainerWaitOptions.Condition`, `ContainerWaitResult{Result,Error}`, goroutine decoding logic with `io.TeeReader`, 2KiB message limit.
- **Deps/integration/risk/study:** Important synchronization primitive for lifecycle orchestration. Risks: channel usage patterns (caller must read), proxy plaintext interruptions, potential goroutine lifetime tied to response stream.

### FILE: `sources/virtualization-containers/moby/client/container_wait_example_test.go`
- **Purpose:** Example usage with timeout context and wait condition.
- **Key symbols/config:** `WaitConditionNotRunning`, reading from `wait.Error`.
- **Deps/integration/risk/study:** Shows canonical wait invocation pattern.

### FILE: `sources/virtualization-containers/moby/client/container_wait_test.go`
- **Purpose:** Extensive tests for wait success/errors, proxy interruption, long-error truncation, and low-level reader failures.
- **Key symbols/config:** regression tests for connection errors and JSON syntax fallback behavior.
- **Deps/integration/risk/study:** High-value reliability spec for complex async/error handling path.

### FILE: `sources/virtualization-containers/moby/client/distribution_inspect.go`
- **Purpose:** Inspects registry distribution metadata for image reference.
- **Key symbols/config:** `DistributionInspectOptions.EncodedRegistryAuth`, optional `registry.AuthHeader`, GET `/distribution/{ref}/json`.
- **Deps/integration/risk/study:** Integrates registry metadata resolution with optional auth. Risks: empty ref treated as not found; auth header handling must avoid leaks.

### FILE: `sources/virtualization-containers/moby/client/distribution_inspect_test.go`
- **Purpose:** Verifies empty imageRef short-circuits as not-found without request.
- **Key symbols/config:** mock expects no request.
- **Deps/integration/risk/study:** Focused validation of input guard.

### FILE: `sources/virtualization-containers/moby/client/envvars.go`
- **Purpose:** Defines environment variable constants and security-focused docs.
- **Key symbols/config:** `EnvOverrideHost`, `EnvOverrideAPIVersion`, `EnvOverrideCertPath`, `EnvTLSVerify`.
- **Deps/integration/risk/study:** Shared config contract across options. Risk: insecure TLS settings if misused; docs explicitly warn about daemon attack surface.

### FILE: `sources/virtualization-containers/moby/client/errors.go`
- **Purpose:** Error typing/mapping utilities for connection failures, not-found objects, HTTP status mapping, version requirement checks.
- **Key symbols/config:** `errConnectionFailed`, `IsErrConnectionFailed`, `httpErrorFromStatusCode`, `requiresVersion`.
- **Deps/integration/risk/study:** Central to consistent error semantics and `cerrdefs` compatibility. Risk: ambiguous mapping for unusual status codes or non-JSON daemon/proxy errors.

### FILE: `sources/virtualization-containers/moby/client/filters.go`
- **Purpose:** Generic filter map abstraction and query serialization.
- **Key symbols/config:** `type Filters map[string]map[string]bool`, `Add`, `Clone`, `updateURLValues`.
- **Deps/integration/risk/study:** Reused across list/prune/search APIs. Risk: `updateURLValues` panics on marshal failure (expected impossible for builtin map contents).

### FILE: `sources/virtualization-containers/moby/client/filters_test.go`
- **Purpose:** Tests filter add/dedup, URL update behavior, deep clone isolation.
- **Key symbols/config:** confirms empty filters remove query key.
- **Deps/integration/risk/study:** Defines stable behavior for many endpoint query encodings.

### FILE: `sources/virtualization-containers/moby/client/go.mod`
- **Purpose:** Module metadata and direct/indirect dependency declarations.
- **Key symbols/config:** module `github.com/moby/moby/client`, `go 1.24`, key deps (`moby/api`, `errdefs`, `go-connections`, OTel).
- **Deps/integration/risk/study:** Sets build/runtime compatibility and dependency graph. Risk: API/version skew with daemon expectations; study `moby/api` version alignment.

### FILE: `sources/virtualization-containers/moby/client/go.sum`
- **Purpose:** Integrity lockfile for module dependency checksums.
- **Key symbols/config:** checksums for direct and transitive modules.
- **Deps/integration/risk/study:** Supports reproducible and tamper-evident dependency resolution. Risk: stale or unexpected checksum drift indicates supply-chain or dependency-change event; monitor in reviews.

