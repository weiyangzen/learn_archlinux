# Research: sources/base-system/systemd/src/journal/fuzz-journald-stream.options

Source group: `group-008679-9a6c510d36a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/journal/bsod.c`
- **Purpose:** Implements `systemd-bsod`: find first current-boot emergency (`PRIORITY=0`, `_UID=0`) journal message and render a fullscreen blue-screen style TTY view plus QR code.
- **Key symbols/config:** `arg_continuous`, `arg_tty`; `acquire_first_emergency_log_message()`, `find_next_free_vt()`, `display_emergency_message_fullscreen()`, `parse_argv()`, `run()`.
- **Dependencies/integration:** Uses `sd-journal` query APIs, terminal/VT ioctls (`VT_GETSTATE`, `VT_ACTIVATE`, `TIOCGWINSZ`), `qrcode-util`, shared option parser.
- **Risks/study notes:** VT switching and cursor writes are best-effort in parts; if no emergency entries and not `--continuous`, exits quietly. Confirm behavior on systems without multiple VTs or non-standard consoles.

### FILE: `sources/base-system/systemd/src/journal/cat.c`
- **Purpose:** `systemd-cat` wrapper: execute command (or `cat`) with stdout/stderr connected to journald stream FDs.
- **Key symbols/config:** `arg_identifier`, `arg_namespace`, `arg_priority`, `arg_stderr_priority`, `arg_level_prefix`; `sd_journal_stream_fd_with_namespace()`.
- **Dependencies/integration:** Rearranges stdio via `rearrange_stdio()`, sets `JOURNAL_STREAM`, then `execvp()`.
- **Risks/study notes:** Exec failure path restores stderr via `saved_stderr`; differing stdout/stderr priorities create two stream FDs.

### FILE: `sources/base-system/systemd/src/journal/fuzz-journald-audit.c`
- **Purpose:** LibFuzzer entrypoint for audit-string parser.
- **Key symbols/config:** `LLVMFuzzerTestOneInput()`, `dummy_manager_new()`, `process_audit_string()`.
- **Dependencies/integration:** Hooks fuzz harness into journald audit code via shared `fuzz-journald-util`.
- **Risks/study notes:** No size guard; relies on downstream parser checks.

### FILE: `sources/base-system/systemd/src/journal/fuzz-journald-kmsg.c`
- **Purpose:** Fuzzes kernel message record parser.
- **Key symbols/config:** Calls `dev_kmsg_record()` with fuzzer bytes.
- **Dependencies/integration:** Uses dummy `Manager`.
- **Risks/study notes:** Explicit `size==0` early return; valuable for parser hardening of comma/semicolon structured input.

### FILE: `sources/base-system/systemd/src/journal/fuzz-journald-native-fd.c`
- **Purpose:** Fuzzes native journald file ingestion path with both sealed memfd and regular temp file.
- **Key symbols/config:** `manager_process_native_file()`, synthetic `ucred`.
- **Dependencies/integration:** `memfd_new_and_seal()`, `mkostemp_safe()`, `write/lseek`.
- **Risks/study notes:** Exercises two fd trust modes (sealed/unsealed), good coverage for fd-based protocol handling.

### FILE: `sources/base-system/systemd/src/journal/fuzz-journald-native.c`
- **Purpose:** Fuzzes native message parser (buffer API, not fd API).
- **Key symbols/config:** `fuzz_journald_processing_function(..., manager_process_native_message)`.
- **Dependencies/integration:** Shared harness utility.
- **Risks/study notes:** Skips zero-length inputs; coverage depends on parser entry constraints.

### FILE: `sources/base-system/systemd/src/journal/fuzz-journald-stream.c`
- **Purpose:** Fuzzes stdout stream transport processing via socketpair + event loop.
- **Key symbols/config:** `stdout_stream_install()`, `sd_event_run()`, `SIOCINQ` drain loop.
- **Dependencies/integration:** Journald stream subsystem and event engine.
- **Risks/study notes:** Bounded input size (`1..65536`) to avoid pathological runs; tests stream termination path.

