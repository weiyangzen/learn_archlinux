# Research: sources/base-system/dbus/test/internals/marshal-recursive.c

Source group: `group-001460-bf6cb4ef2ce2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dbus/test/internals/dbus-message-util.c`
- **Purpose:** Large internal unit test suite for `DBusMessage` and `DBusMessageLoader`, including marshalling/demarshalling, iterator behavior, signatures, arrays/structs, validity classification, leak checks, and corpus-based raw message parsing.
- **Important symbols/config:** `_dbus_message_test()`, `try_message_data()`, `foreach_message_file()`, `verify_test_message*()`, `DBusValidity` tracking (`validities_seen[]`), `DBUS_ENABLE_EMBEDDED_TESTS`, optional `HAVE_UNIX_FD_PASSING`.
- **Dependencies:** Deeply tied to private internals (`dbus-message-private.h`, loader internals, marshal internals, `dbus-test` helpers, `dbus-message-factory.h`).
- **Integration role:** Core “message internals” test logic used by `message-internals.c`; validates behavior against synthetic factory messages and on-disk `.message-raw` samples.
- **Risks:** High maintenance burden; relies on private structures/behavior and exact expected validity reasons. Platform-conditional FD paths can diverge.
- **Study notes:** Start with `_dbus_message_test()` control flow, then trace helper triad (`check_have_valid_message` / `check_invalid_message` / `check_incomplete_message`) and the 3 feed modes (1-byte, all-at-once, 2-byte chunking).

### `sources/base-system/dbus/test/internals/dbus-message-util.h`
- **Purpose:** Exposes message internal test entrypoint.
- **Important symbols/config:** `dbus_bool_t _dbus_message_test (const char *test_data_dir);`
- **Dependencies:** `dbus-types.h`.
- **Integration role:** Included by the test runner in `message-internals.c`.
- **Risks:** Minimal; only declaration coupling.
- **Study notes:** Acts as a bridge between monolithic test implementation and test harness.

### `sources/base-system/dbus/test/internals/dbus-string-util.c`
- **Purpose:** Embedded tests for `DBusString` utility APIs (mutation, copy/move/replace, search, line parsing, hex encode/decode, compaction, case conversion, split, etc.).
- **Important symbols/config:** `_dbus_string_test()`, `test_hex_roundtrip()`, `test_roundtrips()`, `_DBUS_STRING_DEFINE_STATIC`, `DBUS_ENABLE_EMBEDDED_TESTS`.
- **Dependencies:** `dbus-string` private/public internals and `misc-internals.h`.
- **Integration role:** Covers broad low-level string primitive behavior used across libdbus internals.
- **Risks:** Very behavior-specific expectations (lengths/content) can break during refactors; many edge-case assertions.
- **Study notes:** Good reference for expected semantics of `_dbus_string_replace_len`, `_dbus_string_find_*`, and compacting behavior.

### `sources/base-system/dbus/test/internals/dbus-sysdeps-util.c`
- **Purpose:** Embedded tests for sysdeps path helpers (`dirname`, absolute-path detection) with Windows/Unix variants.
- **Important symbols/config:** `_dbus_sysdeps_test()`, `check_dirname()`, `check_path_absolute()`, `DBUS_WIN`.
- **Dependencies:** `dbus-sysdeps.h`, `dbus-string`, `dbus-test`.
- **Integration role:** Validates portability-sensitive path parsing logic.
- **Risks:** OS-specific expected strings; path normalization differences are fragile.
- **Study notes:** Useful to understand intended cross-platform behavior for separators and drive-letter handling.

### `sources/base-system/dbus/test/internals/desktop-file.c`
- **Purpose:** GLib-based tests for desktop-file parser in bus code, including valid/invalid syntax and value retrieval.
- **Important symbols/config:** Includes `bus/desktop-file.c` directly, `BusDesktopFile`, `bus_desktop_file_load/get_raw/get_string`, table-driven `valid_content[]` / `invalid_content[]`.
- **Dependencies:** GLib test framework and bus desktop-file implementation.
- **Integration role:** Verifies parser correctness for service metadata handling.
- **Risks:** Directly including production `.c` couples test build tightly to source layout and static symbols.
- **Study notes:** Table-driven corpus clearly documents accepted/rejected section syntax and key-value behavior.

### `sources/base-system/dbus/test/internals/hash.c`
- **Purpose:** Standalone test binary for internal hash table implementations (string/int/uintptr keys), iteration, mutation, growth/shrink behavior.
- **Important symbols/config:** `_dbus_hash_test()`, `count_entries()`, `steal()`, `_dbus_hash_iter_*`, `N_HASH_KEYS=5000`.
- **Dependencies:** `dbus-hash`, internal test harness.
- **Integration role:** Stress/regression coverage for hash table correctness and iterator APIs.
- **Risks:** Intentionally quadratic sections (`count_entries` in loops) make runtime slow; potential flakiness under constrained CI.
- **Study notes:** Good map of supported hash APIs and iterator mutation contract.

