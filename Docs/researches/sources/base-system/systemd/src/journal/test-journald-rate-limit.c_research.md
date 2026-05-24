# Research: sources/base-system/systemd/src/journal/test-journald-rate-limit.c

Source group: `group-008680-c6b4cdcbad20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/journal/journald-manager.c`
- Purpose: Core journald manager implementation for storage lifecycle, ingestion dispatch, rotation/vacuum/sync, socket/event wiring, signals, idle handling, and process metadata enrichment.
- Important symbols/configuration: `USER_JOURNALS_MAX`, `RECHECK_SPACE_USEC`, `DEFERRED_CLOSES_MAX`, `IDLE_TIMEOUT_USEC`, `FAILED_TO_WRITE_ENTRY_RATELIMIT`; key paths are runtime/system journal dirs and marker files (`flushed`, `rotated`, `synced`).
- Dependencies: Strongly coupled to `journal-file*`, `journald-{native,syslog,stream,sync,varlink,audit,kmsg}`, `sd-event`, `sd-varlink`, and storage/config helpers.
- Integration role: Central orchestrator called by all transport frontends; performs final `manager_dispatch_message_real()` path into journal files and optional forwarding socket.
- Risks: High complexity and many state transitions (`runtime_journal`/`system_journal` nullability, deferred-close ownership, rotation retry paths) make regressions likely; clock-jump and ENOSPC/EROFS recovery are sensitive.
- Study notes: Track write path (`manager_dispatch_message_real` → `manager_write_to_journal`), then storage mode transitions (`manager_system_journal_open`, `manager_flush_to_var`, `manager_relinquish_var`) and signal handlers.

## `sources/base-system/systemd/src/journal/journald-manager.h`
- Purpose: Defines `Manager` and related storage/seqnum structs, plus public manager APIs used across journald modules.
- Important symbols/configuration: `JournalStorageSpace`, `JournalStorage`, `SeqnumData`, `Manager`; I/O vector capacity constants (`N_IOVEC_*`) shape message assembly limits.
- Dependencies: Includes config, forward declarations, journal file types, ratelimit and list utilities.
- Integration role: Shared contract between all journald components; almost every module consumes `Manager*`.
- Risks: Struct is large and cross-cutting; adding fields impacts lifecycle (`manager_new/init/free`) and invariants.
- Study notes: Keep an internal map of `Manager` ownership fields (fds, event sources, caches, queues) to reason about cleanup correctness.

## `sources/base-system/systemd/src/journal/journald-native.c`
- Purpose: Parses native journald datagrams/memfd payloads, extracts metadata, forwards optionally, and dispatches entries for storage.
- Important symbols/configuration: `allow_object_pid()`, `manager_process_entry_meta()`, `manager_process_entry()`, `entry_size_max_by_ucred()`; `_TRANSPORT=journal` insertion.
- Dependencies: Uses client context, forwarding backends (`syslog/kmsg/console/wall`), SELinux labels, memfd sealing checks, and manager dispatch.
- Integration role: Bound to `/run/systemd/journal/socket` via `manager_open_native_socket`; invoked from manager datagram handler and FD-passing path.
- Risks: Parsing logic handles mixed text/binary framing and size caps; mistakes here can cause drop/accept policy bugs or memory pressure issues.
- Study notes: Pay attention to trust boundaries: root-only `OBJECT_PID`, unprivileged file-source restrictions, sealed vs unsealed memfd behavior.

## `sources/base-system/systemd/src/journal/journald-native.h`
- Purpose: Public interface for native message/file processing and native socket setup.
- Important symbols/configuration: `manager_process_native_message`, `manager_process_native_file`, `manager_open_native_socket`.
- Dependencies: Relies on shared `Manager` and forwarding types.
- Integration role: Imported by manager and other journald units needing native transport entry points.
- Risks: Thin API, but behavior is security-sensitive because it gates unprivileged client input.
- Study notes: Use with `manager_process_datagram()` call patterns to understand full ingress flow.

