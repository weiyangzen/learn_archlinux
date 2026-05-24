# Research: sources/desktop/glib/glib/tests/spawn-path-search-helper.c

Source group: `group-009887-f663da143151`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/tests/regex.c`
- **Purpose:** Comprehensive conformance/regression suite for `GRegex` behavior (compile, match, captures, replace/split/escape APIs, Unicode properties, newline modes, JIT fallback, RAW mode edge cases).
- **Important symbols/config:** Heavy macro-based test registration (`TEST_NEW*`, `TEST_MATCH*`, `TEST_SPLIT*`, etc.); `PCRE2_CODE_UNIT_WIDTH 8`; `pcre2_ge()` gates version-specific expectations; `UNTOUCHED` sentinel validates untouched outputs; large input constants exercise JIT stack/fallback.
- **Dependencies:** GLib test framework (`g_test_*`), GLib regex/match APIs, locale (`setlocale`), direct PCRE2 config query (`pcre2_config`).
- **Integration role:** Acts as compatibility contract for GLib’s regex wrapper over PCRE2, including historical bug regressions and semantic mapping of GLib flags to backend behavior.
- **Risks:** Macro-generated tests are hard to audit; backend/version-sensitive expectations (PCRE2 newline and compile differences) can create platform drift; RAW-mode and malformed UTF-8 tests indicate prior memory-safety regressions.
- **Study notes:** Read by feature families (compile errors, matching semantics, captures, replacement expansion, split, JIT/RAW regressions) rather than top-to-bottom; pay attention to comments documenting PCRE1→PCRE2 behavioral shifts.

### `sources/desktop/glib/glib/tests/relation.c`
- **Purpose:** Validates deprecated `GRelation`/`GTuples` indexing, insertion, existence checks, counting, deletion, and selection behavior.
- **Important symbols/config:** `g_relation_new(2)` with indexes on both fields; deterministic integer-pointer tuples (`data+i`); assertions around adjacency relations.
- **Dependencies:** Deprecated GLib relation API and GLib test harness.
- **Integration role:** Regression coverage for legacy API still shipped for compatibility.
- **Risks:** Deprecated surface may get less maintenance; pointer-based tuple values assume stable in-process storage lifetimes.
- **Study notes:** Good minimal behavioral spec for 2-column relation semantics and delete/select effects.

### `sources/desktop/glib/glib/tests/rwlock.c`
- **Purpose:** Unit and stress tests for `GRWLock` correctness (basic lock/unlock, trylock semantics, reader-vs-writer exclusion, contention under multithreading).
- **Important symbols/config:** `LOCKS=48`, `THREADS=100`, `ITERATIONS=10000`; ownership tracking array to detect concurrent writer violations; even-number invariant test with 2 writers + 10 readers.
- **Dependencies:** GLib threading and rwlock APIs (`GThread`, `GRWLock`, `g_thread_yield`).
- **Integration role:** Verifies synchronization guarantees and catches race regressions in lock implementation.
- **Risks:** Timing-sensitive tests can be nondeterministic under extreme scheduler/resource conditions; uses static locks in some tests.
- **Study notes:** `test_rwlock7` and `test_rwlock8` are core stress scenarios, while `test_rwlock1-6` define API contract basics.

### `sources/desktop/glib/glib/tests/scannerapi.c`
- **Purpose:** Exercises `GScanner` API behavior: warnings/errors, symbol scopes, tokenization, multiline comments, numeric conversion, FD-input buffering boundaries, and file-offset syncing.
- **Important symbols/config:** Fixture setup/teardown with `GScanner`; subprocess trap for `g_scanner_error`; FD tests vary whitespace lengths around internal buffer size (~4000) to force boundary paths.
- **Dependencies:** GLib scanner and test APIs, file I/O (`g_mkstemp`, `write`, `lseek`), platform `unistd/io.h`.
- **Integration role:** Guards parser correctness across text/FD input paths and diagnostics behavior.
- **Risks:** Boundary assumptions tied to internal buffer sizing comments; platform-specific file descriptor behavior can vary.
- **Study notes:** FD boundary tests are the highest-value regression coverage; they intentionally target alternate parser codepaths.

### `sources/desktop/glib/glib/tests/search-utils.c`
- **Purpose:** Validates locale-aware prefix/token matching via `g_str_match_string()` including case folding, separators, composed/decomposed Unicode, Turkish casing, multi-word matching.
- **Important symbols/config:** Table-driven `SearchTest` arrays with per-case locale; runtime `setlocale()` and skip-on-unavailable locale.
- **Dependencies:** GLib string utilities, libc locale APIs.
- **Integration role:** Ensures search behavior remains culturally/Unicode-correct across locales.
- **Risks:** Locale availability differs by environment; test may skip entirely for a dataset.
- **Study notes:** Distinguish “semantic failure” from “environment skip”; this suite is partly infra-dependent (installed locales).

### `sources/desktop/glib/glib/tests/sequence.c`
- **Purpose:** Deep invariant and randomized differential-style testing for `GSequence`, cross-checked against a mirror `GQueue`.
- **Important symbols/config:** Internal struct mirrors (`_GSequence`, `_GSequenceNode`) and `g_sequence_check()` validate treap invariants (`priority`, `n_nodes`, parent links); random op engine (`N_OPS`, `N_ITERATIONS=60000`, `N_SEQUENCES=8`) covers broad API surface.
- **Dependencies:** GLib sequence, queue, random, and test APIs.
- **Integration role:** High-value structural and behavioral guardrail for a complex container implementation.
- **Risks:** Uses internal layout assumptions that must stay in sync with implementation; random tests can be expensive and occasionally flaky without fixed seeds.
- **Study notes:** Known failing seeds preserved as regression corpus; mirror-queue logic is key for understanding expected semantics.

### `sources/desktop/glib/glib/tests/shell.c`
- **Purpose:** Table-driven validation for shell parsing/quoting/unquoting helpers (`g_shell_parse_argv`, `g_shell_quote`, `g_shell_unquote`).
- **Important symbols/config:** Explicit expected `argc/argv` and `G_SHELL_ERROR_*` codes; many edge cases for escapes, comments, empty input, bad quoting.
- **Dependencies:** GLib shell/string/test APIs.
- **Integration role:** Defines contract for GLib shell-compat utility behavior (often used in process launch argument handling).
- **Risks:** Semantics may differ from real shell variants; test expectations are GLib-specific and intentionally strict.
- **Study notes:** Error cases are as important as success cases; useful reference for caller expectations.

### `sources/desktop/glib/glib/tests/slice.c`
- **Purpose:** Tests deprecated slice allocator APIs for copy/chain/free behavior, multithreaded allocate/free races, and zero-size edge behavior.
- **Important symbols/config:** `G_GNUC_BEGIN_IGNORE_DEPRECATIONS`; atomic pointer exchange over shared chunk matrix (`chunks[4096][30]`); empty-struct test gated by compiler support.
- **Dependencies:** GLib slice allocator, atomics, threading, test APIs.
- **Integration role:** Legacy allocator regression coverage, especially concurrency behavior.
- **Risks:** Deprecated API path may diverge from modern allocator assumptions; thread stress does not fully prove absence of allocator races.
- **Study notes:** `test_new_empty` documents a specific bugfix expectation: non-NULL even for zero-size `g_slice_new*`.

### `sources/desktop/glib/glib/tests/slist.c`
- **Purpose:** Functional tests for singly-linked list operations: sort (with/without data), stability, insert variants, reverse/nth, remove/remove_all, position/index, concat, shallow/deep copy.
- **Important symbols/config:** Randomized integer dataset for sort tests; explicit construction tests for insertion ordering.
- **Dependencies:** GLib `GSList` and test APIs.
- **Integration role:** Baseline container API correctness and regression safety.
- **Risks:** `test_slist_sort_stable` appears to compare a list element with itself (`p2` sourced from `list` not `copy`), weakening intended stability validation.
- **Study notes:** Most tests are straightforward invariants; review the stable-sort test logic before relying on it as proof.

### `sources/desktop/glib/glib/tests/sort.c`
- **Purpose:** Verifies generic array sorting API behavior (`g_sort_array`) for correctness, stability, zero-element no-op, large element sizes, and deprecated `g_qsort_with_data`.
- **Important symbols/config:** `SortItem`/`BigItem` capture stability through original index; comparator functions with user data signature.
- **Dependencies:** GLib sorting APIs, random/test utilities.
- **Integration role:** Regression coverage for core sorting primitive used by higher-level containers/utilities.
- **Risks:** Comparator implementations use subtraction (`*i1 - *i2`), which can overflow in general (though test ranges are bounded).
- **Study notes:** Stability checks are explicit and valuable; `zero-elements` test protects a subtle API contract.

### `sources/desktop/glib/glib/tests/spawn-multithreaded.c`
- **Purpose:** Stress-tests process spawning and child-watch handling in multithreaded/event-loop contexts, including sync and async spawn-with-pipes.
- **Important symbols/config:** Cross-platform child creation (`fork/sleep` vs `CreateProcess` helper); child watch callbacks decrement atomic `n_alive`; per-thread `GMainContext` for async tests; thread count scales with CPUs capped at 64.
- **Dependencies:** GLib spawn/thread/main-loop/IO channel APIs; platform process APIs; helper test binaries (`test-spawn-echo`, `test-spawn-sleep` on Windows).
- **Integration role:** Validates thread-safety and event integration of GLib spawn subsystem.
- **Risks:** Timeouts (`30s`) can hide slow CI issues; external helper binaries are required; async pipe handling can be platform-sensitive.
- **Study notes:** Distinguish tests of watch delivery (`spawn-childs*`) from tests of API correctness under concurrency (`spawn-sync`, `spawn-async`).

### `sources/desktop/glib/glib/tests/spawn-path-search-helper.c`
- **Purpose:** Standalone helper executable for testing spawn path-search semantics under varied flags/environment/path/chdir conditions.
- **Important symbols/config:** CLI options map to `GSpawnFlags` (`G_SPAWN_SEARCH_PATH`, `G_SPAWN_SEARCH_PATH_FROM_ENVP`), envp mutation (`set/unset PATH`), optional `child_setup` to force slow path.
- **Dependencies:** GLib option parsing, environment helpers, spawn APIs, child watch/main context iteration; Unix wait macros for exit decoding.
- **Integration role:** Provides controllable harness for higher-level tests that need precise spawn-path behavior checks.
- **Risks:** Global static `child_status` implies single-child sequential model only; behavior depends on OS process semantics.
- **Study notes:** Useful for isolating fast-path vs slow-path spawn differences and envp-vs-process PATH resolution behavior.

