# Research: sources/base-system/systemd/man/sd_journal_get_cutoff_realtime_usec.xml

Source group: `group-008444-cd8da63bcb71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/man/sd_journal_get_cursor.xml`
- **Purpose:** Defines cursor APIs to serialize/compare current journal position.
- **Important symbols/config:** `sd_journal_get_cursor()`, `sd_journal_test_cursor()`, cursor treated as opaque; `-EADDRNOTAVAIL/-EINVAL/-ECHILD`; added in v187/v195.
- **Dependencies:** `sd_journal_seek_cursor(3)`, `sd_journal_next(3)`, libc `malloc/free`, `sd-journal.h`.
- **Integration role:** Used for resumable log readers and validating whether seek landed exactly on target entry.
- **Risks / study notes:** Cursor string equality is not reliable; must call `sd_journal_test_cursor()`. Requires read pointer positioned on an entry first.

### `sources/base-system/systemd/man/sd_journal_get_cutoff_realtime_usec.xml`
- **Purpose:** Exposes first/last visible journal timestamps (realtime and per-boot monotonic).
- **Important symbols/config:** `sd_journal_get_cutoff_realtime_usec()`, `sd_journal_get_cutoff_monotonic_usec()`, `boot_id`, returns `1/0/<0`.
- **Dependencies:** `sd_id128_get_boot(3)`, `CLOCK_REALTIME`, `CLOCK_MONOTONIC`, `sd-journal.h`.
- **Integration role:** Fast bounds query for UI ranges, pagination windows, and time-filter validation.
- **Risks / study notes:** `from`/`to` are only valid when return > 0; monotonic values are meaningful only with boot ID.

### `sources/base-system/systemd/man/sd_journal_get_data.xml`
- **Purpose:** Retrieves/enumerates fields in current journal entry and manages payload threshold.
- **Important symbols/config:** `sd_journal_get_data()`, `sd_journal_enumerate_data()`, `sd_journal_enumerate_available_data()`, `sd_journal_restart_data()`, `SD_JOURNAL_FOREACH_DATA`, `sd_journal_set/get_data_threshold()`.
- **Dependencies:** `sd_journal_next(3)`, `systemd.journal-fields(7)`, memory-mapped field lifetime semantics.
- **Integration role:** Core data extraction path for readers/parsers over journal entries.
- **Risks / study notes:** Returned buffer includes `FIELD=` prefix and is invalidated by next data/enumeration/seek call; default 64K truncation is hint-based, not hard enforcement. Doc has naming inconsistency (`sd_journal_get_threshold()` likely typo).

### `sources/base-system/systemd/man/sd_journal_get_fd.xml`
- **Purpose:** Journal change notification API for event-loop and blocking styles.
- **Important symbols/config:** `sd_journal_get_fd/events/timeout/process/wait/reliable_fd`, result enums `SD_JOURNAL_NOP/APPEND/INVALIDATE`.
- **Dependencies:** `poll(2)`, `clock_gettime(2)`, `sd-journal.h`.
- **Integration role:** Enables live-tail and refresh-on-change behavior with backend-aware timeout fallback.
- **Risks / study notes:** `INVALIDATE` may require full UI refresh; unreliable FS backends add latency; only first fd/events/timeout call is not async-signal-safe.

### `sources/base-system/systemd/man/sd_journal_get_realtime_usec.xml`
- **Purpose:** Reads per-entry realtime and monotonic timestamps.
- **Important symbols/config:** `sd_journal_get_realtime_usec()`, `sd_journal_get_monotonic_usec()`, possible `-ESTALE` when `boot_id==NULL` and entry from non-current boot.
- **Dependencies:** `sd_id128_get_boot(3)`, `sd_journal_next(3)`, clock domains.
- **Integration role:** Timestamp extraction for ordering, display, and cross-entry correlation.
- **Risks / study notes:** Must position read pointer first; monotonic time must be interpreted with boot ID.

### `sources/base-system/systemd/man/sd_journal_get_seqnum.xml`
- **Purpose:** Returns per-entry journald sequence number and sequence-number ID.
- **Important symbols/config:** `sd_journal_get_seqnum()`, optional `ret_seqnum/ret_seqnum_id`, added v254.
- **Dependencies:** `sd_journal_next(3)`, journald write-time assignment behavior.
- **Integration role:** Supports stable ordering/interleaving and gap/loss detection across journal files.
- **Risks / study notes:** Sequence numbers can change on rewrite/flush; absent when storage mode prevents on-disk numbering (`SplitMode=` note).