## `sources/base-system/systemd/src/journal/journald-rate-limit.c`
- Purpose: Implements per-group/per-priority adaptive rate limiting with suppression counting.
- Important symbols/configuration: `POOLS_MAX=5`, `GROUPS_MAX=2047`, `priority_map[]`, `JournalRateLimitGroup/Pool`, `burst_modulate()` by available disk space.
- Dependencies: Ordered hashmap, monotonic time, logarithm helper.
- Integration role: Called from `manager_dispatch_message()` (typically keyed by unit id) before storing logs.
- Risks: Group vacuum policy and pool reuse can affect fairness; wrong priority mapping changes suppression semantics.
- Study notes: Return contract is key: `0` suppress, `1` allow, `>1` allow plus “dropped before” count for suppression notice messages.

## `sources/base-system/systemd/src/journal/journald-rate-limit.h`
- Purpose: Header exposing ratelimit test API.
- Important symbols/configuration: `journal_ratelimit_test(...)`.
- Dependencies: Journald forward declarations, time/priority inputs from caller.
- Integration role: Used by manager dispatch path.
- Risks: API callers must pass sane priority values and storage availability for modulation.
- Study notes: Pair with `test-journald-rate-limit.c` to confirm expected behavior.

## `sources/base-system/systemd/src/journal/journald-socket.c`
- Purpose: Forwards journal entries to a configured external socket in Journal Export format.
- Important symbols/configuration: `manager_open_forward_socket()`, `must_serialize()`, `manager_forward_socket()`, `manager_reload_forward_socket()`.
- Dependencies: Socket address parsing/config from `JournalConfig`, iovec helpers, endian helpers.
- Integration role: Invoked from manager dispatch before local write; adds `__REALTIME_TIMESTAMP`/`__MONOTONIC_TIMESTAMP`.
- Risks: Binary-safe serialization must be correct; forwarding failures close socket and can silently reduce downstream observability.
- Study notes: Understand thresholding via `max_level_socket` and lazy reconnect strategy after write errors.

## `sources/base-system/systemd/src/journal/journald-socket.h`
- Purpose: Public forwarding-socket API.
- Important symbols/configuration: `manager_forward_socket`, `manager_reload_forward_socket`.
- Dependencies: `Manager`, `SocketAddress`, timestamp types.
- Integration role: Called mainly by manager core and config-reload paths.
- Risks: Minimal wrapper, but semantics affect external journal upload chains.
- Study notes: Read with `journald-config` option `ForwardToSocket`.

## `sources/base-system/systemd/src/journal/journald-stream.c`
- Purpose: Handles stdout/stderr stream transport, setup protocol, line framing, persistence/recovery, and per-line dispatch.
- Important symbols/configuration: `STDOUT_STREAMS_MAX`, setup protocol states, `LineBreak` enum, `stdout_stream_scan()`, `stdout_stream_save()/restore()`.
- Dependencies: Event loop, client context, forwarding backends, sync tracking (`stream_sync_req_*`), fdstore notify to PID1.
- Integration role: Backs `/run/systemd/journal/stdout`; integrates with manager sync and idle logic.
- Risks: Complex stream lifecycle with credential changes, partial lines, and restore state files; bugs can duplicate/drop logs or leak resources.
- Study notes: Follow protocol state machine first, then runtime line handling and `LINE_BREAK_*` semantics.

## `sources/base-system/systemd/src/journal/journald-stream.h`
- Purpose: Declares stream state enum, `StdoutStream` struct, and stream management functions.
- Important symbols/configuration: `StdoutStreamState`, flags (`fdstore`, forwarding booleans), `id_field`, linked-list fields.
- Dependencies: `Manager`, `ClientContext`, event/list infrastructure.
- Integration role: Shared by stream, sync, and manager modules.
- Risks: Struct mutation is frequent; invariants between lists/flags must hold.
- Study notes: Check free/terminate paths to verify list and context cleanup ordering.

## `sources/base-system/systemd/src/journal/journald-sync.c`
- Purpose: Implements varlink `Synchronize()` completion tracking across datagram sockets, stream sockets, pending accepts, kmsg, and idle fallback.
- Important symbols/configuration: `SyncReq`, `StreamSyncReq`, `sync_req_new()`, `sync_req_is_complete()`, `sync_req_revalidate_by_timestamp()`.
- Dependencies: `sd-varlink`, `sd-event`, `prioq`, socket queue introspection (`SIOCINQ`, `af_unix_get_qlen`), manager timestamps.
- Integration role: Bridges runtime I/O progress to user-visible sync acknowledgements and optional offlining.
- Risks: Multi-signal completion algorithm is subtle; clock jumps and race windows are explicitly handled but still high-risk for edge bugs.
- Study notes: The in-code 5-mechanism comment is essential; treat it as the design spec for correctness review.

