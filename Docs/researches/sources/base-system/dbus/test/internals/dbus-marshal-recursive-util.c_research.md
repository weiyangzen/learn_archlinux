# Research: sources/base-system/dbus/test/internals/dbus-marshal-recursive-util.c

Source group: `group-001459-097881346aa0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/dbus/test/internals/address.c`
- **Purpose:** Unit/regression tests for D-Bus address escaping/unescaping and address parser behavior.
- **Important symbols/config:** `EscapeTest`, `escape_tests[]`, `invalid_escaped_values[]`, `_dbus_address_test()`, `_DBUS_N_ELEMENTS`; includes regression case for freedesktop bug 53499 (`%c3%b6`).
- **Dependencies:** Public APIs (`dbus_address_escape_value`, `dbus_address_unescape_value`, `dbus_parse_address`, `dbus_address_entry_get_value`) and internal test helpers (`_dbus_test_fatal`, `_dbus_warn`, `_dbus_assert`).
- **Integration role:** Validates parser/codec correctness for transport address handling used by connection setup code.
- **Risks:** Hard-fails via `exit(1)` in some paths instead of returning structured test failures; static invalid-case list may miss newer parser edge cases.
- **Study notes:** Good reference for expected grammar failures (`foo:bar`, missing keys/values, malformed separators) and error-lifecycle usage (`DBusError` set/free pattern).

### FILE: `sources/base-system/dbus/test/internals/assertions.c`
- **Purpose:** Verifies internal assertion/check macros and expected crash/fail behavior under GLib test harness.
- **Important symbols/config:** `DBUS_ENABLE_ASSERT/DBUS_DISABLE_ASSERT`, `DBUS_ENABLE_CHECKS/DBUS_DISABLE_CHECKS` compile-time sanity checks; tests: `test_assert`, `_DBUS_ASSERT_ERROR_IS_SET/CLEAR/XOR_BOOL`.
- **Dependencies:** GLib test subprocess trap APIs (`g_test_trap_subprocess`, `g_test_trap_assert_failed`), `disable-crash-handling.h`, `test-utils-glib.h`.
- **Integration role:** Guards debugging-contract semantics in libdbus internals and ensures programming errors are caught when assertions/checks are enabled.
- **Risks:** Behavior depends on build flags and `g_test_undefined()` policy; false confidence if CI does not run “undefined behavior” tests.
- **Study notes:** Demonstrates pattern for testing aborting assertions safely in subprocesses.

### FILE: `sources/base-system/dbus/test/internals/atomic.c`
- **Purpose:** Regression tests for atomic primitives (`get/inc/dec/set_zero/set_nonzero`).
- **Important symbols/config:** `atomic_test_inc_dec`, `atomic_test_zero`, `DBusAtomic`, `_dbus_test_check`.
- **Dependencies:** Internal atomic/sysdeps APIs (`dbus/dbus-sysdeps.h`, `dbus-internals.h`) and TAP-style test main.
- **Integration role:** Verifies low-level concurrency primitives used throughout refcounting/counters.
- **Risks:** Mostly single-thread semantic checks; does not stress memory ordering under contention.
- **Study notes:** Confirms API contract that `inc/dec` return old value and `set_nonzero` need not set to `1`.

### FILE: `sources/base-system/dbus/test/internals/counter.c`
- **Purpose:** Threaded tests for `DBusCounter` updates/reads on unix-fd and size counters.
- **Important symbols/config:** Global `counter`, pthread workers (`unix_fd_thread1/2`, `size_value_thread1/2`), tests `_dbus_counter_unix_fd_test`, `_dbus_counter_size_value_test`.
- **Dependencies:** `pthread`, internal resource/counter APIs (`dbus-resources.h`), TAP test runner.
- **Integration role:** Smoke-tests thread-safety and visibility for shared counters used in resource accounting.
- **Risks:** Busy-wait reader loops, no timeout/error checks for `pthread_create`, global mutable state; can hide races or hang on broken implementations.
- **Study notes:** Useful minimal reproducer for concurrent `adjust` + `get` paths.