### `sources/base-system/dbus/test/internals/marshal-recursive.c`
- **Purpose:** Thin test runner wrapper for marshal-recursive utility tests.
- **Important symbols/config:** `DBusTestCase test = { "marshal-recursive", _dbus_marshal_recursive_test }`.
- **Dependencies:** `dbus-marshal-recursive-util.h`, common test harness.
- **Integration role:** Separate executable entrypoint to run recursive marshalling test suite.
- **Risks:** Minimal here; risk lives in referenced util implementation.
- **Study notes:** Treat as harness glue, not logic location.

### `sources/base-system/dbus/test/internals/mempool.c`
- **Purpose:** Embedded performance-style test comparing malloc/free vs mempool alloc/dealloc for multiple element sizes, with optional verbose timing.
- **Important symbols/config:** `_dbus_mem_pool_test()`, `time_for_size()`, `_dbus_mem_pool_new(..., zeroed)`, `DBUS_ENABLE_VERBOSE_MODE`.
- **Dependencies:** `dbus-mempool`, internals.
- **Integration role:** Primarily sanity + comparative timing signal for memory-pool subsystem.
- **Risks:** Not deterministic benchmarking; mostly informative unless assertions fail.
- **Study notes:** Demonstrates intended mempool API lifecycle and zeroed/non-zeroed modes.

### `sources/base-system/dbus/test/internals/message-internals.c`
- **Purpose:** Test executable entrypoint for message internals suite.
- **Important symbols/config:** Hooks `_dbus_message_test` as `"message"` test case.
- **Dependencies:** `dbus-message-util.h`, test harness.
- **Integration role:** Build target wrapper around the heavy message test logic.
- **Risks:** Minimal.
- **Study notes:** Follow into `dbus-message-util.c` for real behavior.

### `sources/base-system/dbus/test/internals/misc-internals.c`
- **Purpose:** Aggregated internal test runner plus implementations for list/version/server/signature/userdb/transport tests.
- **Important symbols/config:** `_dbus_list_test()`, `_dbus_misc_test()`, `_dbus_server_test()`, `_dbus_signature_test()`, optional Unix-only tests, `tests[]` registry.
- **Dependencies:** Broad internal/private APIs (`dbus-connection-internal`, `dbus-userdb`, marshalling/auth/etc via `misc-internals.h`).
- **Integration role:** Central “kitchen sink” internals test binary orchestrating many subsystem checks.
- **Risks:** Broad scope means failures can be hard to localize; OS and build-flag variability (`DBUS_UNIX`, `DBUS_ENABLE_EMBEDDED_TESTS`).
- **Study notes:** Start from `tests[]` to see enabled coverage; each helper function corresponds to a subsystem contract.

### `sources/base-system/dbus/test/internals/misc-internals.h`
- **Purpose:** Forward declarations for internal test functions shared across internals test sources.
- **Important symbols/config:** Prototypes like `_dbus_address_test`, `_dbus_mem_pool_test`, `_dbus_string_test`, `_dbus_sysdeps_test`, `_dbus_sha_test`.
- **Dependencies:** `dbus-types.h`.
- **Integration role:** Loose coupling/header for cross-file test composition.
- **Risks:** Declaration drift if signatures change.
- **Study notes:** Quick index of available subsystem tests.

### `sources/base-system/dbus/test/internals/printf.c`
- **Purpose:** Regression test for `_dbus_printf_string_upper_bound` and 64-bit printf formatting behavior.
- **Important symbols/config:** `do_test()`, `print64()`, large static `X_TIMES_*` macros, TAP output.
- **Dependencies:** `dbus-internals`, `dbus-string`, `test-utils`.
- **Integration role:** Guards sizing logic used before formatted writes and checks integer modifier correctness.
- **Risks:** Format behavior can vary by platform/libc if assumptions change.
- **Study notes:** Useful when touching printf wrappers or integer format macros.

### `sources/base-system/dbus/test/internals/refs.c`
- **Purpose:** Multi-threaded regression tests for thread-safe refcounting across connections, servers, messages, and pending calls.
- **Important symbols/config:** `N_THREADS=200`, `N_REFS=10000`, thread worker funcs (`ref_thread/cycle_thread/unref_thread`), slot-based `last_unref` callback, public vs unlocked internal APIs.
- **Dependencies:** GLib threads, dbus internal locking APIs, connection/server/pending internals.
- **Integration role:** High-contention correctness test for lifecycle/refcount races.
- **Risks:** Stress-test runtime and possible platform slowness; Windows scales down loops conditionally.
- **Study notes:** Valuable for understanding intended locking discipline for `_unlocked` ref/unref paths.

### `sources/base-system/dbus/test/internals/server-oom.c`
- **Purpose:** Targeted OOM-path tests for `dbus_server_listen()` across TCP/nonce-TCP/unix addresses.
- **Important symbols/config:** `test_new_server()`, `_dbus_test_oom_handling()`, dynamic `OOMTestCase` registration, transport availability checks.
- **Dependencies:** GLib tests + dbus internal OOM harness.
- **Integration role:** Ensures server construction fails gracefully with `DBUS_ERROR_NO_MEMORY` under injected allocation failures.
- **Risks:** Environment/network capability gating can skip tests; address behavior differs on Windows (`bind=*` skipped).
- **Study notes:** Pattern for writing deterministic OOM wrapper tests.