## `sources/base-system/systemd/src/journal/journald-sync.h`
- Purpose: Sync request data model and API declarations.
- Important symbols/configuration: `StreamSyncReq.pending_siocinq`, `SyncReq.pending_rqlen`, realtime/boottime stamps, `offline` flag.
- Dependencies: Manager/stream forward declarations and list macros.
- Integration role: Used by stream notifications, manager timestamp updates, and varlink reply flow.
- Risks: Lifetime invalidation is frequent (“may invalidate object” comments); misuse can cause UAF-style logic bugs.
- Study notes: Respect ownership transfer patterns (`TAKE_PTR`) when auditing changes.

## `sources/base-system/systemd/src/journal/journald-syslog.c`
- Purpose: Parses RFC3164-like syslog datagrams, enriches/stores fields, and optionally forwards to legacy syslog/kmsg/console/wall.
- Important symbols/configuration: `syslog_parse_identifier()`, `syslog_skip_timestamp()`, `manager_process_syslog_message()`, `manager_maybe_warn_forward_syslog_missed()`.
- Dependencies: Client context, forwarding backends, parsing/time helpers, socket setup.
- Integration role: Backs `/run/systemd/journal/dev-log` ingestion and forwarding to `/run/systemd/syslog`.
- Risks: Parsing heuristics may misclassify malformed input; forwarding drops are counted and only periodically surfaced.
- Study notes: Distinguish `MESSAGE` vs `SYSLOG_RAW` behavior when whitespace/NUL/timestamp parsing alters payload.

## `sources/base-system/systemd/src/journal/journald-syslog.h`
- Purpose: Public syslog helper and transport API.
- Important symbols/configuration: `syslog_fixup_facility`, `syslog_parse_identifier`, processing/opening/warn functions.
- Dependencies: Shared journald forward types.
- Integration role: Consumed by manager/native/stream modules for forwarding and parse utilities.
- Risks: API looks small but defines interoperability semantics for legacy syslog paths.
- Study notes: `syslog_fixup_facility()` is important where facility is absent.

## `sources/base-system/systemd/src/journal/journald-varlink.c`
- Purpose: Exposes journald control plane over varlink (synchronize, rotate, flush, relinquish, service methods).
- Important symbols/configuration: `vl_method_synchronize/rotate/flush_to_var/relinquish_var`, `sync_req_varlink_reply()`, privilege checks.
- Dependencies: `sd-varlink`, generated varlink interfaces, sync manager.
- Integration role: Remote control entrypoint for clients like `journalctl --sync`-style operations.
- Risks: Privilege gating is critical; wrong defaults for `offline` could cause expensive operations by unprivileged peers.
- Study notes: Userdata swapping (`Manager*` ↔ `SyncReq*`) during sync is a key lifetime detail.

## `sources/base-system/systemd/src/journal/journald-varlink.h`
- Purpose: Varlink setup and sync-reply declarations.
- Important symbols/configuration: `manager_open_varlink`, `sync_req_varlink_reply`.
- Dependencies: Shared journald forward declarations.
- Integration role: Connects manager init and sync module.
- Risks: Thin header; correctness lives in call ordering.
- Study notes: Use with `manager_init()` and `sync_req_*` flow mapping.

## `sources/base-system/systemd/src/journal/journald-wall.c`
- Purpose: Implements wall(1)-style broadcast forwarding for high-priority logs.
- Important symbols/configuration: `manager_forward_wall()` checks `max_level_wall` and formats with identifier/pid.
- Dependencies: `wall()` utility, process comm lookup, string/format helpers.
- Integration role: Optional forwarding sink used by native/syslog/stream paths.
- Risks: Message formatting is simple; main risk is noisy broadcasts if level thresholds are misconfigured.
- Study notes: Observe it does best-effort behavior and only debug-logs failures.

## `sources/base-system/systemd/src/journal/journald-wall.h`
- Purpose: Wall forwarding API declaration.
- Important symbols/configuration: `manager_forward_wall`.
- Dependencies: shared forward types.
- Integration role: Called by message ingestion modules.
- Risks: Minimal surface.
- Study notes: Behavior controlled entirely by manager config thresholds.

