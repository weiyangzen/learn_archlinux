# Research: sources/virtualization-containers/qemu/tests/unit/test-qobject-output-visitor.c

Source group: `group-036996-37adb1cd7030`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/unit/test-qobject-input-visitor.c`
- **Purpose:** Exhaustive unit tests for QAPI QObject input visitor deserialization (JSON/QObject -> typed QAPI C structs/primitives).
- **Important symbols/config:** `TestInputVisitorData`, `visitor_input_test_init*()`, many `test_visitor_in_*` cases, `qobject_input_visitor_new()` vs `qobject_input_visitor_new_keyval()`, explicit negative-path tests (`fail/*`, `wrong-type`, overflow, missing fields).
- **Dependencies:** QAPI visit layer (`visit_type_*`), QObject types (`QNum/QDict/QBool/...`), GLib test framework, generated QAPI types from `test-qapi-visit.h`, introspection test data.
- **Integration role:** Guards ABI/behavior of command input parsing, including keyval parsing semantics and strict schema validation.
- **Risks:** Some known legacy behavior is documented as bug-acceptance (e.g., negative -> `uint64` modulo behavior). Tests are broad but hand-curated; schema evolution can invalidate expected error behavior.
- **Study notes:** Good map of visitor semantics: strict vs keyval conversion, alternate/union discrimination, list traversal contracts (`visit_check_list`), null handling limitations.

## `sources/virtualization-containers/qemu/tests/unit/test-qobject-output-visitor.c`
- **Purpose:** Unit tests for QAPI QObject output visitor serialization (typed QAPI data -> QObject trees).
- **Important symbols/config:** `visitor_output_setup/teardown/get/reset`, `test_visitor_out_*` for primitives, lists, nested structs, unions, alternates, null.
- **Dependencies:** `qobject-output-visitor`, QObject containers (`QDict/QList/QNum/...`), generated QAPI types and free helpers.
- **Integration role:** Verifies monitor/QMP-facing object materialization and shape correctness for generated serializers.
- **Risks:** Relies on exact key/value presence and numeric/string forms; changes in serializer normalization or field omission policy can break tests.
- **Study notes:** Compare with input visitor tests to understand round-trip guarantees and asymmetries (e.g., null string behavior, alternate tagging).

## `sources/virtualization-containers/qemu/tests/unit/test-qtree.c`
- **Purpose:** Validates `QTree` behavior (ordered map/tree operations), adapted from GLib tree tests.
- **Important symbols/config:** comparator/search callbacks, destroy callbacks/counters, tests for insert/remove/lookup/search/refcounted destroy.
- **Dependencies:** `qemu/qtree.h`, GLib testing/utilities/random.
- **Integration role:** Ensures QEMU’s tree container semantics match expected ordering, replacement, destruction, and balancing behavior.
- **Risks:** Height checks are implementation-sensitive; balancing algorithm changes can require expectation updates.
- **Study notes:** Useful to learn ownership semantics (`remove` vs `steal`) and callback-based traversal/search contracts.

## `sources/virtualization-containers/qemu/tests/unit/test-rcu-list.c`
- **Purpose:** Concurrency stress test for RCU-safe linked-list macros with readers + updater + deferred reclaim.
- **Important symbols/config:** `TEST_LIST_TYPE` macro selects list flavor, `GOFLAG_*` state machine, `rcu_q_reader`, `rcu_q_updater`, `call_rcu1`, reclaim counters.
- **Dependencies:** QEMU RCU, atomics, threading, queue/list macro families (`QLIST/QSIMPLEQ/QTAILQ/QSLIST`).
- **Integration role:** Validates lockless traversal/update patterns and reclamation correctness under contention.
- **Risks:** Timing-sensitive; nondeterminism can hide rare bugs. Uses polling/sleeps; performance/environment affects reproducibility.
- **Study notes:** Central reusable harness; wrapper files only switch list macro family.

## `sources/virtualization-containers/qemu/tests/unit/test-rcu-simpleq.c`
- **Purpose:** Instantiates `test-rcu-list.c` for `QSIMPLEQ`.
- **Important symbols/config:** `#define TEST_LIST_TYPE 2`, then include shared source.
- **Dependencies:** Same as base RCU test.
- **Integration role:** Confirms RCU behavior for simple queue macro variant.
- **Risks:** Shares all base test caveats; compile-time include pattern can obscure per-variant changes.
- **Study notes:** Minimal file; real logic lives in `test-rcu-list.c`.

## `sources/virtualization-containers/qemu/tests/unit/test-rcu-slist.c`
- **Purpose:** Instantiates shared RCU list test for `QSLIST`.
- **Important symbols/config:** `TEST_LIST_TYPE 4`.
- **Dependencies:** Same shared harness.
- **Integration role:** Coverage for singly linked list RCU macros.
- **Risks:** Same timing/concurrency sensitivity.
- **Study notes:** Variant wrapper only.

## `sources/virtualization-containers/qemu/tests/unit/test-rcu-tailq.c`
- **Purpose:** Instantiates shared RCU list test for `QTAILQ`.
- **Important symbols/config:** `TEST_LIST_TYPE 3`.
- **Dependencies:** Shared RCU harness.
- **Integration role:** Coverage for tail queue RCU macros.
- **Risks:** Same as other RCU variants.
- **Study notes:** Variant wrapper only.

## `sources/virtualization-containers/qemu/tests/unit/test-replication.c`
- **Purpose:** End-to-end unit/integration tests for block replication in primary and secondary modes.
- **Important symbols/config:** temp image creation (`bdrv_img_create`), `start_primary/start_secondary`, `replication_start_all/stop_all/do_checkpoint/get_error_all`, async I/O helpers `test_blk_read/write`.
- **Dependencies:** Block layer internals, block backends, replication module, QEMU main loop, qemu opts/qdict plumbing.
- **Integration role:** Exercises replication state transitions and data-path effects across layered qcow2 devices.
- **Risks:** Heavy integration-style test; timing and host/filesystem behavior can affect stability. Uses memcmp `<= 0` check (non-strict equality), which may be weaker than intended.
- **Study notes:** Good reference for constructing replication node chains and monitor-backed BlockBackend naming.

## `sources/virtualization-containers/qemu/tests/unit/test-resv-mem.c`
- **Purpose:** Tests range inversion and reserved-region insertion/overlap resolution logic.
- **Important symbols/config:** `range_inverse_array`, `range_list_insert`, `resv_region_list_insert`, helper builders and comparators.
- **Dependencies:** `qemu/range.h`, `qemu/reserved-region.h`, GLib `GList`.
- **Integration role:** Validates memory reservation bookkeeping used by memory map management.
- **Risks:** Edge-heavy boundary math (`UINT64_MAX`, adjacency, overlap splits); silent regressions possible if order invariants change.
- **Study notes:** Cases document expected behavior for exact overlap, partial overlap, override-all, and bounded inversion windows.

## `sources/virtualization-containers/qemu/tests/unit/test-seccomp.c`
- **Purpose:** Verifies sandbox seccomp policy effects (`on/off`, `spawn=deny`, `resourcecontrol=deny`) via subprocess trapping.
- **Important symbols/config:** `test_seccomp_helper`, syscall/doit functions (`fork`, `pthread_create`, `sched_setscheduler`), `/proc/self/status` gate (`can_play_with_seccomp`).
- **Dependencies:** QEMU option parsing/module init, seccomp parser, GLib subprocess test harness, Linux syscall APIs.
- **Integration role:** Protects runtime sandbox correctness and policy option parsing.
- **Risks:** Environment-dependent; skips or behavior differs in containers/already-confined environments and libc differences (musl note).
- **Study notes:** Uses child-process assertions intentionally to isolate kill/errno outcomes.

## `sources/virtualization-containers/qemu/tests/unit/test-shift128.c`
- **Purpose:** Table-driven verification of 128-bit logical left/right shift helpers over `(low, high)` pairs.
- **Important symbols/config:** `test_ltable`, `test_rtable`, `ulshift`, `urshift`, overflow expectation for left shift.
- **Dependencies:** `qemu/host-utils.h`, GLib test assertions.
- **Integration role:** Guards arithmetic helpers used by emulation and bit-manipulation codepaths.
- **Risks:** Semantics for large/negative shift values are implementation-defined by helper contract; tests lock current behavior.
- **Study notes:** Includes wraparound-like large shift counts and edge 127/128/INT32_MAX cases.

## `sources/virtualization-containers/qemu/tests/unit/test-smp-parse.c`
- **Purpose:** Large matrix test suite for machine SMP topology parser across supported/unsupported hierarchy dimensions.
- **Important symbols/config:** `SMPTestData`, many config macros, valid/invalid datasets, `check_parse`, synthetic machine types with different `smp_props` capability bits.
- **Dependencies:** QOM type system, `MachineClass/State`, `machine_parse_smp_config`, module init for QOM.
- **Integration role:** Canonical parser contract tests for `-smp` option interpretation and topology constraints/error messages.
- **Risks:** High maintenance: strict string matching for errors and massive combinatorics; parser message wording changes will fail tests.
- **Study notes:** Excellent spec-by-example for defaulting rules, `prefer_sockets` behavior, and unsupported-dimension normalization to `1`.

## `sources/virtualization-containers/qemu/tests/unit/test-string-input-visitor.c`
- **Purpose:** Tests parsing from CLI-like scalar/list strings into QAPI types via string input visitor.
- **Important symbols/config:** `string_input_visitor_new`, int/uint range-list parsing, bool synonyms, number constraints (`NaN/inf` rejected), fuzz smoke test.
- **Dependencies:** QAPI string visitor, generated visit/free helpers, GLib test/random.
- **Integration role:** Validates human/CLI input conversion logic used by option and monitor interfaces.
- **Risks:** Fuzz test is shallow random bytes, not coverage-guided; list range limits (65536) are policy-sensitive.
- **Study notes:** Demonstrates manual list traversal API error modes (`visit_check_list`, over-read handling).

## `sources/virtualization-containers/qemu/tests/unit/test-string-output-visitor.c`
- **Purpose:** Tests string output visitor formatting in machine-readable and human-readable modes.
- **Important symbols/config:** dual setup (`human` flag), `visit_complete` string materialization, intList range compaction format expectations.
- **Dependencies:** QAPI string output visitor, generated visit helpers.
- **Integration role:** Ensures stable textual rendering for CLI/monitor output.
- **Risks:** Exact string expectations are brittle to formatting tweaks (precision, quoting, hex annotations).
- **Study notes:** Clear examples of human-mode transformations (`42 (0x2a)`, quoted strings, `<null>`).

## `sources/virtualization-containers/qemu/tests/unit/test-thread-pool.c`
- **Purpose:** Validates thread-pool async/coroutine submission and cancellation semantics in block/AIO context.
- **Important symbols/config:** `thread_pool_submit_aio`, `thread_pool_submit_co`, `bdrv_aio_cancel` vs `_async`, long-running callback and state transitions.
- **Dependencies:** AioContext/main loop, block thread-pool, coroutine framework, atomics.
- **Integration role:** Protects correctness of asynchronous block job execution and cancellation behavior.
- **Risks:** Timing-dependent assertions (`g_usleep`) may be flaky on slow/loaded systems; cancellation races are inherently subtle.
- **Study notes:** Good reference for expected callback lifecycle and `-EINPROGRESS/-ECANCELED` transition contracts.

## `sources/virtualization-containers/qemu/tests/unit/test-throttle.c`
- **Purpose:** Comprehensive tests for throttle algorithm, config validation, timers, accounting, and throttle groups.
- **Important symbols/config:** `LeakyBucket`, `ThrottleConfig/State`, `throttle_*` API surface, range/conflict checks, group registration/config propagation.
- **Dependencies:** throttle core, main loop/AIO, block backend public throttle members, module init.
- **Integration role:** Validates I/O rate limiting correctness and shared-group behavior across block backends.
- **Risks:** Floating-point comparisons and time-based logic can be fragile; one test call appears to configure `cfg1` twice where `cfg2` mutation is intended (worth double-checking).
- **Study notes:** Strong specification of config invariants: total/read/write conflict rules, `max` requiring `avg`, burst constraints, op-size requirements.

## `sources/virtualization-containers/qemu/tests/unit/test-timed-average.c`
- **Purpose:** Tests rolling timed min/avg/max accumulation on virtual clock.
- **Important symbols/config:** custom `cpu_get_clock()` override via `my_clock_value`, `timed_average_init/account/min/avg/max`.
- **Dependencies:** CPU timer clock hook, timed-average utility.
- **Integration role:** Ensures statistics logic behaves across active windows and long idle gaps.
- **Risks:** Relies on virtual clock override symbol linkage; changes in clock sourcing could invalidate assumptions.
- **Study notes:** Demonstrates window expiration reset behavior after large time jumps.

