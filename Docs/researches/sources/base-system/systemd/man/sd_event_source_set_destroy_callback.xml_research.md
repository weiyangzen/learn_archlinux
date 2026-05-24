# Research: sources/base-system/systemd/man/sd_event_source_set_destroy_callback.xml

Source group: `group-008443-7dc2a84b2248`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sd_event_add_memory_pressure.xml`
- **Purpose**: Documents PSI-backed event sources for memory, CPU, and IO pressure, plus `sd_event_trim_memory()` for explicit cache trimming.
- **Important symbols/config**: `sd_event_add_*_pressure`, `sd_event_source_set_*_pressure_type`, `sd_event_source_set_*_pressure_period`, env overrides `MEMORY/CPU/IO_PRESSURE_WATCH` + `*_WRITE`, types `some|full`, period args in μs.
- **Dependencies**: Linux PSI interfaces (`/proc/pressure/*`, cgroup `*.pressure`), `malloc_trim(3)`, `libsystemd` internals; service-manager-provided env wins over in-process tuning.
- **Integration role**: Gives `sd-event` loops a standardized pressure feedback channel; default memory handler reclaims allocator caches, CPU/IO default handlers are no-op.
- **Risks**: Tuning calls must run immediately after source creation (`-EBUSY` otherwise); invalid watch path/env yields setup errors; system-level CPU PSI only supports `some`; pressure handlers fire after latency stalls already occurred.
- **Study notes**: Version split is important: memory APIs in v254, CPU/IO APIs in v261.

### `sd_event_add_signal.xml`
- **Purpose**: Adds signalfd-based UNIX signal handling into `sd-event`.
- **Important symbols/config**: `sd_event_add_signal`, `sd_event_signal_handler_t`, `sd_event_source_get_signal`, flag `SD_EVENT_SIGNAL_PROCMASK`.
- **Dependencies**: `sigprocmask/pthread_sigmask`, `signalfd(2)`, signal blocking discipline across threads.
- **Integration role**: Converts async signals into event-loop callbacks; `NULL` handler becomes loop-exit behavior via `sd_event_exit`.
- **Risks**: Only one handler per signal; signal must be blocked first or call fails (`-EBUSY`); auto-masking is only per-calling-thread and can race in multithreaded code.
- **Study notes**: Signal sources are auto-described with signal names (relevant for description APIs later).

### `sd_event_add_time.xml`
- **Purpose**: Timer source creation and runtime reconfiguration (absolute/relative scheduling).
- **Important symbols/config**: `sd_event_add_time`, `sd_event_add_time_relative`, `sd_event_source_{get,set}_time`, `_time_relative`, `_time_accuracy`, `_time_clock`; clocks include realtime/monotonic/boottime and *_ALARM variants.
- **Dependencies**: `timerfd_create(2)`, clock semantics, timer slack (`prctl`), event loop time via `sd_event_now`.
- **Integration role**: Core scheduling primitive for one-shot and recurring jobs in `sd-event`.
- **Risks**: `SD_EVENT_ON` timers will spin unless next trigger time is updated; relative-time overflow gives `-EOVERFLOW`; `UINT64_MAX` never elapses (intentional disable-like behavior).
- **Study notes**: Recurrence quality depends on whether next trigger is based on callback’s scheduled `usec` (stable interval) or current time (drift accumulates).

### `sd_event_exit.xml`
- **Purpose**: Graceful event-loop termination API with explicit exit code.
- **Important symbols/config**: `sd_event_exit`, `sd_event_get_exit_code`, exit-source processing via `sd_event_add_exit`.
- **Dependencies**: Event loop state machine and exit-handler priorities.
- **Integration role**: Central shutdown path used directly and implicitly by constructors with `NULL` handler.
- **Risks**: Second `sd_event_exit` only updates code while exiting; `sd_event_get_exit_code` returns `-ENODATA` if exit was never requested.
- **Study notes**: Distinguish loop exit codes from callback error returns to avoid ambiguous control flow.

### `sd_event_get_fd.xml`
- **Purpose**: Exposes loop’s underlying pollable fd for foreign-loop embedding.
- **Important symbols/config**: `sd_event_get_fd`; fd is an epoll fd.
- **Dependencies**: `epoll(7)` / `epoll_ctl(2)` semantics.
- **Integration role**: Bridge for integrating `sd-event` into GLib/other main loops.
- **Risks**: Modifying returned epoll object externally can break `sd-event` invariants.
- **Study notes**: Pair with `sd_event_prepare/wait/dispatch` for full external control.

### `sd_event_new.xml`
- **Purpose**: Event-loop object lifecycle and thread-default loop access.
- **Important symbols/config**: `sd_event_new`, `sd_event_default`, `sd_event_ref/unref/unrefp`, `sd_event_get_tid`.
- **Dependencies**: Thread-local default-loop model; reference counting.
- **Integration role**: Entry point for every `sd-event` workflow.
- **Risks**: Default loop is per-thread and can be fully freed; `sd_event_get_tid` only valid for loops created via `sd_event_default` (`-ENXIO` otherwise).
- **Study notes**: Event sources hold loop refs, so loop teardown requires source teardown too.

### `sd_event_now.xml`
- **Purpose**: Returns timestamp for start of current loop iteration.
- **Important symbols/config**: `sd_event_now(event, clock, ret)`.
- **Dependencies**: supported clocks, cached per-iteration timing.
- **Integration role**: Deterministic timing anchor for relative timer math and latency reasoning.
- **Risks**: Before first iteration it returns current time and a **positive** status, not 0; callers must treat that as a distinct case.
- **Study notes**: Clock compatibility mirrors timer APIs (realtime/monotonic/boottime families).

### `sd_event_run.xml`
- **Purpose**: High-level loop execution (`single iteration` vs `continuous`).
- **Important symbols/config**: `sd_event_run(usec)`, `sd_event_loop()`.
- **Dependencies**: wraps `prepare/wait/dispatch`; uses `sd_event_exit` for termination.
- **Integration role**: Standard runtime driver for event sources.
- **Risks**: Return conventions differ: `sd_event_run` returns dispatch/timeout status; `sd_event_loop` returns exit code.
- **Study notes**: For embedding/custom scheduling, prefer low-level triplet APIs.

### `sd_event_set_exit_on_idle.xml`
- **Purpose**: Optional auto-exit when no enabled non-post/non-exit sources remain.
- **Important symbols/config**: `sd_event_set_exit_on_idle`, `sd_event_get_exit_on_idle`.
- **Dependencies**: enablement states (`SD_EVENT_ON`, `SD_EVENT_ONESHOT`).
- **Integration role**: Useful for finite workloads and helper binaries.
- **Risks**: Easy to trigger early exit if long-lived sources are temporarily disabled.
- **Study notes**: Added in v259, so gate by libsystemd version for portability.

### `sd_event_set_signal_exit.xml`
- **Purpose**: Convenience toggle to exit loop on `SIGINT`/`SIGTERM`.
- **Important symbols/config**: `sd_event_set_signal_exit(event, bool)`.
- **Dependencies**: Internally uses two signal sources and modifies signal mask.
- **Integration role**: Common “main loop should stop on termination signals” policy.
- **Risks**: In multithreaded apps, enable before spawning threads or block signals process-wide first.
- **Study notes**: Disabling restores prior mask state for those two signals.

### `sd_event_set_watchdog.xml`
- **Purpose**: Automatic systemd watchdog pinging from event loop iterations.
- **Important symbols/config**: `sd_event_set_watchdog`, `sd_event_get_watchdog`; env `WATCHDOG_USEC`.
- **Dependencies**: `sd_watchdog_enabled(3)`, `sd_notify(3)`, unit `WatchdogSec=`.
- **Integration role**: Hooks loop liveness to service-manager watchdog protocol.
- **Risks**: Long-blocking callbacks can delay pings and trigger watchdog kill despite loop still “alive”.
- **Study notes**: First ping is sent immediately on enable.

### `sd_event_source_get_event.xml`
- **Purpose**: Get owning `sd_event*` from an `sd_event_source*`.
- **Important symbols/config**: `sd_event_source_get_event`.
- **Dependencies**: source-loop association established by constructors.
- **Integration role**: Useful for generic handlers/utilities needing loop context.
- **Risks**: Returns `NULL` on failure only (no errno return channel), so diagnostics are limited.
- **Study notes**: Pair with userdata/description APIs for source introspection utilities.

### `sd_event_source_get_pending.xml`
- **Purpose**: Query whether a source currently has undispatched pending events.
- **Important symbols/config**: `sd_event_source_get_pending`.
- **Dependencies**: pending model and source priorities.
- **Integration role**: Debugging and adaptive behavior around event backlog.
- **Risks**: Not defined for exit sources (`-EDOM`); defer sources are initially pending by design.
- **Study notes**: For IO sources, use `sd_event_source_get_io_revents` for event detail.

### `sd_event_source_set_description.xml`
- **Purpose**: Attach/read human-readable source name for diagnostics.
- **Important symbols/config**: `sd_event_source_set_description`, `_get_description`.
- **Dependencies**: internal copied string storage.
- **Integration role**: Improves logs/debug traces and source observability.
- **Risks**: Returned pointer from getter is invalidated on rename or source destruction.
- **Study notes**: Signal sources start with signal-name descriptions automatically.

### `sd_event_source_set_destroy_callback.xml`
- **Purpose**: Register cleanup callback executed right before source deallocation.
- **Important symbols/config**: `sd_event_destroy_t`, `sd_event_source_set/get_destroy_callback`.
- **Dependencies**: source userdata.
- **Integration role**: Ownership-safe teardown hook for external resources tied to source lifecycle.
- **Risks**: Callback runs when source object is already invalidated; no operations/ref-taking on source are allowed there.
- **Study notes**: Getter returns whether callback is set (positive) vs unset (0).

### `sd_event_source_set_enabled.xml`
- **Purpose**: Core enable/disable/oneshot control for event sources.
- **Important symbols/config**: `SD_EVENT_OFF`, `SD_EVENT_ON`, `SD_EVENT_ONESHOT`; set/get enablement.
- **Dependencies**: per-source dispatch mode semantics.
- **Integration role**: Fundamental flow control and safe shutdown pattern before unref.
- **Risks**: Source may outlive local refs and still dispatch unless explicitly turned off.
- **Study notes**: `set_enabled(NULL, SD_EVENT_OFF)` is a no-op convenience.

### `sd_event_source_set_exit_on_failure.xml`
- **Purpose**: Decide whether handler negative return should terminate whole loop.
- **Important symbols/config**: `sd_event_source_set/get_exit_on_failure`.
- **Dependencies**: callback error returns and `sd_event_exit`.
- **Integration role**: Lets callers classify sources as dominant vs auxiliary.
- **Risks**: Unsupported for exit sources (`-EDOM`); misclassification can hide or over-propagate failures.
- **Study notes**: Added in v247.

### `sd_event_source_set_floating.xml`
- **Purpose**: Switch source ownership model between caller-held and loop-held refs.
- **Important symbols/config**: `sd_event_source_set/get_floating`.
- **Dependencies**: source-loop reference direction.
- **Integration role**: Enables “fire-and-forget” sources managed by loop lifetime.
- **Risks**: Wrong mode can leak or prematurely destroy sources depending on held refs.
- **Study notes**: Constructors auto-enable floating when caller passes `NULL` for returned source pointer.

### `sd_event_source_set_prepare.xml`
- **Purpose**: Per-source pre-sleep callback for last-moment reconfiguration.
- **Important symbols/config**: `sd_event_source_set_prepare`, `sd_event_handler_t`.
- **Dependencies**: prepare phase ordering by priority.
- **Integration role**: Advanced hook for dynamic arming/interest updates before wait.
- **Risks**: Negative prepare return disables source; not supported for exit sources (`-EDOM`).
- **Study notes**: Callback runs only while source enabled.

### `sd_event_source_set_priority.xml`
- **Purpose**: Set dispatch priority ordering across pending sources.
- **Important symbols/config**: `SD_EVENT_PRIORITY_IMPORTANT=-100`, `NORMAL=0`, `IDLE=100`; set/get priority.
- **Dependencies**: global scheduling fairness model in loop.
- **Integration role**: Latency/fairness tuning for multi-source loops.
- **Risks**: Persistent high-priority activity can starve low-priority work; inotify priority mutability is time-limited (before first iteration only).
- **Study notes**: Same-priority sources have fairness guarantee (no repeated redispatch before peers get one turn).

### `sd_event_source_set_ratelimit.xml`
- **Purpose**: Temporary auto-throttling for overactive sources.
- **Important symbols/config**: `set/get_ratelimit(interval, burst)`, `is_ratelimited`, `set_ratelimit_expire_callback`, `leave_ratelimit`.
- **Dependencies**: source enablement, source-type support (IO/timer/signal/defer/inotify).
- **Integration role**: Backpressure mechanism to reduce starvation and event storms.
- **Risks**: Unsupported types return `-EDOM`; confusion with manual disablement since both gates must allow dispatch.
- **Study notes**: `interval==0` or `burst==0` disables ratelimiting.

### `sd_event_source_set_userdata.xml`
- **Purpose**: Update/read opaque per-source context pointer.
- **Important symbols/config**: `sd_event_source_set_userdata`, `_get_userdata`.
- **Dependencies**: callback signatures consuming userdata.
- **Integration role**: Primary way to bind source to application state.
- **Risks**: API returns previous pointer; no explicit error reporting beyond `NULL`, so `NULL` as valid data can blur error detection.
- **Study notes**: Commonly combined with destroy callback for ownership cleanup.

### `sd_event_source_unref.xml`
- **Purpose**: Source reference management plus disable-and-unref helpers.
- **Important symbols/config**: `ref/unref/unrefp`, `disable_unref/disable_unrefp`.
- **Dependencies**: source enablement and ref-count lifetime.
- **Integration role**: Safe teardown idiom for sources in complex ownership graphs.
- **Risks**: Unref alone may leave source active via other refs; disable first to prevent surprise callbacks.
- **Study notes**: Manpage text appears to contain copy-paste typo mentioning `sd_bus_creds_*` in this section.

### `sd_event_wait.xml`
- **Purpose**: Low-level loop phase APIs and explicit state machine.
- **Important symbols/config**: `sd_event_prepare`, `sd_event_wait`, `sd_event_dispatch`, `sd_event_get_state`, `sd_event_get_iteration`; states `INITIAL..FINISHED`.
- **Dependencies**: strict call-order state transitions.
- **Integration role**: Fine-grained control for custom loop integration and diagnostics.
- **Risks**: Wrong phase calls return `-EBUSY`; treating return codes like generic bool can break logic since each call’s meaning differs.
- **Study notes**: Iteration counter increments at `prepare()`.

### `sd_get_seats.xml`
- **Purpose**: Enumerate seats, sessions, active user UIDs, and machine names via `sd-login`.
- **Important symbols/config**: `sd_get_seats`, `sd_get_sessions`, `sd_get_uids`, `sd_get_machine_names`; refentry is conditional on `HAVE_PAM`.
- **Dependencies**: login/session tracking infrastructure; caller-owned arrays freed with `free(3)`.
- **Integration role**: Snapshot inventory for seat/session-aware tools.
- **Risks**: Order undefined; API may return `NULL` pointer as equivalent to empty array.
- **Study notes**: Only explicit listed error is allocation failure (`-ENOMEM`).

### `sd_hwdb_get.xml`
- **Purpose**: Query and enumerate hardware database properties for a modalias.
- **Important symbols/config**: `sd_hwdb_get`, `sd_hwdb_seek`, `sd_hwdb_enumerate`, `SD_HWDB_FOREACH_PROPERTY`.
- **Dependencies**: `sd_hwdb` object from `sd_hwdb_new`, hwdb matching/priority rules.
- **Integration role**: User-space hardware property resolution used by udev-related tooling.
- **Risks**: `enumerate` requires prior `seek` (`-EAGAIN`); `get` and `enumerate` differ in match combination semantics (highest-priority key vs combined pairs).
- **Study notes**: Returned key/value pointers are internal and valid while hwdb object is referenced.

### `sd_hwdb_new.xml`
- **Purpose**: Create/open hwdb object and manage references.
- **Important symbols/config**: `sd_hwdb_new`, `sd_hwdb_new_from_path`, `sd_hwdb_ref/unref`.
- **Dependencies**: binary hwdb database file format/location.
- **Integration role**: Initialization step for all hwdb lookups.
- **Risks**: Missing db (`-ENOENT`), incompatible format (`-EINVAL`), OOM.
- **Study notes**: Path-specific constructor (v252) is useful for tests/chroots.

### `sd_id128_get_machine.xml`
- **Purpose**: Retrieve machine/boot/invocation IDs and derive app-specific IDs.
- **Important symbols/config**: `sd_id128_get_machine`, `_get_boot`, `_get_invocation`, `_get_app_specific`, machine/boot/invocation app-specific variants.
- **Dependencies**: `/etc/machine-id`, `/proc/sys/kernel/random/boot_id`, invocation metadata (`$INVOCATION_ID`, keyring), HMAC-SHA256 derivation.
- **Integration role**: Stable identity primitives and privacy-preserving per-app derivations.
- **Risks**: Raw machine/boot IDs can enable cross-context correlation; missing/uninitialized/invalid machine-id and absent invocation context map to distinct errno codes.
- **Study notes**: Derived IDs are RFC4122 variant1/version4 compatible; raw machine ID may not always be on older installs.

### `sd_id128_randomize.xml`
- **Purpose**: Generate random 128-bit ID.
- **Important symbols/config**: `sd_id128_randomize`.
- **Dependencies**: kernel `getrandom(2)`.
- **Integration role**: Simple nonce/identifier generation in libsystemd ecosystem.
- **Risks**: None called out beyond usual entropy source availability assumptions.
- **Study notes**: Output is UUID v4-compatible and never all-zero/all-ones sentinel IDs.

### `sd_id128_to_string.xml`
- **Purpose**: Convert 128-bit IDs to/from plain hex or UUID text.
- **Important symbols/config**: `sd_id128_to_string`, `sd_id128_to_uuid_string`, `sd_id128_from_string`, macros `SD_ID128_TO_STRING`, `SD_ID128_TO_UUID_STRING`, size constants.
- **Dependencies**: RFC4122 textual conventions; big-endian UUID byte ordering.
- **Integration role**: Serialization/parsing boundary for IDs in logs, configs, protocols.
- **Risks**: Buffer sizes must match constants; parser accepts only strict lengths/forms.
- **Study notes**: Macro forms are convenient stack compound-literal helpers scoped to current block.

### `sd_is_fifo.xml`
- **Purpose**: Runtime fd-type probes (FIFO, sockets, MQ, special files).
- **Important symbols/config**: `sd_is_fifo`, `sd_is_socket`, `sd_is_socket_inet`, `sd_is_socket_sockaddr`, `sd_is_socket_unix`, `sd_is_mq`, `sd_is_special`.
- **Dependencies**: `fstat(2)`, `getsockname(2)`, socket family/type/listening/address semantics.
- **Integration role**: Validates descriptors passed via socket activation / daemon interfaces.
- **Risks**: Semantics depend on parameter combinations (`family/type/listening/path/len`); misuse can produce false negatives.
- **Study notes**: Supports Linux abstract UNIX sockets via explicit length/path-byte handling.

### `sd_journal_add_match.xml`
- **Purpose**: Build journal entry filters using match terms plus OR/AND grouping.
- **Important symbols/config**: `sd_journal_add_match`, `_add_disjunction`, `_add_conjunction`, `sd_journal_flush_matches`.
- **Dependencies**: Journal field syntax (`FIELD=value`), iterator APIs (`sd_journal_next`, `sd_journal_get_data`).
- **Integration role**: Core query primitive for selective log processing.
- **Risks**: Adding matches resets cursor position; logical grouping is constrained (not full arbitrary boolean expression).
- **Study notes**: Implicit OR exists among same-field values; explicit conjunction/disjunction adds higher-level grouping.

### `sd_journal_enumerate_fields.xml`
- **Purpose**: Enumerate all field names present in opened journals.
- **Important symbols/config**: `sd_journal_enumerate_fields`, `sd_journal_restart_fields`, `SD_JOURNAL_FOREACH_FIELD`.
- **Dependencies**: journal context; data-threshold setting (`sd_journal_set_data_threshold`).
- **Integration role**: Schema/introspection utility for tooling and analytics.
- **Risks**: Returned pointer valid only until next enumerate call; currently not match-filter aware (documented as changeable).
- **Study notes**: Order undefined; macro wrapper is easiest iteration style.

### `sd_journal_get_catalog.xml`
- **Purpose**: Resolve message-catalog text for a journal entry or by message ID.
- **Important symbols/config**: `sd_journal_get_catalog`, `sd_journal_get_catalog_for_message_id`.
- **Dependencies**: `MESSAGE_ID` field, catalog database, optional field substitution (`@FIELD@` style behavior).
- **Integration role**: Produces human-readable explanatory text for structured log messages.
- **Risks**: Missing catalog entries return `-ENOENT`; returned string is heap-owned and must be `free()`d.
- **Study notes**: Thread model differs: per-journal-object call is thread-agnostic/single-threaded per object, message-id variant is thread-safe.