## `sources/base-system/systemd/src/journal/journald.c`
- Purpose: Main executable entry: setup logging mode, create/init manager, startup maintenance, event loop, shutdown messages.
- Important symbols/configuration: `run()`, namespace argument handling, retention scheduling using `max_retention_usec`, periodic tag append and missed-syslog warning.
- Dependencies: manager API, kmsg flush helper, `sd-event`, signal bus handling.
- Integration role: Top-level runtime driver for `systemd-journald`.
- Risks: Startup ordering matters (vacuum/flush before usage message); loop timing influences retention and sealing behavior.
- Study notes: Good high-level map of journald lifecycle around manager internals.

## `sources/base-system/systemd/src/journal/journald.conf.in`
- Purpose: Template of journald default configuration with commented options.
- Important symbols/configuration: Storage mode, compression/sealing, split/rate limits, max use/files, forwarding toggles, level thresholds, `LineMax`, `ReadKMsg`, `Audit`.
- Dependencies: Rendered by Meson/Jinja; consumed by config parser elsewhere.
- Integration role: Defines operator-facing knobs that map directly to `Manager.config`.
- Risks: Misconfiguration can cause data loss (small limits), performance issues, or excessive forwarding noise.
- Study notes: Keep this as the external contract when interpreting code paths in manager/native/syslog/stream.

## `sources/base-system/systemd/src/journal/meson.build`
- Purpose: Build manifest for journald, journalctl, tests, fuzzers, and generated config/source artifacts.
- Important symbols/configuration: `systemd_journald_sources`, `systemd_journald_extract_sources`, `journald_gperf_c`, test/fuzz templates, `create-log-dirs` install behavior.
- Dependencies: Meson templates/libs (`liblz4`, `libxz`, `libzstd`, `libselinux`), gperf/jinja2 tools.
- Integration role: Connects all journald source files into `systemd-journald` object/executable and related tooling.
- Risks: Option-driven behavior (`link-journalctl-shared`, ACL install scripts) changes packaging/runtime expectations.
- Study notes: Useful for discovering module boundaries and available tests/fuzz targets.

## `sources/base-system/systemd/src/journal/test-journald-config.c`
- Purpose: Unit tests for journald config parsers (`Compress=`, `ForwardToSocket=`).
- Important symbols/configuration: `compress_parse_check()`, `forward_to_socket_parse_check(_fails)`; validates AF_UNIX/INET/INET6/VSOCK parsing and invalid cases.
- Dependencies: config parser APIs, socket-address utilities, test framework.
- Integration role: Guards parser behavior and backward-compat edge cases (e.g., `"1"`/`"0"` boolean overlap).
- Risks: Coverage focuses parsing validity, not runtime forwarding behavior.
- Study notes: Good reference for accepted textual socket syntax.

## `sources/base-system/systemd/src/journal/test-journald-rate-limit.c`
- Purpose: Unit tests for rate-limit counters across IDs/priorities/time windows.
- Important symbols/configuration: `journal_ratelimit_test` expected return semantics and expiry behavior.
- Dependencies: hashmap/time/test utilities.
- Integration role: Verifies suppression counting and per-priority/per-id separation.
- Risks: Limited to synthetic timing; does not stress hashmap vacuum thresholds.
- Study notes: Confirms meaning of return `1 + suppressed` after interval rollover.

## `sources/base-system/systemd/src/journal/test-journald-syslog.c`
- Purpose: Unit tests for syslog identifier and priority parsing helpers.
- Important symbols/configuration: `test_syslog_parse_identifier_one`, `test_syslog_parse_priority_one`.
- Dependencies: `journald-syslog` helpers, `syslog-util`, test framework.
- Integration role: Validates parser edge cases used by syslog ingestion.
- Risks: Parser correctness still depends on surrounding message normalization in runtime path.
- Study notes: Useful table of accepted/rejected identifier and `<PRI>` formats.

## `sources/base-system/systemd/src/journal/test-journald-tables.c`
- Purpose: Verifies enum/string lookup tables for config enums.
- Important symbols/configuration: `test_table(SplitMode, ...)`, `test_table(Storage, ...)`.
- Dependencies: `journald-config` tables and generic table-test helper.
- Integration role: Prevents drift between parser tables and enum definitions.
- Risks: Narrow scope; does not test downstream behavior of parsed values.
- Study notes: Quick sanity check target when editing config enums.