### FILE: `sources/base-system/systemd/src/journal/fuzz-journald-stream.options`
- **Purpose:** LibFuzzer config for stream target.
- **Key symbols/config:** `max_len = 65536`.
- **Dependencies/integration:** Matches stream harness size bounds.
- **Risks/study notes:** Keep consistent with code guard to avoid skew.

### FILE: `sources/base-system/systemd/src/journal/fuzz-journald-syslog.c`
- **Purpose:** Fuzzes syslog message parser path.
- **Key symbols/config:** `manager_process_syslog_message` callback.
- **Dependencies/integration:** Shared fuzz utility.
- **Risks/study notes:** Good target for legacy syslog parsing robustness.

### FILE: `sources/base-system/systemd/src/journal/fuzz-journald-util.c`
- **Purpose:** Common fuzz harness helper to create minimal `Manager` and invoke processing callbacks.
- **Key symbols/config:** `dummy_manager_new()`, `fuzz_journald_processing_function()`.
- **Dependencies/integration:** `manager_new()`, `manager_merge_configs()`, `sd_event_default()`.
- **Risks/study notes:** Forces `STORAGE_NONE` to avoid disk side effects; helper centralizes manager setup assumptions.

### FILE: `sources/base-system/systemd/src/journal/fuzz-journald-util.h`
- **Purpose:** Declarations for fuzz helpers and callback type.
- **Key symbols/config:** `journal_process_t` signature matches message handlers.
- **Dependencies/integration:** Includes `journald-manager.h`.
- **Risks/study notes:** Signature drift here would break multiple fuzz targets.

### FILE: `sources/base-system/systemd/src/journal/journalctl-authenticate.c`
- **Purpose:** Implements `journalctl --setup-keys` for forward-secure sealing (FSS) key material generation/output.
- **Key symbols/config:** `action_setup_keys()`, `format_key()`, `arg_interval`, `arg_force`, JSON output support.
- **Dependencies/integration:** `FSPRG_*`, machine/boot ID APIs, tmpfile linking, optional QR output.
- **Risks/study notes:** Compiled only with `HAVE_GCRYPT`; handles key file existence and secure attributes, but operator must safely store printed verification key.

### FILE: `sources/base-system/systemd/src/journal/journalctl-authenticate.h`
- **Purpose:** Exposes `action_setup_keys()`.
- **Dependencies/integration:** Consumed by `journalctl.c` action dispatch.
- **Risks/study notes:** Minimal API surface.

### FILE: `sources/base-system/systemd/src/journal/journalctl-catalog.c`
- **Purpose:** Catalog DB management/listing actions for `journalctl`.
- **Key symbols/config:** `action_update_catalog()`, `action_list_catalog()`, env overrides `SYSTEMD_CATALOG`, `SYSTEMD_CATALOG_SOURCES`.
- **Dependencies/integration:** `catalog_update`, `catalog_list(_items)`, pager.
- **Risks/study notes:** Behavior depends on env at runtime; root prefixing via `arg_root`.

### FILE: `sources/base-system/systemd/src/journal/journalctl-catalog.h`
- **Purpose:** Declares catalog actions.
- **Integration:** Used by central action switch.
- **Risks/study notes:** None beyond interface consistency.

### FILE: `sources/base-system/systemd/src/journal/journalctl-filter.c`
- **Purpose:** Builds journal match graph from CLI filters (boot, invocation, units, priorities, facilities, dmesg, identifiers, raw matches/paths).
- **Key symbols/config:** `journal_add_unit_matches()`, `add_filters()`, helpers like `add_matches_for_path/device/executable`.
- **Dependencies/integration:** Heavy use of `sd_journal_add_match/disjunction/conjunction`; unit glob expansion via `get_possible_units()`.
- **Risks/study notes:** Match graph correctness is subtle; avoids accidental “match all” by returning `-ENODATA` when unit filter resolved nothing. Path-based filters unsupported with `--root/--machine`.