### `sources/base-system/dbus/test/internals/sha.c`
- **Purpose:** Embedded SHA-1 test suite with known vectors and optional corpus parser for compact NIST-style test data files.
- **Important symbols/config:** `_dbus_sha_test()`, `process_test_data()`, `decode_compact_string()`, `check_sha_binary/str()`, guarded by `DBUS_ENABLE_EMBEDDED_TESTS`.
- **Dependencies:** `dbus-sha`, `dbus-string`, test data files in `sha-1/`.
- **Integration role:** Validates hash implementation and parser for external vector files.
- **Risks:** External test-data path dependency; parser complexity for compact format.
- **Study notes:** Read `process_test_data` + `decode_compact_string` to understand file format handling and stopping at “Type 3” vectors.

### `sources/base-system/dbus/test/internals/spawn-oom.c`
- **Purpose:** Tests process spawn babysitter behavior in normal and OOM-injected scenarios (nonexistent binary, segfault, non-zero exit, killed child).
- **Important symbols/config:** `check_spawn_*`, `get_test_exec()` via `DBUS_TEST_EXEC`, `_dbus_spawn_async_with_babysitter`, `_dbus_test_oom_handling`.
- **Dependencies:** internal spawn/sysdeps/test harness.
- **Integration role:** Verifies robust error mapping and cleanup around child-process management.
- **Risks:** Depends on helper executables and platform-specific error names (`CHILD_SIGNALED` vs `CHILD_EXITED` on Windows).
- **Study notes:** Good source for expected babysitter lifecycle and error-classification behavior.

### `sources/base-system/dbus/test/internals/strings.c`
- **Purpose:** Small regression test for `_dbus_string_skip_blank`.
- **Important symbols/config:** `_dbus_string_skip_blank_test()`, single `DBusTestCase`.
- **Dependencies:** `dbus-string`, test harness.
- **Integration role:** Focused guard against a specific parsing regression.
- **Risks:** Very narrow coverage.
- **Study notes:** Minimal but useful as a template for tiny targeted regressions.

### `sources/base-system/dbus/test/internals/sysdeps.c`
- **Purpose:** GLib-based sysdeps tests for command-line retrieval by PID and (Unix) FD utility behavior (`_dbus_close_all`, `_dbus_fd_set_all_close_on_exec`).
- **Important symbols/config:** `test_command_for_pid()`, Unix-only FD fixture helpers, `G_OS_UNIX`/Windows process-handle abstraction.
- **Dependencies:** `dbus-sysdeps`, GLib spawn/process APIs, Unix fcntl/pipe/wait where available.
- **Integration role:** Validates process-introspection and FD hygiene utilities critical to daemon/runtime safety.
- **Risks:** Platform-dependent behavior and environment dependency (`DBUS_TEST_EXEC` helper binary).
- **Study notes:** Pay attention to truncation behavior in `_dbus_command_for_pid` and cloexec-state assertions.

### `sources/base-system/dbus/test/internals/syslog.c`
- **Purpose:** Manual-style regression for `_dbus_log()` routing to stderr/syslog under different flag combinations.
- **Important symbols/config:** subprocess trap test, `_dbus_init_system_log()`, `_dbus_log()`, expected message patterns.
- **Dependencies:** GLib test subprocess API, dbus sysdeps log API.
- **Integration role:** Ensures log flag combinations affect output routing as intended.
- **Risks:** Syslog side effects are not fully asserted; test mainly checks stderr-visible behavior.
- **Study notes:** Clarifies practical semantics of `DBUS_LOG_FLAGS_SYSTEM_LOG` vs `DBUS_LOG_FLAGS_STDERR`.

### `sources/base-system/dbus/test/internals/userdb.c`
- **Purpose:** Tests group lookup by UID, including success cases and invalid UID handling.
- **Important symbols/config:** `test_groups_from_uid()`, `_dbus_unix_groups_from_uid`, Unix/Windows split.
- **Dependencies:** GLib tests, userdb/sysdeps internals, libc user/group APIs on Unix.
- **Integration role:** Regression coverage for account/group resolution logic.
- **Risks:** Assumes uid 0 exists; invalid uid probe (`31337`) may unexpectedly exist and then test is skipped.
- **Study notes:** Documents expected post-failure contract (`gids == NULL`, `n_gids == 0`) for Unix implementation.

### `sources/base-system/dbus/test/internals/variant.c`
- **Purpose:** Regression tests for internal `DBusVariant` read/write serialization from message iterators, including OOM handling.
- **Important symbols/config:** `_dbus_variant_read/write/peek/get_signature/get_length`, assertion helpers for scalar/container types, `test_once()` + `_dbus_test_oom_handling`.
- **Dependencies:** GLib test framework, public message APIs plus internal variant/message/string internals.
- **Integration role:** Verifies wire-format correctness of internal variant snapshots and round-trip append into new messages.
- **Risks:** Serialization-byte-layout assertions are strict; any format/internal padding policy change will break tests.
- **Study notes:** Best file for understanding exact encoded layout expectations of variant-contained basic/container types.

