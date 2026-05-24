# Research: sources/base-system/systemd/src/shared/bus-print-properties.h

Source group: `group-008805-817ae0823bb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/shared/bus-object.c`
- **Purpose:** Registers hierarchical D-Bus object implementations (regular vtables, fallback vtables, enumerators, object-manager) and generates introspection output.
- **Important symbols/config:** `bus_add_implementation()`, recursive `children`; `find_implementation()` matches by either path or interface; `bus_introspect_implementations()` supports `"list"` mode and interface/path introspection.
- **Dependencies:** `sd-bus` object/vtable APIs, `bus-introspect.*`, `OrderedSet`, string helpers (`STR_IN_SET`, `streq`).
- **Integration role:** Shared glue for services exposing structured D-Bus object trees plus CLI/debug introspection output.
- **Risks:** First-match recursive lookup can be ambiguous if names overlap; recursion depth follows object tree depth; introspection behavior depends on naming/tree consistency.
- **Study notes:** Track how `BusObjectImplementation` trees are declared by callers; verify fallback + non-fallback dual-introspection path for unit interfaces.

### FILE: `sources/base-system/systemd/src/shared/bus-object.h`
- **Purpose:** Data model and helpers for bus object tree registration/introspection.
- **Important symbols/config:** `BusObjectImplementation`, `BusObjectVtablePair`; sentinel-array macros `BUS_VTABLES`, `BUS_FALLBACK_VTABLES`, `BUS_IMPLEMENTATIONS`.
- **Dependencies:** `shared-forward.h` (`sd_bus_*` forward types).
- **Integration role:** Contract used by components that declare static object trees.
- **Risks:** Sentinel-terminated arrays must be formed correctly; wrong lifetime of referenced static arrays breaks registration.
- **Study notes:** Read alongside concrete declarations in manager/service modules.

### FILE: `sources/base-system/systemd/src/shared/bus-polkit.c`
- **Purpose:** Central authorization helpers for D-Bus/Varlink operations with privilege short-circuiting and optional polkit checks (sync + async).
- **Important symbols/config:** `bus_test_polkit()` (non-interactive sync check); `bus_verify_polkit_async_full()` / `varlink_verify_polkit_async_full()`; async state machines `AsyncPolkitQuery*`; compile-time `#if ENABLE_POLKIT`.
- **Dependencies:** `sd-bus`, `sd-event`, `sd-varlink`, `Hashmap`, `LIST`, pidref/varlink helpers, bus error helpers.
- **Integration role:** Gatekeeper used before mutating privileged state; supports message re-dispatch after async polkit reply.
- **Risks:** Callers must obey async contract (return interruption before state changes); registry lifetime must outlive handlers; denial/error caching is action-centric (details matching is stricter only for successful cached actions).
- **Study notes:** The long in-file step-by-step comment is authoritative for call-site behavior; inspect handlers that return `1` on pending auth.

### FILE: `sources/base-system/systemd/src/shared/bus-polkit.h`
- **Purpose:** Public API/flags for polkit verification helpers across bus/varlink.
- **Important symbols/config:** `PolkitFlags` (`ALLOW_INTERACTIVE`, `ALWAYS_QUERY`, `DEFAULT_ALLOW`, `DONT_REPLY`); inline wrappers with defaults; `VARLINK_DISPATCH_POLKIT_FIELD` and `VARLINK_DEFINE_POLKIT_INPUT`.
- **Dependencies:** `sd-json`, `sd-varlink`, shared forward types.
- **Integration role:** Shared header for access-controlled method implementations.
- **Risks:** Misusing flags can silently weaken/overconstrain auth behavior.
- **Study notes:** Ensure varlink handlers include/ignore `allowInteractiveAuthentication` consistently.

### FILE: `sources/base-system/systemd/src/shared/bus-print-properties.c`
- **Purpose:** Generic formatter for `a{sv}` D-Bus properties into human-readable CLI output.
- **Important symbols/config:** `bus_print_property()` type switch; `bus_property_is_timestamp()` naming heuristic; many name-based special cases for cgroup/time/capability/resource sentinels; filtering via `name` or `name=value`.
- **Dependencies:** `sd-bus` parsing, parse/time/cgroup/ns/capability utilities, shell quoting.
- **Integration role:** Used by tools (e.g., `systemctl`-style output) to display typed properties consistently.
- **Risks:** Heavy property-name heuristics are brittle if names/semantics evolve; unsupported types become `[unprintable]`; expected-value filtering is string/typed-parse dependent.
- **Study notes:** When adding new properties, update special-case print logic if sentinel/units formatting matters.

### FILE: `sources/base-system/systemd/src/shared/bus-print-properties.h`
- **Purpose:** API for property-print helpers.
- **Important symbols/config:** `BusPrintPropertyFlags` (`ONLY_VALUE`, `SHOW_EMPTY`), callback type `bus_message_print_t`.
- **Dependencies:** shared forward declarations.
- **Integration role:** Front-end interface for property dump callers.
- **Risks:** Custom callbacks must fully consume matching variant payloads or leave parser consistent.
- **Study notes:** Reuse `bus_message_print_all_properties()` when extending custom display paths.

### FILE: `sources/base-system/systemd/src/shared/bus-unit-procs.c`
- **Purpose:** Builds/prints a unit’s process tree grouped by cgroup from `GetUnitProcesses` output.
- **Important symbols/config:** `CGroupInfo` tree; `add_cgroup()/add_process()`; `dump_processes()` recursive tree rendering; `dump_extra_processes()` for unmatched groups.
- **Dependencies:** bus locator/method helpers, hashmap/list/sort, glyph/terminal/ellipsize utilities.
- **Integration role:** Back-end for process listings in unit inspection commands.
- **Risks:** Recursive teardown/print depends on well-formed cgroup paths; output-width truncation may hide full command names.
- **Study notes:** Check `OUTPUT_FULL_WIDTH` and `OUTPUT_HIDE_EXTRA` behavior in callers.