### FILE: `sources/base-system/systemd/src/journal/journalctl-filter.h`
- **Purpose:** Declares unit-match builder and top-level `add_filters()`.
- **Integration:** Used by `journalctl-show` and varlink server.
- **Risks/study notes:** Shared contract across CLI and IPC paths.

### FILE: `sources/base-system/systemd/src/journal/journalctl-misc.c`
- **Purpose:** Implements non-streaming journalctl actions: header, verify, disk usage, list boots/fields/field names/invocations/namespaces.
- **Key symbols/config:** `action_verify()`, `action_list_boots()`, `show_log_ids()`, `action_list_namespaces()`.
- **Dependencies/integration:** `acquire_journal()`, verification APIs, table/pager utilities.
- **Risks/study notes:** Verification output changes with FSS key presence; namespace discovery relies on directory naming conventions.

### FILE: `sources/base-system/systemd/src/journal/journalctl-misc.h`
- **Purpose:** Declares misc action entry points.
- **Integration:** Central dispatcher in `journalctl.c`.
- **Risks/study notes:** Keep declarations aligned with implemented actions.

### FILE: `sources/base-system/systemd/src/journal/journalctl-show.c`
- **Purpose:** Core log display engine (`journalctl` default action), including seek logic, output loop, follow mode event loop, cursor update, grep filtering.
- **Key symbols/config:** `Context`, `seek_journal()`, `show()`, `setup_event()`, signal sync-on-exit varlink flow.
- **Dependencies/integration:** `add_filters()`, `show_journal_entry()`, `sd_event`, `sd_journal_process/wait` semantics.
- **Risks/study notes:** Complex state machine around `--since/--until/--lines/--reverse/--follow`; easy regression area. Contains safeguards for cursor edge cases and rotated file descriptor retention.

### FILE: `sources/base-system/systemd/src/journal/journalctl-show.h`
- **Purpose:** Declares `action_show()`.
- **Integration:** Default action dispatch.
- **Risks/study notes:** None.

### FILE: `sources/base-system/systemd/src/journal/journalctl-util.c`
- **Purpose:** Shared journalctl helpers for opening journals, boot/invocation resolution, unit glob resolution, UTC formatting.
- **Key symbols/config:** `acquire_journal()`, `journal_acquire_boot()`, `journal_acquire_invocation()`, `get_possible_units()`, `acquire_unit()`.
- **Dependencies/integration:** Bridges global args in `journalctl.h` with `sd-journal` open/find APIs.
- **Risks/study notes:** Many branches by source mode (`--directory`, `--file`, `--machine`, `--namespace`); option interaction bugs likely surface here first.

### FILE: `sources/base-system/systemd/src/journal/journalctl-util.h`
- **Purpose:** Declares shared helpers and unit-field NULSTR constants (`SYSTEM_UNITS*`, `USER_UNITS*`).
- **Integration:** Used by filtering/misc/varlink codepaths.
- **Risks/study notes:** Field lists define glob expansion superset; omissions can cause missed unit matches.

### FILE: `sources/base-system/systemd/src/journal/journalctl-varlink-server.c`
- **Purpose:** Implements varlink method `io.systemd.JournalAccess.GetEntries`.
- **Key symbols/config:** `GetEntriesParameters`, JSON dispatch table, `limit` cap (10000), optional priority and unit filters.
- **Dependencies/integration:** Reuses `journal_add_unit_matches()`, emits entries via `journal_entry_to_json()` and streaming varlink replies.
- **Risks/study notes:** Requires `SD_VARLINK_METHOD_MORE`; validation around `uid` + `userUnits` in system scope is explicit.

### FILE: `sources/base-system/systemd/src/journal/journalctl-varlink-server.h`
- **Purpose:** Declares varlink method handler.
- **Integration:** Bound by `journalctl.c` varlink server setup.
- **Risks/study notes:** Signature must match varlink callback ABI.

### FILE: `sources/base-system/systemd/src/journal/journalctl-varlink.c`
- **Purpose:** Client-side varlink helpers and actions (`flush`, `relinquish-var`, `rotate`, `sync`) plus local vacuum handling.
- **Key symbols/config:** `varlink_connect_journal()`, action_* functions, namespace-aware socket path.
- **Dependencies/integration:** Calls journald varlink methods by name; uses `acquire_journal()` for vacuum directory enumeration.
- **Risks/study notes:** Some actions reject `--machine`/`--namespace`; `action_sync` tolerates namespace disconnect as already-synced case.

