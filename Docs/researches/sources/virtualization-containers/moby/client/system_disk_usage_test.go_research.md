# Research: sources/virtualization-containers/moby/client/system_disk_usage_test.go

Source group: `group-032345-0a559dc78062`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/client/system_disk_usage.go`
- **Purpose:** Implements `Client.DiskUsage` with typed options/result wrappers for `/system/df`, including API-version fallback for pre-`1.52`.
- **Key symbols/config:** `DiskUsageOptions` (`Containers`, `Images`, `BuildCache`, `Volumes`, `Verbose`), `DiskUsageResult` and per-object usage structs; legacy converters (`imageDiskUsageFromLegacyAPI`, etc.).
- **Dependencies:** `cli.get`, `ensureReaderClosed`, `versions.LessThan`, API types (`system`, `image`, `container`, `build`, `volume`), `slices.Clone`.
- **Integration role:** Normalizes daemon response shape differences into one stable client-facing result model.
- **Risks:** Legacy reclaimable/active calculations are heuristic and depend on sentinel values (`-1`, missing usage data); `Verbose` controls whether item slices are populated, so callers must not assume `Items` is present.
- **Study notes:** Good example of backward compatibility pattern: version gate + legacy decode path + canonical internal result.

## FILE: `sources/virtualization-containers/moby/client/system_disk_usage_test.go`
- **Purpose:** Verifies disk-usage request URL/query construction, error mapping, and legacy response handling.
- **Key symbols/config:** `TestDiskUsageWithOptions` checks multi-`type` query ordering and `verbose=1`; legacy path pinned to API `1.51`.
- **Dependencies:** mock client helpers (`WithMockClient`, `mockJSONResponse`, `assertRequestWithQuery`), `gotest.tools`, `cerrdefs`.
- **Integration role:** Locks client contract for modern and legacy daemon compatibility.
- **Risks:** Coverage is strong on query behavior and image legacy math, but does not deeply validate container/build-cache/volume legacy edge cases in this file.
- **Study notes:** Test cases document expected semantics for reclaimable values and container-count interpretation.

## FILE: `sources/virtualization-containers/moby/client/system_events.go`
- **Purpose:** Streams daemon events via `/events` with filter/since/until query support.
- **Key symbols/config:** `EventsListOptions`, `EventsResult{Messages, Err}`, `buildEventsQueryParams`; Accept headers prefer JSON Lines, then NDJSON, then JSON sequence.
- **Dependencies:** `cli.get`, `internal.NewJSONStreamDecoder`, `timestamp.GetTimestamp`, `Filters.updateURLValues`.
- **Integration role:** Long-lived event subscription API with context-driven cancellation.
- **Risks:** `messages` channel is never closed; consumers must rely on `Err` channel termination. Any decoder error halts stream immediately.
- **Study notes:** `started` channel synchronizes early query/request errors so caller can read `Err` promptly.

## FILE: `sources/virtualization-containers/moby/client/system_events_test.go`
- **Purpose:** Tests option-parse errors, server errors, and stream consumption for `Events`.
- **Key symbols/config:** invalid timestamp checks (`Since`/`Until`), filter JSON query assertion, expected event IDs.
- **Dependencies:** mock HTTP transport, `gotest.tools`, `cerrdefs`, `events` types.
- **Integration role:** Guards behavior of asynchronous API and filter serialization.
- **Risks:** Mock stream writes concatenated JSON objects without delimiters; decoder currently tolerates this, but format assumptions are subtle.
- **Study notes:** Event loop pattern in test shows intended consumer usage: select on `Err` and `Messages`.

## FILE: `sources/virtualization-containers/moby/client/system_info.go`
- **Purpose:** Wraps `/info` into `Client.Info`.
- **Key symbols/config:** `InfoOptions` (placeholder), `SystemInfoResult{Info system.Info}`.
- **Dependencies:** `cli.get`, `ensureReaderClosed`, `encoding/json`, `system.Info`.
- **Integration role:** Provides typed daemon capability/state snapshot to higher-level callers.
- **Risks:** Error text uses generic `%v` formatting; no partial decode handling.
- **Study notes:** Pattern mirrors other simple GET endpoints: call, decode, return typed wrapper.

## FILE: `sources/virtualization-containers/moby/client/system_info_test.go`
- **Purpose:** Validates `Info` success and failure paths, including newer `DiscoveredDevices` field decode.
- **Key symbols/config:** server error mapping, invalid JSON handling, field assertions.
- **Dependencies:** mock helpers, `cerrdefs`, `gotest.tools`, `system.Info`.
- **Integration role:** Prevents regressions when API struct grows.
- **Risks:** Does not inspect request query/headers beyond path/method.
- **Study notes:** `DiscoveredDevices` test confirms forward-compatible decode of nested slices.

## FILE: `sources/virtualization-containers/moby/client/task_inspect.go`
- **Purpose:** Implements task inspect (`GET /tasks/{id}`) with raw JSON capture.
- **Key symbols/config:** `TaskInspectOptions`, `TaskInspectResult{Task, Raw}`, `trimID`, `decodeWithRaw`.
- **Dependencies:** `swarm.Task`, shared helpers in `utils.go`.
- **Integration role:** Supplies both typed and raw representations for consumers needing unknown fields.
- **Risks:** No explicit `defer ensureReaderClosed`; relies on `decodeWithRaw` for closure.
- **Study notes:** Raw payload retention is useful for debugging/version skew.

## FILE: `sources/virtualization-containers/moby/client/task_inspect_test.go`
- **Purpose:** Tests internal error mapping, empty-ID validation, and happy path for task inspect.
- **Key symbols/config:** `cerrdefs.IsInvalidArgument` checks for blank/whitespace IDs.
- **Dependencies:** mock client, `swarm.Task`, `gotest.tools`.
- **Integration role:** Locks ID hygiene and endpoint path contract.
- **Risks:** Does not assert `Raw` content presence.
- **Study notes:** Demonstrates `trimID` behavior reused across multiple APIs.

## FILE: `sources/virtualization-containers/moby/client/task_list.go`
- **Purpose:** Lists swarm tasks with filter support.
- **Key symbols/config:** `TaskListOptions{Filters}`, `TaskListResult{Items}`.
- **Dependencies:** `Filters.updateURLValues`, `cli.get`, JSON decode into `[]swarm.Task`.
- **Integration role:** Thin typed wrapper around `/tasks`.
- **Risks:** Returns decoder error directly without context; assumes response always array.
- **Study notes:** Consistent “options/result struct” API style across client package.

## FILE: `sources/virtualization-containers/moby/client/task_list_test.go`
- **Purpose:** Verifies task list error mapping and filter query serialization.
- **Key symbols/config:** expected `"filters"` JSON strings for empty and label cases.
- **Dependencies:** mocks, `swarm.Task`, `cerrdefs`, `gotest.tools`.
- **Integration role:** Ensures compatibility with daemon filter contract.
- **Risks:** Only asserts length of returned tasks, not item content.
- **Study notes:** Empty filters expected as empty string, not omitted key.

## FILE: `sources/virtualization-containers/moby/client/task_logs.go`
- **Purpose:** Fetches task log stream (`/tasks/{id}/logs`) with standard log options.
- **Key symbols/config:** `TaskLogsOptions` flags (`stdout`, `stderr`, `since`, `timestamps`, `details`, `follow`, `tail`), `newCancelReadCloser`.
- **Dependencies:** `timestamp.GetTimestamp`, `cli.get`, `io.ReadCloser` wrapper.
- **Integration role:** Streaming API primitive for swarm task logs with auto-close on context cancel.
- **Risks:** `Until` option exists but is never applied to query (likely bug/feature gap); no `trimID` validation for `taskID`.
- **Study notes:** TODO notes indicate stream-format docs and CLI utility consolidation are pending.

## FILE: `sources/virtualization-containers/moby/client/utils.go`
- **Purpose:** Shared helper utilities for ID/version validation, platform encoding, raw decode, and context-cancelable read closers.
- **Key symbols/config:** `trimID`, `parseAPIVersion`, `parseMajorMinor`, `encodePlatforms`, `decodeWithRaw`, `newCancelReadCloser`.
- **Dependencies:** `cerrdefs`, `ocispec.Platform`, `sync.OnceValue`, `context.AfterFunc`.
- **Integration role:** Core correctness layer reused by many endpoint wrappers.
- **Risks:** `parseMajorMinor` rejects `"vX.Y"` while `parseAPIVersion` strips `v` for emptiness check first; subtle behavior can confuse callers if reused inconsistently.
- **Study notes:** `decodeWithRaw` tees body into buffer to return exact raw payload while decoding typed struct.

## FILE: `sources/virtualization-containers/moby/client/utils_test.go`
- **Purpose:** Tests platform JSON encoding/dedup behavior and cancel-read-closer race safety.
- **Key symbols/config:** exact JSON string expectations for `ocispec.Platform`; 1000-iteration cancellation race smoke test.
- **Dependencies:** `gotest.tools`, `context`, `io`.
- **Integration role:** Protects serialization stability and cancellation wrapper robustness.
- **Risks:** Race test is probabilistic; no explicit data-race detector enforcement in-file.
- **Study notes:** Dedup is based on marshaled JSON string equality/order.

## FILE: `sources/virtualization-containers/moby/client/version.go`
- **Purpose:** Implements server version endpoint wrapper (`/version`) with stable client-facing result type.
- **Key symbols/config:** `ServerVersionResult`, nested `PlatformInfo`, mapping from `system.VersionResponse`.
- **Dependencies:** `cli.get`, `ensureReaderClosed`, `system` types, JSON decode.
- **Integration role:** Normalizes daemon version metadata for negotiation/diagnostics.
- **Risks:** Passes through deprecated `Experimental` field (explicitly acknowledged by lint suppression).
- **Study notes:** Clear example of translating API type into package-specific output contract.

## FILE: `sources/virtualization-containers/moby/client/volume_create.go`
- **Purpose:** Creates volumes via `POST /volumes/create`.
- **Key symbols/config:** `VolumeCreateOptions`, mapped into `volume.CreateRequest`; supports `ClusterVolumeSpec`.
- **Dependencies:** `cli.post`, `ensureReaderClosed`, `volume` types.
- **Integration role:** Entry point for both local and cluster volume creation.
- **Risks:** No client-side validation of option combinations; daemon enforces constraints.
- **Study notes:** Straight passthrough wrapper with typed result container.

## FILE: `sources/virtualization-containers/moby/client/volume_create_test.go`
- **Purpose:** Tests create-volume server error mapping and basic successful decode.
- **Key symbols/config:** confirms POST path and response fields (`Name`, `Driver`, `Mountpoint`).
- **Dependencies:** mocks, `cerrdefs`, `gotest.tools`, `volume`.
- **Integration role:** Ensures request routing and decode path integrity.
- **Risks:** Does not verify request body payload contents (`DriverOpts`, etc.).
- **Study notes:** Good minimal contract test; payload validation would strengthen it.

## FILE: `sources/virtualization-containers/moby/client/volume_inspect.go`
- **Purpose:** Inspects a volume by ID/name, returning typed object plus raw JSON.
- **Key symbols/config:** `VolumeInspectResult{Volume, Raw}`, `trimID`, `decodeWithRaw`.
- **Dependencies:** `cli.get`, `volume.Volume`, shared utils.
- **Integration role:** Read path for detailed volume metadata, including future-field tolerance via `Raw`.
- **Risks:** URL path uses raw ID after trim, no escaping shown.
- **Study notes:** Same inspect pattern as tasks/services: validate ID early, decode with raw capture.

## FILE: `sources/virtualization-containers/moby/client/volume_inspect_test.go`
- **Purpose:** Covers inspect error mapping (`500`, `404`), empty-ID validation, and successful object decode.
- **Key symbols/config:** explicit invalid-argument checks for blank IDs.
- **Dependencies:** mocks, `cerrdefs`, `volume`, `gotest.tools`.
- **Integration role:** Prevents regressions in ID sanitization and not-found mapping.
- **Risks:** No assertions for `Raw` bytes.
- **Study notes:** Distinguishes transport/status errors from local validation errors.

## FILE: `sources/virtualization-containers/moby/client/volume_list.go`
- **Purpose:** Lists volumes with filter support and warnings passthrough.
- **Key symbols/config:** `VolumeListOptions{Filters}`, `VolumeListResult{Items, Warnings}`.
- **Dependencies:** `cli.get`, `Filters.updateURLValues`, `volume.ListResponse`.
- **Integration role:** Main inventory API for volume management workflows.
- **Risks:** If daemon schema changes, direct decode into `ListResponse` may drop unknowns silently.
- **Study notes:** Preserves daemon `Warnings`, which callers should surface to users.

## FILE: `sources/virtualization-containers/moby/client/volume_list_test.go`
- **Purpose:** Verifies filter serialization for multiple cases and successful list decode.
- **Key symbols/config:** checks `dangling` true/false and multi-label filter JSON.
- **Dependencies:** mocks, `volume`, `cerrdefs`, `gotest.tools`.
- **Integration role:** Keeps filter wire format stable.
- **Risks:** Only checks count of returned volumes; warnings not asserted.
- **Study notes:** Empty filter expected as empty `filters` value.

## FILE: `sources/virtualization-containers/moby/client/volume_prune.go`
- **Purpose:** Prunes unused volumes (`POST /volumes/prune`) with `All` convenience option.
- **Key symbols/config:** `VolumePruneOptions{All, Filters}`, conflict check if both `All` and `filters["all"]` supplied, returns `volume.PruneReport`.
- **Dependencies:** `cerrdefs` invalid-argument, `Filters.updateURLValues`, JSON decode.
- **Integration role:** Adds safety/policy logic before daemon prune call.
- **Risks:** Error message says conflict between `"all"` and `"all" filter` (accurate but awkward wording); mutates `options.Filters` copy in function scope only.
- **Study notes:** Good pattern for reconciling shorthand flag with explicit filter map.

## FILE: `sources/virtualization-containers/moby/client/volume_prune_test.go`
- **Purpose:** Validates prune option combinations, filter query generation, and conflict error.
- **Key symbols/config:** cases for empty, explicit `all` filter, `All` flag, label filters, combined filters, conflict.
- **Dependencies:** mocks, `volume.PruneReport`, `cerrdefs`, `gotest.tools`.
- **Integration role:** Documents intended contract between `All` and `Filters`.
- **Risks:** Does not assert returned report values in non-error cases (only call success).
- **Study notes:** Conflict case ensures client-side guard runs before HTTP request expectation matters.

## FILE: `sources/virtualization-containers/moby/client/volume_remove.go`
- **Purpose:** Deletes a volume (`DELETE /volumes/{id}`), optionally forced.
- **Key symbols/config:** `VolumeRemoveOptions{Force}` -> query `force=1`; `trimID` validation.
- **Dependencies:** `cli.delete`, `ensureReaderClosed`, URL query utilities.
- **Integration role:** Destructive volume lifecycle operation with local input validation.
- **Risks:** No returned payload parsing; relies fully on status/error mapping.
- **Study notes:** Minimal API footprint with extensible empty result struct.

## FILE: `sources/virtualization-containers/moby/client/volume_remove_test.go`
- **Purpose:** Tests remove error paths, invalid IDs, connection-failure regression, and force query behavior.
- **Key symbols/config:** regression for docker/cli#4890 ensuring network errors aren’t masked by API version negotiation.
- **Dependencies:** live host test path (`tcp://no-such-host.invalid`), mocks, `cerrdefs`, `gotest.tools`.
- **Integration role:** Hardens client behavior under transport failures and validates query flag handling.
- **Risks:** Connection error test can be environment-sensitive but uses invalid TLD to minimize flakiness.
- **Study notes:** Valuable non-mock regression test for negotiation edge cases.

## FILE: `sources/virtualization-containers/moby/client/volume_update.go`
- **Purpose:** Updates cluster volume metadata (`PUT /volumes/{id}`) with optimistic concurrency version.
- **Key symbols/config:** `VolumeUpdateOptions{Version, Spec}`, query `version=<index>`.
- **Dependencies:** `swarm.Version.String()`, `volume.ClusterVolumeSpec`, `cli.put`, `trimID`.
- **Integration role:** Management-plane API for cluster volumes only.
- **Risks:** No local validation that `Spec` is non-nil or that version is set; daemon must reject invalid updates.
- **Study notes:** Query-based versioning indicates compare-and-swap semantics from swarm API.

## FILE: `sources/virtualization-containers/moby/client/volume_update_test.go`
- **Purpose:** Confirms error mapping, empty-ID validation, and version query propagation.
- **Key symbols/config:** expects `version=10` in raw query.
- **Dependencies:** mocks, `swarm.Version`, `cerrdefs`, `gotest.tools`.
- **Integration role:** Ensures update route wiring and concurrency parameter transmission.
- **Risks:** Does not validate request JSON body (`Spec`) content.
- **Study notes:** Focused test keeps contract around version query stable.

