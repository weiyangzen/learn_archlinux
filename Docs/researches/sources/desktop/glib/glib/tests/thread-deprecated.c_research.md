# Research: sources/desktop/glib/glib/tests/thread-deprecated.c

Source group: `group-009889-edc5b1191778`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/tests/testing.c`
- **Purpose**: Comprehensive integration testbed for the GLib test framework itself (`g_test_*`), including assertions, subprocess trapping, TAP output, skip/incomplete semantics, path filtering, and message/log handling.
- **Important symbols/config**:
  - `G_LOG_DOMAIN "testing"` to scope expected log messages.
  - TAP constants: `TAP_VERSION`, `TAP_SUBTEST_PREFIX`.
  - Extensive `g_test_add_func()` registry in `main()`.
  - Unix-conditional blocks (`#ifdef G_OS_UNIX`) for fd/pipe/fork behavior.
- **Dependencies**:
  - Core GLib test/runtime APIs (`g_test_*`, `GVariant`, `g_spawn_sync`, logging, env APIs).
  - `glib-unix.h`, `fcntl.h`, `unistd.h` for stdin inheritance tests.
  - External test helper binary: `testing-helper`.
- **Integration role**: Validates runner behavior and output contracts relied on by downstream CI tooling (especially TAP consumers), and acts as regression coverage for historical GLib issues.
- **Risks**:
  - Timing-sensitive subprocess/timeout assertions can be flaky on overloaded CI.
  - Heavy string-pattern assertions on stderr/stdout are brittle to wording changes.
  - Large surface area makes maintenance expensive when framework behavior evolves.
- **Study notes**:
  - Useful map for GLib test semantics: expected-message queueing, nonfatal assertions, skip/incomplete exit code interactions, `-p/-r/-s/-x` path-selection rules.
  - `g_test_trap_subprocess_*` patterns are canonical examples for crash/failure capture.

---

### `sources/desktop/glib/glib/tests/testutils.h`
- **Purpose**: Small internal test helper with `assert_fd_was_closed()` utility.
- **Important symbols/config**:
  - `assert_fd_was_closed(int fd)`.
  - Guarded by `g_test_undefined()` because checking closure requires undefined-style probing.
  - Uses Win32 invalid-parameter handler wrappers from `glib-private`.
- **Dependencies**:
  - `glib-private.h`, `gstdio.h`, `errno.h`.
  - `GLIB_PRIVATE_CALL(...)` hooks for Win32 handler push/pop.
- **Integration role**: Shared helper for tests that need fd-lifecycle assertions without hard-crashing on Win32 CRT invalid-parameter behavior.
- **Risks**:
  - Behavior is intentionally conditional/undefined; can hide coverage if `g_test_undefined()` is off.
  - Platform-specific semantics (EBADF/`g_fsync`) may differ subtly.
- **Study notes**:
  - Demonstrates how GLib test code safely encapsulates low-level platform quirks.

---

### `sources/desktop/glib/glib/tests/thread-deprecated.c`
- **Purpose**: Regression coverage for deprecated thread primitives/macros (`g_thread_create`, `GStaticRecMutex`, `GStaticPrivate`, `GStaticRWLock`, `g_once` legacy usage).
- **Important symbols/config**:
  - `GLIB_DISABLE_DEPRECATION_WARNINGS`.
  - Stress constants: `THREADS`, `G_ONCE_SIZE`, `G_ONCE_THREADS`.
  - Global shared state + `G_LOCK_DEFINE*` macros.
- **Dependencies**:
  - Legacy GLib threading API surface, `g_usleep`, random helpers.
- **Integration role**: Ensures old APIs still behave while supported; protects compatibility for older consumers.
- **Risks**:
  - Busy-wait synchronization patterns are race-prone/flaky and non-performant.
  - Global mutable state across tests increases order-sensitivity.
  - Deprecated APIs may have reduced maintenance attention.
- **Study notes**:
  - Good historical reference for migration from static/legacy thread primitives to modern `GMutex/GCond/GPrivate`.

---

### `sources/desktop/glib/glib/tests/thread-pool-slow.c`
- **Purpose**: Slow/stress-style thread-pool behavior tests: unused thread shutdown, sort ordering, idle timeout behavior, multi-pool interactions.
- **Important symbols/config**:
  - Timing/thread knobs: `WAIT`, `MAX_THREADS`, `MAX_UNUSED_THREADS`.
  - Global counters (`abs_thread_counter`, `running_thread_counter`, `leftover_task_counter`) guarded by `G_LOCK`.
  - Idle-time test uses `GSource` timeouts + `g_main_context_iteration()`.