### FILE: `sources/base-system/dbus/test/internals/dbus-auth-script.c`
- **Purpose:** Script interpreter for authentication protocol test scenarios against `DBusAuth`.
- **Important symbols/config:** `_dbus_auth_script_run`; command handlers (`CLIENT`, `SERVER`, `SEND`, `EXPECT*`, credentials directives, `ALLOWED_MECHS`); state mapping helpers (`auth_state_from_string`, `auth_state_to_string`).
- **Dependencies:** Internal auth/credentials/string/hash/userdb APIs; platform gates (`DBUS_UNIX`, `DBUS_WIN`); enabled only with `DBUS_ENABLE_EMBEDDED_TESTS`.
- **Integration role:** Provides high-level, data-driven auth protocol validation across mechanisms, states, output bytes, and identity outcomes.
- **Risks:** Custom mini-language parser is strict and brittle; many OOM/manual cleanup branches; partial platform-conditional semantics in scripts can mask portability issues.
- **Study notes:** Key file for understanding D-Bus auth state machine expectations and placeholder substitution (`USERID_HEX`, `USERNAME_HEX`, wrong-identity variants).

### FILE: `sources/base-system/dbus/test/internals/dbus-auth-script.h`
- **Purpose:** Declares auth script runner interface for test code.
- **Important symbols/config:** `dbus_bool_t _dbus_auth_script_run (const DBusString *filename);`.
- **Dependencies:** `dbus-memory.h`, `dbus-types.h`, `dbus-string.h`, `DBUS_BEGIN_DECLS`.
- **Integration role:** Connects script execution utility to higher-level test drivers.
- **Risks:** Internal API surface only; caller must provide valid `DBusString` path.
- **Study notes:** Thin header; main behavior is entirely in `.c`.

### FILE: `sources/base-system/dbus/test/internals/dbus-auth-util.c`
- **Purpose:** Discovers and runs `.auth-script` files under test data directories.
- **Important symbols/config:** `process_test_subdir`, `process_test_dirs`, `_dbus_auth_test`; scans `auth/` subdir and filters by suffix.
- **Dependencies:** Internal directory iteration/file/path/string helpers; `dbus-auth-script.h`; compiled with `DBUS_ENABLE_EMBEDDED_TESTS`.
- **Integration role:** Entry point used by embedded test suite to execute all scripted auth cases.
- **Risks:** Test coverage depends on filesystem layout and file naming; stops on first failing script.
- **Study notes:** Shows canonical test-data traversal and error reporting patterns in dbus tests.

### FILE: `sources/base-system/dbus/test/internals/dbus-credentials-util.c`
- **Purpose:** Extensive functional tests for credential construction, comparison, superset logic, clearing, and string formatting.
- **Important symbols/config:** `make_credentials`, `_dbus_credentials_test`, sample SIDs, fixed group vectors (including reordered equivalent set).
- **Dependencies:** Internal credentials APIs (`_dbus_credentials_*`), process ID helper, DBusString formatting utilities.
- **Integration role:** Validates identity semantics across Unix UID/PID/GIDs and Windows SID combinations.
- **Risks:** Uses synthetic SID strings and hardcoded gids; may not capture OS-specific normalization behaviors.
- **Study notes:** Critical reference for intended behavior of `_dbus_credentials_same_user` vs `_dbus_credentials_are_superset`.

### FILE: `sources/base-system/dbus/test/internals/dbus-marshal-byteswap-util.c`
- **Purpose:** Verifies byte-swapping marshaled bodies preserves semantic values across endianness.
- **Important symbols/config:** `do_byteswap_test`, `_dbus_marshal_byteswap_test`; generates bodies by sequence and compares via `_dbus_type_reader_equal_values`.
- **Dependencies:** `dbus-marshal-byteswap.h`, `dbus-marshal-recursive-util.h` generator/comparison helpers.
- **Integration role:** Protects cross-endian interoperability in serialization layer.
- **Risks:** Coverage bounded by body generator scope; primarily value-equivalence check, not all malformed edge cases.
- **Study notes:** Good example of semantic equivalence testing independent of binary representation.

