# Research: sources/desktop/glib/gio/tests/g-file-info-filesystem-readonly.c

Source group: `group-009792-9221a6804a7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/tests/filter-cat.c`
- **Purpose:** CLI test utility that reads one or more `GFile`s and streams content to stdout, optionally applying decompression, compression, and charset conversion.
- **Important symbols/config:** global options (`--decompress`, `--compress`, `--gzip`, `--from-charset`, `--to-charset`, `--fallback`), `entries[]`, `cat()`, `decompressor_file_info_notify_cb()`.
- **Dependencies:** `GFile`, `GInputStream`, `GConverterInputStream`, `GZlibCompressor/Decompressor`, `GCharsetConverter`, POSIX/Win32 `write()` compatibility.
- **Integration role:** executable-style test helper for filter/converter stream behavior and zlib metadata flow.
- **Risks:** option combinations are permissive (can stack transforms unexpectedly); strong runtime dependence on stream errors/charset validity; error-path resource handling is mostly manual.
- **Study notes:** good reference for chaining `GInputStream` wrappers and for observing gzip file-info via `notify::file-info`.

## `sources/desktop/glib/gio/tests/filter-streams.c`
- **Purpose:** validates base `GFilterInputStream`/`GFilterOutputStream` semantics (sync + async), including ownership and close propagation.
- **Important symbols/config:** minimal concrete subclasses via `G_DEFINE_TYPE`; tests `test_input_filter`, `test_output_filter`, `test_input_async`, `test_output_async`; globals for async callback assertions.
- **Dependencies:** `GMemoryInputStream`, `GMemoryOutputStream`, `GMainLoop`, async read/skip/write/close APIs.
- **Integration role:** regression guard for filter stream core behavior independent of buffered stream overrides.
- **Risks:** heavy dependence on event-loop sequencing; global callback state could hide reentrancy issues if extended.
- **Study notes:** demonstrates `close-base-stream` property effects and async finish API correctness checks.

## `sources/desktop/glib/gio/tests/g-file-info-filesystem-readonly.c`
- **Purpose:** regression test for filesystem readonly attribute refresh across unmount/remount transitions.
- **Important symbols/config:** `test_filesystem_readonly(with_mount_monitor)`, helper `run()`, `fuse_module_loaded()`, optional `GUnixMountMonitor`.
- **Dependencies:** external tools `bindfs` and `fusermount`, FUSE availability (`/dev/fuse`), `g_file_query_filesystem_info()`.
- **Integration role:** verifies GIO mount-state caching/invalidation behavior (with and without running mount monitor).
- **Risks:** environment-sensitive (containers, missing tools, kernel config) causes frequent skip paths; cleanup robustness depends on subprocess success.
- **Study notes:** useful for understanding how mount polling timestamps affect filesystem attribute freshness.

## `sources/desktop/glib/gio/tests/g-file-info.c`
- **Purpose:** broad coverage of `GFileInfo` attribute API, time attributes, xattrs, symlink target setting, plus Windows-specific filesystem edge cases.
- **Important symbols/config:** `test_g_file_info*` family, `test_xattrs`, `test_set_modified_date_time_precision`, `test_set_symlink_target`; Win32-only `test_internal_enhanced_stdio`.
- **Dependencies:** temp files via `g_file_new_tmp()`, `g_file_query_info()`, datetime APIs, optional xattr/symlink/kernel time support, Windows native APIs for reparse/sparse/time limits.
- **Integration role:** central regression suite for correctness and cross-platform consistency of file metadata mapping.
- **Risks:** significant platform variability (unsupported attributes, kernel/filesystem differences); large Win32 branch can be fragile under differing FS semantics.
- **Study notes:** key file to study precision handling (`USEC`/`NSEC`) and how GLib normalizes legacy/OS-specific metadata.

## `sources/desktop/glib/gio/tests/g-file.c`
- **Purpose:** tests `GFile` path/URI normalization, equality, duplication, parse-name UTF-8 guarantees, command-line arg handling, prefix/relative logic, and parent/child traversal.
- **Important symbols/config:** table-driven vectors in `TestPathsWithOper`; helpers `compare_two_files()`, `dup_equals()`, `parse_check_utf8()`, `get_relative_path()`, `roundtrip_parent_child()`.
- **Dependencies:** `g_file_new_for_path/uri/commandline_arg`, `g_file_equal`, `g_file_parse_name`, path encoding behavior.
- **Integration role:** sanity tests for canonicalization and reversible operations over local/URI-backed `GFile`s.
- **Risks:** assumptions are mostly Unix-like; some encoded/locale-sensitive expectations can differ by platform configuration.
- **Study notes:** concise examples for round-tripping `parse_name` and validating relative-path invariants.