- **Dependencies**:
  - `GThreadPool` APIs, `GMainContext`, timeout sources, random delays.
- **Integration role**: Validates lifecycle and scheduling behavior under load patterns not covered by small unit tests.
- **Risks**:
  - Time-based loops and random sleeps can be nondeterministic.
  - Assertions on idle thread counts depend on scheduler timing.
- **Study notes**:
  - Shows practical patterns for testing async pools: poll source wakeups, explicit unused-thread draining, and queue ordering checks under single-worker mode.

---

### `sources/desktop/glib/glib/tests/thread-pool.c`
- **Purpose**: Focused unit tests for `GThreadPool` correctness, error paths, shared vs exclusive pool creation order, and `g_thread_pool_new_full()` free-function semantics.
- **Important symbols/config**:
  - `HAVE_PRLIMIT` gated failure-path test (`RLIMIT_NPROC`).
  - `test_pool_fail()` for thread creation exhaustion behavior.
  - `TestThreadPoolFullData` tracks started/completed/free-func call counts atomically.
- **Dependencies**:
  - `glib.h`, Unix rlimit/prlimit APIs when available.
- **Integration role**: Protects correctness of pool construction/error handling and teardown behavior, including historical bug regressions.
- **Risks**:
  - Privileged environment may bypass intended failure mode (handled via skip).
  - Busy-spin waits on atomics could consume CPU.
- **Study notes**:
  - Strong example of deterministic verification for queued-job disposal and user_data free-callback invocation timing.

---

### `sources/desktop/glib/glib/tests/thread.c`
- **Purpose**: Unit tests for core `GThread` behavior: exit/join/self identity, join chaining, failure to create threads, naming, affinity-based processor count.
- **Important symbols/config**:
  - Compile-time feature gates (`HAVE_PRLIMIT`, `THREADS_POSIX`, affinity/name APIs).
  - `test_thread4()` targets creation-failure error domain/code behavior.
- **Dependencies**:
  - GLib thread API.
  - POSIX pthread/resource APIs conditionally.
- **Integration role**: Baseline behavioral contract for thread primitives across platforms and feature combinations.
- **Risks**:
  - Capability/privilege variance affects RLIMIT tests (skip fallback exists).
  - Platform fragmentation can reduce active coverage on some CI targets.
- **Study notes**:
  - Helpful reference for expected `GThread` error handling and feature-conditional test design.

---

### `sources/desktop/glib/glib/tests/timeout.c`
- **Purpose**: Tests for timeout scheduling correctness, overflow resilience, far-future ready-time handling, and seconds-rounding behavior.
- **Important symbols/config**:
  - Main loop global `loop`.
  - Regression-targeted tests:
    - very large `g_timeout_add_seconds()` values,
    - `(G_MAXUINT / 1000)+1` overflow case,
    - `g_source_set_ready_time(G_MAXINT64)` to validate poll timeout clamping.
- **Dependencies**:
  - GLib main loop/source/timeout APIs; Unix `unistd.h` for `g_usleep`.
- **Integration role**: Prevents regressions in event loop timeout math/conversion across integer-size boundaries.
- **Risks**:
  - Timing tolerance assertions may still be sensitive under heavy load.
  - Reliance on loop scheduling characteristics can vary by platform.
- **Study notes**:
  - Clear examples of validating absolute-time (`gint64 usec`) to relative poll timeout (`gint msec`) conversion safety.

---

### `sources/desktop/glib/glib/tests/timer.c`
- **Purpose**: Unit tests for `GTimer`, deprecated `GTimeVal` helpers, ISO8601 parse/format, and `g_usleep(0)` behavior.
- **Important symbols/config**:
  - `GLIB_DISABLE_DEPRECATION_WARNINGS` enabled for legacy API coverage.
  - Large table-driven `g_time_val_from_iso8601()` cases (valid/invalid/edge).
  - TZ manipulation (`TZ=UTC`, `tzset()`) for deterministic parse expectations.
- **Dependencies**:
  - GLib timer/time parsing APIs, environment APIs.