### FILE: `sources/base-system/systemd/src/shared/bus-unit-procs.h`
- **Purpose:** Declares process-tree display entrypoint.
- **Important symbols/config:** `unit_show_processes(...)`.
- **Dependencies:** shared forward types.
- **Integration role:** Small facade for command modules.
- **Risks:** None beyond caller parameter correctness.
- **Study notes:** Pair with `GetUnitProcesses` method contract in manager API.

### FILE: `sources/base-system/systemd/src/shared/bus-unit-util.c`
- **Purpose:** Major conversion layer from textual `Key=Value` assignments to typed D-Bus `(sv)` transient-unit properties; also unit helper utilities (reload, state query, freezer, change deserialization).
- **Important symbols/config:** `BusProperty` tables grouped by unit type; `unit_type_properties[]` dispatch; `bus_append_unit_property_assignment()`; extensive `bus_append_*` converters for booleans, times, sizes, command lines, filters, credentials, paths, images, quotas, etc.
- **Dependencies:** very broad: parse helpers, cgroup/rlimit/seccomp/socket/network/nft/coredump/cpu-set utilities, bus helpers, install/unit defs.
- **Integration role:** Core shared parser used by high-level tooling to build transient units and set runtime properties safely.
- **Risks:** Large name-driven mapping is easy to regress; compatibility branches (`*Ex`, deprecated keys, legacy command modifiers) are subtle; many parser grammars with custom separators/escaping require strict tests.
- **Study notes:** Start from `bus_append_unit_property_assignment()` and table selection; then inspect specific `bus_append_*` for fields you care about.

### FILE: `sources/base-system/systemd/src/shared/bus-unit-util.h`
- **Purpose:** Public declarations for unit property appenders and unit helper operations.
- **Important symbols/config:** `ExecDirectoryFlags`, `UnitInfo`, append APIs, freezer API, transient settings dump.
- **Dependencies:** shared forward types (`UnitType`, `PidRef`, etc.).
- **Integration role:** Interface consumed by systemctl-like client logic.
- **Risks:** API callers must pass correct `UnitType` to get valid property namespace.
- **Study notes:** `ExecDirectoryFlags` public mask indicates protocol-stable bits.

### FILE: `sources/base-system/systemd/src/shared/bus-util.c`
- **Purpose:** Shared bus infrastructure: connection setup, transport selection, idle exit loop, unique-path encoding, tracking helpers, debug malloc-info endpoint, credential helpers.
- **Important symbols/config:** `bus_connect_transport()` vs `bus_connect_transport_systemd()`; `bus_event_loop_with_idle()` (`SYSTEMD_EXIT_ON_IDLE`); capsule address pinning helpers; `bus_path_encode_unique()/decode_unique()`.
- **Dependencies:** `sd-bus/event/daemon/id128`, socket/path/chase/capsule helpers, logging/string utilities.
- **Integration role:** Foundational utility layer used across many binaries/services for consistent D-Bus lifecycle and addressing behavior.
- **Risks:** Security-sensitive capsule socket pin/chase path handling; behavior differences between private manager bus and regular bus can surprise callers; idle-exit depends on env + pending method state.
- **Study notes:** Compare local/system/user/remote/machine/capsule code paths before changing connection policy.

### FILE: `sources/base-system/systemd/src/shared/bus-util.h`
- **Purpose:** Public API for `bus-util.c`.
- **Important symbols/config:** `BusTransport` enum, connection/log helpers, parse/create error logging macros, unique-path helpers, watch-bind opener, pidref helpers.
- **Dependencies:** `sd-bus`, shared forward types, logging.
- **Integration role:** Common header for CLI/service code using shared bus helpers.
- **Risks:** Callers must choose transport/runtime combinations allowed by implementation.
- **Study notes:** Use `bus_log_connect_*` wrappers for consistent diagnostics.

### FILE: `sources/base-system/systemd/src/shared/bus-wait-for-jobs.c`
- **Purpose:** Waits for systemd job completion signals and maps job/service failures to actionable errors/log messages.
- **Important symbols/config:** `BusWaitForJobs` state object; signal handlers `match_job_removed` and disconnect handler; `bus_wait_for_jobs()` loop; result mapping in `check_wait_response()` plus service `Result` enrichment.
- **Dependencies:** `sd-bus`, set/strings, unit path helpers, bus parse/log helpers.
- **Integration role:** Synchronization primitive for commands that trigger jobs then block for completion.
- **Risks:** Depends on signal delivery and stored job paths; unknown/new result strings degrade to generic failure; logs may vary by flags (`LOG_ERROR`, `LOG_SUCCESS`).
- **Study notes:** `extra_args` only affect suggested diagnostic commands in logs; return value preserves first failure while draining queue.

### FILE: `sources/base-system/systemd/src/shared/bus-wait-for-jobs.h`
- **Purpose:** API for job-wait helper object.
- **Important symbols/config:** `WaitJobsFlags`, constructor/add/wait helpers, cleanup macro.
- **Dependencies:** shared forward types.
- **Integration role:** Minimal interface used by job-driving client code.
- **Risks:** Caller must add correct job object paths.
- **Study notes:** Prefer `bus_wait_for_jobs_one()` for single-operation flows.