### `sources/base-system/systemd/man/sd_journal_get_usage.xml`
- **Purpose:** Reports total journal disk usage in bytes.
- **Important symbols/config:** `sd_journal_get_usage()`, respects `SD_JOURNAL_LOCAL_ONLY`.
- **Dependencies:** `sd_journal_open(3)`, `sd-journal.h`.
- **Integration role:** Capacity/health reporting and cleanup policy logic.
- **Risks / study notes:** Scope depends on open flags (local host vs all hosts).

### `sources/base-system/systemd/man/sd_journal_has_runtime_files.xml`
- **Purpose:** Checks presence of runtime (`/run/...`) vs persistent (`/var/log/...`) journal files.
- **Important symbols/config:** `sd_journal_has_runtime_files()`, `sd_journal_has_persistent_files()`, `-EINVAL` on null context.
- **Dependencies:** `sd-journal.h`.
- **Integration role:** Allows consumers to branch behavior based on volatile/persistent availability.
- **Risks / study notes:** Positive/zero means presence/absence only; no freshness or completeness guarantee.

### `sources/base-system/systemd/man/sd_journal_next.xml`
- **Purpose:** Moves journal read pointer forward/backward (single-step or skip).
- **Important symbols/config:** `sd_journal_next/previous/step_one/next_skip/previous_skip`, `SD_JOURNAL_FOREACH` macros; skip max `2^31-1`.
- **Dependencies:** `sd_journal_seek_head/tail(3)`, `sd_journal_get_data(3)`.
- **Integration role:** Fundamental iterator primitive for all journal readers.
- **Risks / study notes:** EOF is signaled via `0`, not an error; many read APIs fail before first positioning call.

### `sources/base-system/systemd/man/sd_journal_open.xml`
- **Purpose:** Opens journal contexts from default discovery, namespace, directories, files, or FDs.
- **Important symbols/config:** `sd_journal_open*()`, `sd_journal_close()`, flags (`LOCAL_ONLY`, `RUNTIME_ONLY`, `SYSTEM`, `CURRENT_USER`, namespace flags, `OS_ROOT`, `TAKE_DIRECTORY_FD`).
- **Dependencies:** journald namespace model, file accessibility, related seek/read/notify APIs.
- **Integration role:** Entry point for all journal-reading workflows.
- **Risks / study notes:** Context is invalid after `fork` in child (`-ECHILD` on use); file-based open variants are racy for live logs.

### `sources/base-system/systemd/man/sd_journal_print.xml`
- **Purpose:** Writes plain or structured log records to journal (with optional explicit source location).
- **Important symbols/config:** `sd_journal_print*`, `sd_journal_send*`, `sd_journal_perror*`, `SD_JOURNAL_SUPPRESS_LOCATION`.
- **Dependencies:** `syslog.h` priorities, `iovec`, native journal protocol socket, `systemd.journal-fields(7)`.
- **Integration role:** Main client-side journald emission API for apps/libraries.
- **Risks / study notes:** `print` truncates to `LINE_MAX-8`; `sendv` does not trim trailing whitespace unlike format-based APIs; async-signal-safety differs (`sendv` safe, others not).

### `sources/base-system/systemd/man/sd_journal_query_unique.xml`
- **Purpose:** Queries unique values for a chosen field across journal.
- **Important symbols/config:** `sd_journal_query_unique()`, `sd_journal_enumerate_unique()`, `_available_unique()`, restart macro.
- **Dependencies:** `sd_journal_set_data_threshold()`, `sd_journal_enumerate_fields(3)`, field names from `systemd.journal-fields(7)`.
- **Integration role:** Powers faceting/filter option discovery (e.g., all units seen in logs).
- **Risks / study notes:** Current docs state matches (`sd_journal_add_match`) do not affect unique query (may change later). Return-value text has minor naming inconsistency (`query_available_unique` typo).