- **Integration role**: Guards longstanding time API behavior and conversion edge cases used by legacy consumers/tests.
- **Risks**:
  - Timezone/environment mutation must be restored correctly (handled, but fragile).
  - Micro-sleep timing comparisons are probabilistic (`>= 9/10` criterion).
- **Study notes**:
  - Good pattern for deterministic temporal parsing tests by pinning timezone during value checks.

---

### `sources/desktop/glib/glib/tests/tree.c`
- **Purpose**: Broad test coverage for `GTree`: insert/remove/search/traverse ordering, destroy/remove-all semantics, node APIs, lower/upper bound behavior.
- **Important symbols/config**:
  - Custom compare/search/traverse callbacks.
  - Destructor counters (`destroyed_*`) to verify ownership semantics.
  - Deterministic character datasets (`chars`, `chars2`) and expected traversal strings.
- **Dependencies**:
  - Core GLib containers (`GTree`, `GQueue`, `GString`) and random helpers.
- **Integration role**: Core contract tests for balanced tree behavior and API invariants used widely by GLib clients.
- **Risks**:
  - Some assertions depend on expected tree heights/orderings that assume stable balancing behavior.
  - Global static destruction-tracking state requires careful reset between operations.
- **Study notes**:
  - Strong reference for semantics of `remove` vs `steal`, node-bound queries, and traversal-stop behavior.

---

### `sources/desktop/glib/glib/tests/types.c`
- **Purpose**: Verifies GLib fixed-width/basic type sizes, byte-swap macros, min/max wrap behavior, and format/scan macros for integer and size types.
- **Important symbols/config**:
  - `G_*FORMAT` macro roundtrip checks via `g_strdup_printf` + `sscanf`.
  - Windows-specific scan format branches.
- **Dependencies**:
  - Standard C stdio and GLib type/macro definitions.
- **Integration role**: ABI/portability sanity test for foundational GLib type contracts across toolchains/platforms.
- **Risks**:
  - Depends on implementation-defined overflow behavior assumptions that are de facto but historically sensitive.
  - Format/scanner portability can vary with libc/compiler.
- **Study notes**:
  - Useful checklist for platform bring-up validation of GLib integer/size macro correctness.

---

### `sources/desktop/glib/glib/tests/unicode-encoding.c`
- **Purpose**: Validates UTF-8/UTF-16/UCS-4 conversions and error handling using a corpus (`utf8.txt`) tagged by validity status.
- **Important symbols/config**:
  - `Status` enum: `VALID`, `INCOMPLETE`, `NOTUNICODE`, `OVERLONG`, `MALFORMED`.
  - `process()` is the central validator for all conversion pathways and item counts.
  - Endianness-dependent target encoding selection (`UTF-16LE` vs `UTF-16`).
- **Dependencies**:
  - GLib Unicode conversion APIs, `g_convert()`, file loading utilities.
  - External dist data file: `utf8.txt`.
- **Integration role**: Ensures conversion APIs return expected data and expected `GConvertError` classes for malformed inputs.
- **Risks**:
  - Corpus-driven parser state machine assumes strict 3-line block structure.
  - `strtok()`-based tokenization mutates buffer and can be brittle if format changes.
- **Study notes**:
  - Valuable as an interoperability matrix: validate/read/write counts and roundtrip behavior across UTF-8/16/UCS-4.

---

### `sources/desktop/glib/glib/tests/unicode-normalize.c`
- **Purpose**: Tests Unicode normalization (`NFD/NFC/NFKD/NFKC`) against official test data and checks invalid UTF-8 handling.
- **Important symbols/config**:
  - `decode()` converts hex code point sequences into UTF-8 strings.
  - `test_form()` applies normalization mode compatibility logic.
  - Reads external corpus `NormalizationTest.txt`.
  - Additional targeted invalid vectors and bad-length test.
- **Dependencies**:
  - GLib normalization API (`g_utf8_normalize`), `GIOChannel` line reader, string utilities.
  - External dist file: `NormalizationTest.txt`.
- **Integration role**: Conformance-style coverage for normalization correctness and robust rejection of invalid encodings.
- **Risks**:
  - File-format assumptions (semicolon columns, markers) are strict.
  - Uses legacy `GIOChannel`; future refactors may alter I/O behavior.
- **Study notes**:
  - Clear separation between canonical and compatibility normalization expectations; good baseline for Unicode regression triage.