## `sources/desktop/glib/gio/tests/g-icon.c`
- **Purpose:** validates `GIcon` string/variant serialization, equality/hash stability, emblem parsing, and loadable icon interfaces.
- **Important symbols/config:** `test_g_icon_to_string`, `test_g_icon_serialize`, `test_themed_icon`, `test_emblemed_icon`, `test_emblem_parsing`, `test_file_icon`, `test_bytes_icon`.
- **Dependencies:** `GFileIcon`, `GThemedIcon`, `GEmblemedIcon`, `GEmblem`, `GBytesIcon`, `GVariant`, async load API for `GLoadableIcon`.
- **Integration role:** ensures icon representations are portable and parseable across IPC/config text boundaries.
- **Risks:** some historical whitespace URI cases are disabled (`#if 0`), indicating unresolved/legacy behavior differences.
- **Study notes:** good reference for exact icon grammar accepted by `g_icon_new_for_string()`.

## `sources/desktop/glib/gio/tests/gapplication-example-actions.c`
- **Purpose:** example app showing `GActionMap` usage with simple and stateful toggle actions.
- **Important symbols/config:** `add_actions()`, `activate_action()`, `activate_toggle_action()`, optional CLI triggers `--simple-action`/`--toggle-action`.
- **Dependencies:** `GApplication`, `GSimpleAction`, action-group introspection/state APIs.
- **Integration role:** educational sample consumed by tests/docs for action activation flow.
- **Risks:** exits early via `exit(0)` in CLI branches (intentional sample style, not robust app lifecycle).
- **Study notes:** demonstrates hold/release around action work and state mutation for boolean action.

## `sources/desktop/glib/gio/tests/gapplication-example-cmdline.c`
- **Purpose:** minimal `G_APPLICATION_HANDLES_COMMAND_LINE` example with remote stdout reply.
- **Important symbols/config:** `command_line()` prints back via `g_application_command_line_print()`, app version set to `"2.3"`.
- **Dependencies:** `GApplicationCommandLine` argument retrieval and return status semantics.
- **Integration role:** baseline sample for command-line signal handling behavior.
- **Risks:** intentionally simplistic; no option parsing or error-handling branches.
- **Study notes:** highlights difference between printing locally (`g_print`) and to invoker (`g_application_command_line_print`).

## `sources/desktop/glib/gio/tests/gapplication-example-cmdline2.c`
- **Purpose:** demonstrates subclassing `GApplication` to implement `local_command_line` preprocessing.
- **Important symbols/config:** `test_local_cmdline()` strips `--local-*` arguments; custom `TestApplication` type overriding `local_command_line`.
- **Dependencies:** mutable `argv` rewriting contract of `local_command_line`; normal `command-line` signal for remote handling.
- **Integration role:** sample for split local-vs-primary argument handling.
- **Risks:** manual argv element shifting is error-prone if expanded to more complex parsing.
- **Study notes:** useful pattern for consuming options before D-Bus forwarding.

## `sources/desktop/glib/gio/tests/gapplication-example-cmdline3.c`
- **Purpose:** async command-line processing example using idle callback + explicit app lifetime management.
- **Important symbols/config:** `my_cmdline_handler()`, `command_line()` with `g_application_hold()` and `g_object_set_data_full(...release...)`.
- **Dependencies:** `GOptionContext` parsing on copied argv, `GApplicationCommandLine` exit status APIs, `g_idle_add`.
- **Integration role:** demonstrates non-blocking command-line processing workflow.
- **Risks:** ownership/lifetime complexity (extra refs, deferred unrefs) can regress if modified carelessly.
- **Study notes:** good template for decoupling expensive cmdline handling from signal stack.