### `sources/base-system/systemd/man/sd_journal_seek_head.xml`
- **Purpose:** Seeks journal cursor to head/tail/time/cursor positions.
- **Important symbols/config:** `sd_journal_seek_head/tail`, `seek_monotonic_usec`, `seek_realtime_usec`, `seek_cursor`.
- **Dependencies:** `sd_journal_next/previous(3)`, cursor APIs, `sd_id128_t`.
- **Integration role:** Random-access entry positioning before iteration.
- **Risks / study notes:** Seek does not make current entry; must step next/previous after seek. Realtime seeks can be ambiguous if wallclock timestamps collide.

### `sources/base-system/systemd/man/sd_journal_stream_fd.xml`
- **Purpose:** Creates write-only stream FD that converts newline text into journal entries.
- **Important symbols/config:** `sd_journal_stream_fd()`, `_with_namespace()`, identifier/priority/level-prefix behavior.
- **Dependencies:** `syslog` priorities, journal namespaces, `sd-daemon(3)` level prefixes.
- **Integration role:** Easy redirection target for stdout/stderr of subprocesses.
- **Risks / study notes:** New FD allocated each call; no shared stream state; namespace variant added later (v256).

### `sources/base-system/systemd/man/sd_json_dispatch_string.xml`
- **Purpose:** Family of JSON dispatch helpers for decoding `sd_json_variant` fields into typed C storage.
- **Important symbols/config:** string/const-string/strv/bool/tristate/variant/ref/no-ref, signed/unsigned ints, `double`, UID/GID, `id128`, `signal`, `unsupported`; added v257.
- **Dependencies:** `sd-json`, `sd-varlink`, `sd_json_dispatch(3)`, `sd_json_variant_ref/unref`.
- **Integration role:** Reusable field decoders for table-driven JSON/Varlink request parsing.
- **Risks / study notes:** Lifetime and ownership differ sharply (`const_string`/`variant_noref` borrow memory). Null JSON maps to sentinel values per type; validate these sentinel semantics in callers.

### `sources/base-system/systemd/man/sd_json_parse.xml`
- **Purpose:** Parses JSON from strings/files/FDs into `sd_json_variant` with optional source metadata.
- **Important symbols/config:** `sd_json_parse*` variants; flags `SENSITIVE`, `MUST_BE_OBJECT`, `MUST_BE_ARRAY`, `SEEK0`, `DONATE_FD`, `REOPEN_FD`.
- **Dependencies:** `sd-json.h`, variant refcount API, file/FD semantics.
- **Integration role:** Front door for JSON ingestion before dispatch/validation layers.
- **Risks / study notes:** Non-`_continue` rejects trailing non-whitespace; `DONATE_FD` vs `REOPEN_FD` are mutually exclusive; type-constraint flags changed/expanded in later version (v261 additions).

### `sources/base-system/systemd/man/sd_listen_fds.xml`
- **Purpose:** Reads socket/file descriptors passed by systemd activation or FD store.
- **Important symbols/config:** `sd_listen_fds()`, `_with_names()`, `SD_LISTEN_FDS_START=3`, env vars `LISTEN_PID/LISTEN_PIDFDID/LISTEN_FDS/LISTEN_FDNAMES`.
- **Dependencies:** `sd-daemon.h`, socket unit config (`FileDescriptorName=`, `Accept=`), fd-check helpers (`sd_is_socket*`).
- **Integration role:** Core for socket-activated daemons and restart-resilient FD handoff.
- **Risks / study notes:** Descriptor ordering undefined when multiple socket units activate same service; avoid `shutdown()` on inherited sockets; `unset_environment` affects re-entrancy and child inheritance.

### `sources/base-system/systemd/man/sd_login_monitor_new.xml`
- **Purpose:** Event-loop monitor for login/session/seat/user/machine state changes.
- **Important symbols/config:** `sd_login_monitor_new/unref/unrefp/flush/get_fd/get_events/get_timeout`, category filter (`seat|session|uid|machine|NULL`).
- **Dependencies:** `sd-login.h`, `poll(2)`, `clock_gettime(2)`.
- **Integration role:** Change notification trigger; caller must re-query state via `sd_get_*` APIs after wake.
- **Risks / study notes:** Must call `flush()` after wake or loop will wake immediately again; object invalidates FD on unref.

