# Research: sources/desktop/glib/glib/tests/gwakeuptest.c

Source group: `group-009883-cf9a1abf1746`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/tests/gvariant.c`
- **Purpose:** Large, randomized + regression-heavy conformance suite for `GVariant` type handling, serialization/deserialization, normal-form validation, parser behavior, varargs format handling, byteswapping, recursion limits, and related APIs (`GVariantBuilder`, `GVariantDict`, `GBytes`, checksums, comparisons).
- **Important symbols/config:**
  - Random type generation/mutation: `BASIC`, `INVALIDS`, `append_type_string()`, `invalid_mutation()`, `generate_subtype()`, `subtype_check()`.
  - Alignment/serialization stress: `ALIGN_BITS`, `ALIGNED()`, `RandomInstance`, `TreeInstance`, `random_instance_*()`, `tree_filler()`.
  - Offset-table/normal-form edge cases: `calculate_offset_size()`, many `test_normal_checking_*` functions.
  - Recursion + parser guards: `test_*recursion*`, `test_parse_failures()`, `test_parser_integer_bounds()`.
  - Regression references via `g_test_bug()` (multiple GNOME issues).
- **Dependencies:** Public GLib APIs plus **internal** `glib/gvariant-internal.h` (`GVariantTypeInfo`, `GVariantSerialised`, serialiser internals). Uses GLib test framework (`g_test_*`), threading-safe/random helpers, endian helpers, checksum helpers.
- **Integration role:** Canonical stress/regression harness for GVariant internals; registered under many `/gvariant/...` test paths in `main()`. Validates behavior across trusted/untrusted data paths and normalization/byteswap semantics.
- **Risks:**
  - Randomized tests can be hard to reproduce without fixed seeds.
  - Heavy loops/large synthetic inputs can increase runtime.
  - Uses private/internal structures and semantics; brittle to internal refactors.
  - Some checks are architecture/endian/alignment sensitive.
- **Study notes:** Best read by subsystem clusters: (1) type strings/typeinfo, (2) serialiser layout/offsets, (3) parser/format strings, (4) normalization hardening/regressions, (5) container/varargs API behavior.

### `sources/desktop/glib/glib/tests/gwakeuptest.c`
- **Purpose:** Validates `GWakeup` correctness in single-thread semantics and multithreaded signaling/dispatch stress.
- **Important symbols/config:**
  - Poll helpers: `check_signaled()`, `wait_for_signaled()`.
  - Threaded model: `struct token` (`ttl`), `struct context` (mutex + pending token list + wakeup + quit flag).
  - Stress constants: `NUM_THREADS=50`, `NUM_TOKENS=5`, `TOKEN_TTL=100000`.
  - Atomic lifecycle tracking: `tokens_alive`, `last_token_wakeup`.
  - Compile-time suffix: `TEST_EVENTFD_FALLBACK` affects test names.
- **Dependencies:** `glib.h`, `glib/gwakeup.h`, GLib threads (`GThread`, `GMutex`), atomics, `g_poll`.
- **Integration role:** Focused validation for wakeup primitive used by event-loop/thread coordination paths; registered as `/gwakeup/semantics` and `/gwakeup/threaded` (optionally `-fallback`).
- **Risks:**
  - Concurrency timing can expose nondeterministic failures.
  - High token TTL/50 threads can be slow on constrained CI.
  - Assumes wakeup signal/ack behavior remains level-trigger-like in tested usage.
- **Study notes:** This is effectively a mini actor/message-passing stress test for wakeup correctness under heavy cross-thread churn.

### `sources/desktop/glib/glib/tests/hash.c`
- **Purpose:** Broad `GHashTable` API and behavior validation: insert/lookup/remove, iterators, set-mode behavior, destroy-notify semantics, collisions, stealing APIs, optional out-params, recursion-safe destruction, and bug regressions.
- **Important symbols/config:**
  - Custom hash/equality paths: `my_hash`, `honeyman_hash`, `one_hash`, `null_safe_str_hash`, etc.
  - Regression/scenario helpers: `test_destroy_modify`, `test_recursive_remove_all(_subprocess)`, `test_set_insert_corruption`, `test_iter_replace`.
  - API coverage: `g_hash_table_add`, `lookup_extended`, `steal_extended`, `steal_all_keys/values`, `new_similar`, `get_keys_as_ptr_array`, `get_values_as_ptr_array`.
  - Internal invariant checks via local `_GHashTable` struct + `check_consistency()`/`check_data()`.
- **Dependencies:** GLib core + test framework; subprocess trapping (`g_test_trap_subprocess`) for destructive/reentrant cases.
- **Integration role:** Regression guardrail for both public hash-table contract and selected internal invariants; many `/hash/...` test registrations in `main()`.
- **Risks:**
  - Internal layout coupling (`struct _GHashTable` shadow) is fragile across private implementation changes.
  - Some tests depend on assert behavior and destroy-callback side effects.
  - Reentrant-destroy tests are intentionally tricky and can mask subtle UB if internals change.
- **Study notes:** Split mental model into: (1) public API semantics, (2) lifecycle/destructor edge cases, (3) set-vs-map representation transitions, (4) internal tombstone/occupancy invariants.