## `sources/desktop/glib/gio/tests/gapplication-example-cmdline4.c`
- **Purpose:** shows built-in option registration, `--help` text customization, local option short-circuit, and primary command-line option dict usage.
- **Important symbols/config:** `handle_local_options()` handles `--version`; `command_line()` checks `"flag"` in options dict; rich option context metadata setters.
- **Dependencies:** `g_application_add_main_option_entries`, `GVariantDict` lookup.
- **Integration role:** canonical sample for help/version/flag behavior in GApplication-based CLIs.
- **Risks:** uses `guint32 count` with boolean lookups (works here but type naming can confuse maintenance).
- **Study notes:** illustrates recommended local fast-path return (`EXIT_SUCCESS` vs `-1` passthrough).

## `sources/desktop/glib/gio/tests/gapplication-example-dbushooks.c`
- **Purpose:** demonstrates overriding `dbus_register`/`dbus_unregister` hooks in a `GApplication` subclass.
- **Important symbols/config:** `test_application_dbus_register()`, `test_application_dbus_unregister()`, explicit parent chaining.
- **Dependencies:** `GDBusConnection`, object path lifecycle.
- **Integration role:** sample for apps exporting additional D-Bus objects during registration.
- **Risks:** hook misuse can break registration or leak exports if chaining/cleanup omitted.
- **Study notes:** concise reference for required superclass call order.

## `sources/desktop/glib/gio/tests/gapplication-example-open.c`
- **Purpose:** minimal example for `G_APPLICATION_HANDLES_OPEN` and `open` signal file URI iteration.
- **Important symbols/config:** `app_open()` prints `g_file_get_uri()` for each file.
- **Dependencies:** `GFile`, open-signal dispatch semantics.
- **Integration role:** doc/test sample for file-open activation path.
- **Risks:** no hint usage or error branch; lifecycle notes left as comments.
- **Study notes:** basic scaffold for desktop “open with files” behavior.

## `sources/desktop/glib/gio/tests/gapplication.c`
- **Purpose:** comprehensive `GApplication` test suite for registration, app-id validation, local actions, command-line paths, busy state, replacement, and D-Bus method handling.
- **Important symbols/config:** many focused tests (`test_nodbus`, `test_noappid`, `test_registered`, `test_help`, `test_replace`, `test_dbus_*`, etc.); several legacy flaky tests disabled via `#if 0`.
- **Dependencies:** `gdbus-tests.h`, `gdbus-sessionbus.h`, `GTestDBus`, subprocess APIs, `GActionMap`, D-Bus message construction.
- **Integration role:** core behavior contract for `GApplication` in both local and D-Bus-mediated scenarios.
- **Risks:** async/subprocess interactions can be timing-sensitive; disabled blocks indicate historical race issues.
- **Study notes:** strongest single reference for nuanced `GApplication` semantics (`command_line_done`, replacement policy, action activation parameter typing).

## `sources/desktop/glib/gio/tests/gdbus-address-get-session.c`
- **Purpose:** tests how session bus address discovery works under Unix mock environments and Win32 autolaunch.
- **Important symbols/config:** `print_address()`, Unix setup helpers for fake `XDG_RUNTIME_DIR` socket and mock `dbus-launch`, Win32 cleanup helper.
- **Dependencies:** environment variables (`DISPLAY`, `DBUS_SESSION_BUS_ADDRESS`, `XDG_RUNTIME_DIR`, `PATH`), Unix sockets, test subprocess traps.
- **Integration role:** regression coverage for address fallback priority and escaping behavior.
- **Risks:** high dependence on environment mutation and platform-specific behavior.
- **Study notes:** clarifies that tests avoid host dbus binaries by mocking discovery paths.

## `sources/desktop/glib/gio/tests/gdbus-addresses.c`
- **Purpose:** validates D-Bus address syntax parsing, transport support checks, and value escaping.
- **Important symbols/config:** `assert_is_supported_address()`, `assert_not_supported_address()`, transport-specific tests (`unix`, `tcp`, `nonce-tcp`, `autolaunch`, mixed), `g_dbus_address_escape_value`.
- **Dependencies:** address parser/validator APIs; Unix-only transport support checks gated by platform.
- **Integration role:** parser contract tests for accepted/rejected address forms and diagnostics.
- **Risks:** strict string-level expectations can break with parser policy changes.
- **Study notes:** useful matrix of valid/invalid key combinations per transport.