### FILE: `sources/base-system/systemd/src/journal/journalctl-varlink.h`
- **Purpose:** Declarations for varlink action helpers.
- **Integration:** Used by main action dispatcher.
- **Risks/study notes:** None.

### FILE: `sources/base-system/systemd/src/journal/journalctl.c`
- **Purpose:** Main `journalctl` program: global args, CLI parsing, varlink-server mode, image-root handling, action dispatch.
- **Key symbols/config:** Large global `arg_*` set, `parse_id_descriptor()`, `parse_lines()`, `parse_argv()`, `run()`.
- **Dependencies/integration:** Central coordinator across show/misc/catalog/auth/varlink modules.
- **Risks/study notes:** High-complexity option interaction and validation matrix; global mutable state means ordering effects matter (e.g., `--grep` alters reverse behavior).

### FILE: `sources/base-system/systemd/src/journal/journalctl.h`
- **Purpose:** Shared enum/state declarations for `journalctl` modules.
- **Key symbols/config:** `JournalctlAction`, extern `arg_*`, inline `arg_lines_needs_seek_end()`.
- **Dependencies/integration:** Backbone header coupling all journalctl submodules.
- **Risks/study notes:** Tight coupling via globals; refactors should reduce hidden side effects.

### FILE: `sources/base-system/systemd/src/journal/journald-audit.c`
- **Purpose:** Ingests kernel audit netlink messages, parses audit text into structured journal fields, optionally controls kernel audit enablement.
- **Key symbols/config:** `process_audit_string()`, `map_all_fields()`, `manager_process_audit_message()`, `manager_open_audit()`, `manager_set_kernel_audit()`.
- **Dependencies/integration:** Netlink AUDIT socket, field mapping tables (`map_fields_kernel/userspace`), dispatch via `manager_dispatch_message()`.
- **Risks/study notes:** Parsing is permissive with fallback generic mapping; sender credential/address checks are critical trust boundary.

### FILE: `sources/base-system/systemd/src/journal/journald-audit.h`
- **Purpose:** Declares audit ingestion/control APIs.
- **Integration:** Used by manager/config reload paths.
- **Risks/study notes:** Minimal.

### FILE: `sources/base-system/systemd/src/journal/journald-client.c`
- **Purpose:** Parses per-unit log filter regex lists from cgroup xattr and evaluates allow/deny logic per message.
- **Key symbols/config:** `client_context_read_log_filter_patterns()`, `client_context_check_keep_log()`.
- **Dependencies/integration:** xattr key `user.journald_log_filter_patterns`, PCRE2 pattern compile/match.
- **Risks/study notes:** Binary xattr format uses `0xff` delimiter between two nulstr lists; malformed xattr safely rejected.

### FILE: `sources/base-system/systemd/src/journal/journald-client.h`
- **Purpose:** Declares client filter APIs.
- **Integration:** Used from client context refresh path.
- **Risks/study notes:** None.

### FILE: `sources/base-system/systemd/src/journal/journald-config.c`
- **Purpose:** Journald config defaults, merge precedence (cmdline > conf > creds), reload handling, parser callbacks.
- **Key symbols/config:** `manager_merge_configs()`, `manager_load_config()`, `manager_dispatch_reload_signal()`, parse callbacks (`config_parse_line_max`, `config_parse_compress`, `config_parse_forward_to_socket`).
- **Dependencies/integration:** config parser infra, kernel cmdline parsing, journald subsystem reconfigure hooks (kmsg/audit/socket/client/journal reopen).
- **Risks/study notes:** Merge logic has many tristate/zero semantics; reload correctness depends on preserving old values for differential reconfiguration.