### FILE: `sources/base-system/dbus/test/internals/dbus-marshal-recursive-util.c`
- **Purpose:** Large combinatorial stress harness for recursive marshaling reader/writer/set/delete/copy behavior across DBus types and containers.
- **Important symbols/config:** `TestTypeNode` class system; `DataBlock` fence-byte integrity checks; `value_generator`; `_dbus_test_generate_bodies`; `_dbus_marshal_recursive_test`; slow-test gating via `DBUS_TEST_SLOW`.
- **Dependencies:** Internal marshal reader/writer/basic/signature/list APIs; TAP/testing/OOM harness hooks.
- **Integration role:** Core fuzz-like structural regression coverage for message body encoding/decoding logic and alignment handling.
- **Risks:** High complexity, long runtime, many compile-time/runtime feature gates (`TEST_OOM_HANDLING`, slow levels); failures can be hard to localize.
- **Study notes:** Central file for understanding libdbus type marshalling internals; especially useful for alignment, nested container signatures, and in-place value mutation expectations.

### FILE: `sources/base-system/dbus/test/internals/dbus-marshal-recursive-util.h`
- **Purpose:** Public test-internal declarations for recursive marshal tests and generated-body helper.
- **Important symbols/config:** `_dbus_marshal_recursive_test`, `_dbus_test_generate_bodies`.
- **Dependencies:** `dbus-string.h`, `dbus-types.h`.
- **Integration role:** Shared contract between recursive, byteswap, validate, and message-factory tests.
- **Risks:** None beyond internal coupling to generator semantics.
- **Study notes:** Indicates cross-file reuse of generated canonical test bodies.

### FILE: `sources/base-system/dbus/test/internals/dbus-marshal-validate-util.c`
- **Purpose:** Validates signatures, names (path/interface/bus/error/member), and generated message bodies using validator APIs.
- **Important symbols/config:** `ValidityTest`, `signature_tests[]`, `run_validity_tests`, `_dbus_marshal_validate_test`; includes recursion-depth and malformed-signature cases.
- **Dependencies:** `dbus-marshal-validate.h`, `dbus-marshal-recursive-util.h`, internal name/path validators.
- **Integration role:** Asserts strict protocol conformance and rejects malformed metadata/body encodings.
- **Risks:** Hand-curated case lists can drift from spec if validators evolve; expected codes may change with parser behavior.
- **Study notes:** Strong map of expected `DBusValidity` error categories and boundary conditions (`DBUS_MAXIMUM_NAME_LENGTH`, too-long claimed lengths).

### FILE: `sources/base-system/dbus/test/internals/dbus-message-factory.c`
- **Purpose:** Generates streams of valid and intentionally-invalid wire-format message blobs for loader/validator tests.
- **Important symbols/config:** `DBusMessageDataIter` recursion/sequence engine; generators (`generate_trivial`, `generate_many_bodies`, `generate_special`, `generate_uint32_changed`, `generate_wrong_length`, `generate_byte_changed`); message-field offsets constants.
- **Dependencies:** Internal message-private/header marshal APIs, recursive body generator, signature helpers.
- **Integration role:** Feeds adversarial and corpus-like data into message parsing validation tests.
- **Risks:** Manual byte-offset mutation is fragile to header layout assumptions; unknown-validity tagging (`DBUS_VALIDITY_UNKNOWN`) requires downstream interpretation.
- **Study notes:** Key for understanding how dbus tests synthesize malformed inputs (bad typecodes, recursion overflow, missing mandatory headers, oversized lengths).

### FILE: `sources/base-system/dbus/test/internals/dbus-message-factory.h`
- **Purpose:** Declares generated-message data structures and iterator API for test harness consumers.
- **Important symbols/config:** `DBusMessageData` (`DBusValidity` + raw `DBusString`), `DBusMessageDataIter`, `_DBUS_MESSAGE_DATA_MAX_NESTING=10`, iterator/free functions.
- **Dependencies:** Exposed only when `DBUS_ENABLE_EMBEDDED_TESTS`; includes marshal/validate/string types.
- **Integration role:** Interface boundary for reusable message-corpus generation in tests.
- **Risks:** Fixed nesting limit constrains generator composition depth.
- **Study notes:** Read with `dbus-message-factory.c` to follow generator-state machine semantics.