## `sources/desktop/glib/gio/tests/gdbus-auth-mechanism-sha1.c`
- **Purpose:** targeted hardening test for `GDBusAuthMechanismSha1` malformed server challenge handling.
- **Important symbols/config:** private vfunc wrappers (`dbus_auth_mechanism_*`), vector table of malformed challenge strings and expected reject prefixes.
- **Dependencies:** internal headers (`gdbusauthmechanism*.h`), mechanism type registration side-effect (brief real bus connect), `session_bus_up/down`.
- **Integration role:** negative-path security/regression coverage for auth challenge parser.
- **Risks:** relies on private/internal API and exact reject-message prefixes (potential brittleness).
- **Study notes:** strong example of fuzz-like table testing for parser rejection states.

## `sources/desktop/glib/gio/tests/gdbus-auth.c`
- **Purpose:** tests client/server auth mechanism negotiation (`EXTERNAL`, `DBUS_COOKIE_SHA1`, `ANONYMOUS`) over a temporary `GDBusServer`.
- **Important symbols/config:** `server_new_for_mechanism()`, `server_on_allow_mechanism()`, threaded client connect (`test_auth_client_thread_func`), temp cookie keyring env setup/teardown.
- **Dependencies:** `GDBusServer`, `GDBusAuthObserver`, threads, Unix tmpdir or `nonce-tcp` fallback on non-Unix.
- **Integration role:** mechanism-level interoperability and policy enforcement regression tests.
- **Risks:** thread + mainloop coordination could hang if negotiation regresses; cleanup assumes POSIX unlink/rmdir success.
- **Study notes:** good reference for constraining allowed auth mechanisms via observer callbacks.

## `sources/desktop/glib/gio/tests/gdbus-bz627724.c`
- **Purpose:** regression test for bug 627724 around bus acquisition from class initialization context.
- **Important symbols/config:** custom `MyObject` type with `g_bus_get_sync()` in `class_init`, `the_connection` global, `test_bz627724()`.
- **Dependencies:** session bus helpers from `gdbus-tests.h`.
- **Integration role:** guards against deadlock/reentrancy regressions in initialization paths.
- **Risks:** global state (`the_connection`) makes ordering assumptions explicit.
- **Study notes:** minimal repro-style test design focused on one historical failure mode.

## `sources/desktop/glib/gio/tests/gdbus-close-pending.c`
- **Purpose:** stress regression test for closing/unref’ing a D-Bus connection while writes are pending.
- **Important symbols/config:** custom `MyIOStream`, `MySlowCloseOutputStream` (sync+async delayed close), fixture-driven `test_once()` loop, `N_REPEATS`/`N_REPEATS_SLOW`.
- **Dependencies:** Unix-only pipe streams (`g_unix_open_pipe`, `gunix*stream`), custom I/O stream wrappers, `GDBusConnection`.
- **Integration role:** race-condition reproducer ensuring pending output doesn’t break close semantics.
- **Risks:** intentionally timing-sensitive; repeated loops can be flaky/performance-heavy in constrained CI.
- **Study notes:** valuable for understanding shutdown behavior under concurrent message send + stream close.

## `sources/desktop/glib/gio/tests/gdbus-connection-flush-helper.c`
- **Purpose:** tiny helper binary for flush-related tests; emits a signal then flushes synchronously and exits immediately.
- **Important symbols/config:** `g_dbus_connection_emit_signal()`, `g_dbus_connection_flush_sync()`.
- **Dependencies:** session bus availability.
- **Integration role:** subprocess utility used by other flush regression scenarios.
- **Risks:** assumes bus connect succeeds; no defensive fallback behavior.
- **Study notes:** intentionally minimal to isolate flush-before-exit behavior.

## `sources/desktop/glib/gio/tests/gdbus-connection-flush.c`
- **Purpose:** regression test for GNOME#662395 ensuring `g_dbus_connection_flush*()` honors queued/busy writes.
- **Important symbols/config:** instrumented `MyOutputStream` tracks bytes `started`/`finished`/`flushed`; global write lock to force blocked writes; tests `test_flush_busy` and `test_flush_idle`.
- **Dependencies:** custom `test-io-stream.h` and `test-pipe-unix.h`, async connection setup, worker-threaded DBus output behavior.
- **Integration role:** validates flush ordering guarantees with in-flight and queued messages.
- **Risks:** lock/timing choreography is subtle; regressions may appear as intermittent stalls/asserts.
- **Study notes:** strong model for asserting stream-level invariants around higher-level D-Bus flush APIs.