### `sources/base-system/systemd/man/sd_machine_get_class.xml`
- **Purpose:** Gets machine class (`vm`/`container`) and host-side interface indices for a registered machine.
- **Important symbols/config:** `sd_machine_get_class()`, `sd_machine_get_ifindices()`.
- **Dependencies:** `sd-login.h`, `systemd-machined.service(8)`, libc `free`.
- **Integration role:** Runtime introspection for machine-aware policy and networking integration.
- **Risks / study notes:** Requires machine to be registered/running (`-ENXIO`); outputs are dynamically allocated.

### `sources/base-system/systemd/man/sd_notify.xml`
- **Purpose:** Sends service state notifications to manager, including readiness, watchdog, FD store, barriers.
- **Important symbols/config:** `sd_notify*`, `sd_pid_notify*`, `_with_fds`, `_barrier`; key assignments (`READY=1`, `STATUS=`, `FDSTORE=1`, `BARRIER=1`, etc.).
- **Dependencies:** `sd-daemon.h`, `systemd.service(5)`, notify socket env, AF_UNIX/AF_VSOCK transport.
- **Integration role:** Critical control channel for `Type=notify` lifecycle, watchdog pings, restart-safe FD persistence.
- **Risks / study notes:** Return value only reflects enqueueing, not manager acceptance/semantic success. Attribution race exists for short-lived auxiliary processes; use barrier when needed.

### `sources/base-system/systemd/man/sd_path_lookup.xml`
- **Purpose:** Resolves many well-known system/user/search paths via enum IDs.
- **Important symbols/config:** `sd_path_lookup()`, `sd_path_lookup_strv()`, extensive `SD_PATH_*` enum, optional `suffix`.
- **Dependencies:** `sd-path.h`, XDG base/user-dirs env/config, `systemd-path(1)` wrapper.
- **Integration role:** Centralized path policy lookup instead of hardcoded filesystem layout.
- **Risks / study notes:** Can fail on missing envs (`-ENXIO`, e.g. `XDG_RUNTIME_DIR`). Description line names `sd_bus_path_lookup_strv()` appears to be a typo vs `sd_path_lookup_strv()`.

### `sources/base-system/systemd/man/sd_pid_get_owner_uid.xml`
- **Purpose:** Maps PID/pidfd/socket-peer to session/unit/slice/machine/cgroup metadata.
- **Important symbols/config:** `sd_pid_get_*`, `sd_pidfd_get_*`, `sd_peer_get_*` families; `pid=0` means caller process.
- **Dependencies:** `sd-login.h`, `/proc`, pidfd support (`pidfd_open(2)`), cgroup hierarchy semantics.
- **Integration role:** Process identity/context lookup for diagnostics, policy routing, and tenant/session attribution.
- **Risks / study notes:** `sd_peer_get_*` explicitly not authorization-safe (races via `/proc`); pidfd variants are preferred for race-free process pinning.

### `sources/base-system/systemd/man/sd_pidfd_get_inode_id.xml`
- **Purpose:** Retrieves stable 64-bit pidfd inode ID for process identity within current boot.
- **Important symbols/config:** `sd_pidfd_get_inode_id()`, ties to `MAINPIDFDID`/`MANAGERPIDFDID`; added v258.
- **Dependencies:** `sd-daemon.h`, kernel pidfd/pidfs behavior, `fstat(2)` and `name_to_handle_at(2)` considerations.
- **Integration role:** Race-resistant process identification bridge for service-manager protocols.
- **Risks / study notes:** May return `-EOPNOTSUPP` on unsupported kernels/32-bit limitations; validate descriptor is a pidfd (`-EBADF` otherwise).

### `sources/base-system/systemd/man/sd_seat_get_active.xml`
- **Purpose:** Queries active session and capabilities for a seat.
- **Important symbols/config:** `sd_seat_get_active()`, `sd_seat_get_sessions()`, `sd_seat_can_tty()`, `sd_seat_can_graphical()`.
- **Dependencies:** `sd-login.h`, seat/session model, libc `free`.
- **Integration role:** Multi-seat aware session managers and UI/session-routing logic.
- **Risks / study notes:** `seat=NULL` means caller’s seat if available; empty session list may be returned as `NULL` pointer and should be treated as empty.