### FILE: `sources/base-system/systemd/src/journal/journald-config.h`
- **Purpose:** Config model/types (`JournalConfig`, `Storage`, `SplitMode`, `AuditSetMode`) and parser declarations.
- **Integration:** Shared schema for manager/config parser/gperf table.
- **Risks/study notes:** Struct field offsets are consumed by gperf-generated parser table; reorder with care.

### FILE: `sources/base-system/systemd/src/journal/journald-console.c`
- **Purpose:** Forwards selected journal messages to console/TTY with optional printk-style timestamp and coloring.
- **Key symbols/config:** `manager_forward_console()`, `prefix_timestamp()`.
- **Dependencies/integration:** Uses `m->config.max_level_console`, `m->config.tty_path`, opens terminal per message.
- **Risks/study notes:** Per-message open/close intentionally minimizes SAK-related kill window; write failures are debug-logged only.

### FILE: `sources/base-system/systemd/src/journal/journald-console.h`
- **Purpose:** Declares console forwarding API.
- **Integration:** Called from dispatch pipeline where forwarding enabled.
- **Risks/study notes:** None.

### FILE: `sources/base-system/systemd/src/journal/journald-context.c`
- **Purpose:** PID-keyed client metadata cache (UID/GID, comm/exe/cmdline, cgroup/unit/session, invocation, SELinux, extra fields, rate limits, regex filters), with LRU and pinning.
- **Key symbols/config:** `ClientContext` lifecycle (`client_context_get/acquire/release`), refresh policy (`REFRESH_USEC=1s`, `MAX_USEC=5s`), size cap logic.
- **Dependencies/integration:** `/proc`, cgroup APIs, `/run/systemd/units/*` symlink/files, client filter loader, manager reload hook.
- **Risks/study notes:** Subtle PID reuse/staleness tradeoff; pinned contexts may exceed nominal cache cap. Critical for performance and attribution accuracy.

### FILE: `sources/base-system/systemd/src/journal/journald-context.h`
- **Purpose:** Defines `ClientContext` struct and cache API.
- **Key symbols/config:** Inline helpers for extra-field count and per-client priority filtering.
- **Dependencies/integration:** Core type used across journald ingestion/dispatch.
- **Risks/study notes:** Large shared struct; ABI-like internal coupling across C files.

### FILE: `sources/base-system/systemd/src/journal/journald-forward.h`
- **Purpose:** Forward declarations for journald core types/enums.
- **Integration:** Reduces include cycles between modules.
- **Risks/study notes:** Keep in sync with concrete definitions.

### FILE: `sources/base-system/systemd/src/journal/journald-gperf.gperf`
- **Purpose:** Declarative mapping from `journald.conf` keys to parse functions and `JournalConfig` offsets.
- **Key symbols/config:** `Journal.*` directives (Storage, Compress, Audit, rate limits, forwarding, max levels, SplitMode, LineMax).
- **Dependencies/integration:** Generates `journald_gperf_lookup()` consumed by config parser.
- **Risks/study notes:** Offset-based wiring is fragile to struct changes; legacy key `Journal.RateLimitInterval` preserved.

### FILE: `sources/base-system/systemd/src/journal/journald-kmsg.c`
- **Purpose:** Handles `/dev/kmsg` IO: forward messages to kernel log, ingest kernel log records into journal, track kernel seqnum, reopen logic on config changes.
- **Key symbols/config:** `manager_forward_kmsg()`, `dev_kmsg_record()`, `manager_open_dev_kmsg()`, `manager_reopen_dev_kmsg()`, `manager_open_kernel_seqnum()`.
- **Dependencies/integration:** Syslog parsing, udev enrichment via `_KERNEL_DEVICE`, event-loop IO source, sync request timestamp revalidation.
- **Risks/study notes:** Complex parser for kernel record format; anti-loop handling for journald’s own messages and missed-message detection via seqnum are critical.

### FILE: `sources/base-system/systemd/src/journal/journald-kmsg.h`
- **Purpose:** Declares kmsg open/flush/reopen, forwarding, seqnum, parser entry APIs.
- **Integration:** Used by manager init/reload and fuzz target.
- **Risks/study notes:** Interface spans both ingest and emit paths.

