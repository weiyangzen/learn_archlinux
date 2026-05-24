# Research: sources/desktop/glib/gobject/tests/properties-introspection.c

Source group: `group-009906-d61d0042074c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gobject/tests/notify-init.c`
- **Purpose:** Regression test for notify emission during `instance_init`; validates delayed delivery until full construction (`issue #2665`).
- **Important symbols/config:** `TestObject`, property table `properties[]`, `PROP_QUUX` with `G_PARAM_EXPLICIT_NOTIFY`; `quux_changed()` asserts `baz` is initialized.
- **Dependencies:** `glib-object.h` (`G_DEFINE_TYPE`, property system, signal system, test harness APIs).
- **Integration role:** Ensures constructor/init notify-freeze queue semantics are safe when handlers are connected in `init`.
- **Risks:** If notify dispatch timing regresses, handler may run before `baz` init and fail assertion.
- **Study notes:** Key flow is `test_object_init()` -> connect `notify::quux` -> set `quux` -> set other fields; test expects queued notify post-construction.

### `sources/desktop/glib/gobject/tests/notify-init2.c`
- **Purpose:** Companion regression for notify freezing with a **custom constructor** path.
- **Important symbols/config:** `test_object_constructor()` passthrough override; `PROP_FOO` marked `G_PARAM_CONSTRUCT`; `PROP_QUUX` explicit notify.
- **Dependencies:** Same GObject APIs as `notify-init.c`.
- **Integration role:** Guards constructor + construction-property interactions around notify queueing.
- **Risks:** Constructor-path differences can bypass/alter notify freeze behavior; this catches that class of bug.
- **Study notes:** Minimal assertions; pass criteria is no crash/assert when constructing with `"bar", FALSE`.

### `sources/desktop/glib/gobject/tests/object.c`
- **Purpose:** Tests constructor edge-cases: singleton-returning constructor and “infanticide” constructor returning `NULL`.
- **Important symbols/config:** `my_singleton_object_constructor()`, `my_infanticide_object_constructor()`, weak pointer clearing checks, debug-only warning expectations.
- **Dependencies:** GObject construction lifecycle and GLib test message trap APIs.
- **Integration role:** Verifies core constructor contract and diagnostic behavior on invalid custom constructors.
- **Risks:** Behavior differs in non-debug builds (`G_ENABLE_DEBUG` guard); warning-dependent test is skipped otherwise.
- **Study notes:** Singleton test validates refcount growth across repeated `g_object_new()` of same instance.

### `sources/desktop/glib/gobject/tests/objects-refcount1.c`
- **Purpose:** Multi-thread stress test for `g_object_ref/unref` correctness on two objects.
- **Important symbols/config:** Manual type registration (`g_type_register_static`), `stopping` atomic, 10 worker threads total.
- **Dependencies:** `GThread`, atomics, GObject refcount internals.
- **Integration role:** Concurrency safety regression test for object refcount operations.
- **Risks:** Timing-sensitive; relies on prolonged loop (`g_usleep (5s)`) and cooperative yielding.
- **Study notes:** Also probes cast-alignment behavior via intentionally increased `GTest` alignment.

### `sources/desktop/glib/gobject/tests/objects-refcount2.c`
- **Purpose:** Single-thread high-iteration ref/unref stress test.
- **Important symbols/config:** `my_test_do_refcount()` looped 100,000,000 times.
- **Dependencies:** Core GObject refcount APIs and test logging.
- **Integration role:** Baseline non-concurrent stability/perf pressure for refcount paths.
- **Risks:** Very long runtime on slow environments.
- **Study notes:** Simpler than `objects-refcount1.c`; isolates pure repetitive ref/unref behavior.

### `sources/desktop/glib/gobject/tests/override.c`
- **Purpose:** Validates signal override/chaining behavior across interface + inheritance (`TestI` -> `TestA` -> `TestB` -> `TestC`).
- **Important symbols/config:** `g_signal_override_class_closure`, `g_signal_chain_from_overridden`, `g_signal_override_class_handler`, tracked IDs `foo_signal_id/bar_signal_id/baz_signal_id`.
- **Dependencies:** `testcommon.h` helper macros (`DEFINE_IFACE`, `DEFINE_TYPE[_FULL]`) plus GSignal APIs.
- **Integration role:** Ensures ordering and return-value composition for overridden closures/handlers.
- **Risks:** Subtle ABI/API breakage in signal chaining would surface here; relies on exact call order strings.
- **Study notes:** `baz` return string concatenation demonstrates overridden handler return propagation.

### `sources/desktop/glib/gobject/tests/param.c`
- **Purpose:** Large conformance suite for `GParamSpec`, `GValue` validation/conversion, property override compatibility, and related utilities.
- **Important symbols/config:** Many `/paramspec/*` and `/param/*` tests; large truth tables `valid_impl_types` and `valid_impl_flags`; custom pspec type via `g_param_type_register_static`.
- **Dependencies:** Full GObject param/value stack, subprocess trap APIs, optional slow/undefined test modes.
- **Integration role:** Core guardrail for parameter semantics, type safety, conversion rules, interface-property implementation constraints.
- **Risks:** High complexity; some tests gated by `g_test_slow()`/`g_test_undefined()` and message matching.
- **Study notes:** The `/param/implement` matrix test is especially valuable for understanding interface property override legality rules.

### `sources/desktop/glib/gobject/tests/private.c`
- **Purpose:** Tests private instance data mechanisms across modern (`G_ADD_PRIVATE`) and deprecated (`g_type_class_add_private`) APIs, including mixed inheritance.
- **Important symbols/config:** `TestObject_private_offset`/`TestDerived_private_offset` etc., `test_*_get_instance_private()`, `G_TYPE_INSTANCE_GET_PRIVATE`.
- **Dependencies:** GObject type macros and private-data facilities (including deprecated APIs).
- **Integration role:** Verifies private data offsets and accessibility in base/derived/mixed classes.
- **Risks:** Uses deprecated API intentionally; behavior may be sensitive to compiler/ABI layout assumptions.
- **Study notes:** Good reference for migration comparisons between old and new private-data patterns.

### `sources/desktop/glib/gobject/tests/properties-introspection.c`
- **Purpose:** Ensures interface property introspection initializes `GParamSpecPool` correctly, including concurrent access.
- **Important symbols/config:** `MyTestable` interface with installed `"check"` property; thread function loops until class/property available.
- **Dependencies:** Interface property APIs, `g_test_trap_subprocess`, `GThread`.
- **Integration role:** Regression test for lazy-init and thread-collision safety of property metadata pools.
- **Risks:** Busy-wait loops; assumes eventual initialization progress.
- **Study notes:** Split into subprocess isolation test and multi-thread collision test.

### `sources/desktop/glib/gobject/tests/properties-refcount1.c`
- **Purpose:** Multi-thread per-object property get/set + `notify::dummy` count consistency test.
- **Important symbols/config:** `GTest` with `dummy` and `count`; handler increments count; expectation `count == dummy`.
- **Dependencies:** GObject property/notify system, threads, atomics.
- **Integration role:** Detects race/regression in property mutation notification sequencing.
- **Risks:** Depends on notify delivery matching successful increments under concurrent mutation.
- **Study notes:** Runs one thread per object (5 objects), unlike single-object contention tests.

### `sources/desktop/glib/gobject/tests/properties-refcount2.c`
- **Purpose:** Single-threaded high-iteration property set/get with notify count verification.
- **Important symbols/config:** Global `count`, `dummy_notify()`, 1,000,000 iterations.
- **Dependencies:** Standard property API and signal notify.
- **Integration role:** Baseline correctness of notify emission with repetitive property changes.
- **Risks:** Long loops; assumes no coalescing that would break `count == dummy`.
- **Study notes:** Complements threaded variants by removing cross-thread factors.

### `sources/desktop/glib/gobject/tests/properties-refcount3.c`
- **Purpose:** Single-object multi-thread property contention test using atomics for stored value and counters.
- **Important symbols/config:** `dummy`, `count`, `setcount` as atomics in hot path; 5 worker threads over 30s.
- **Dependencies:** GObject properties + GLib atomics/threads.
- **Integration role:** Stresses notify/refcount/property coherence under heavy contention.
- **Risks:** No strict final invariant check between `setcount` and `count`; mostly observational output.
- **Study notes:** Useful for race reproduction rather than deterministic pass/fail on exact counts.

### `sources/desktop/glib/gobject/tests/properties-refcount4.c`
- **Purpose:** Regression around object-valued property refcount/notify interactions with nested property mutation.
- **Important symbols/config:** `MyBadger::mama` property; setter refs new mama and mutates `mama->mama` to trigger nested notify.
- **Dependencies:** Object properties, notify signals, dispose unref cleanup.
- **Integration role:** Validates notify counts and lifetime handling when setters cause secondary notifications.
- **Risks:** Recursive property changes can cause reentrancy issues if implementation changes.
- **Study notes:** Checks both parent and child notify counts reach 1 after one set.

### `sources/desktop/glib/gobject/tests/properties.c`
- **Purpose:** Broad property-system testbed: install/find, notifications, freeze/thaw queueing, varargs construction, `*_with_properties`, `getv/setv`, variant ownership.
- **Important symbols/config:** `TestObject` properties (`foo/bar/baz/var/quux`), `G_PARAM_EXPLICIT_NOTIFY` on `quux`, `ManyProps` bulk install, subprocess warning checks.
- **Dependencies:** Full property APIs plus `GVariant` behavior.
- **Integration role:** Central coverage for high-level object property APIs and edge-case semantics.
- **Risks:** Some tests depend on warning text, subprocess behavior, and nuanced notify semantics.
- **Study notes:** `properties_set_property_variant_floating()` is key for floating-`GVariant` consumption behavior.

### `sources/desktop/glib/gobject/tests/qdata.c`
- **Purpose:** Tests object data/qdata APIs in threaded and duplication/replacement scenarios.
- **Important symbols/config:** `THREADS=10`, `ROUNDS=10000`, `g_object_replace_data()` CAS-style update vs intentional non-atomic path (`FAIL` env toggles).
- **Dependencies:** `g_object_get/set_data`, `g_object_replace_data`, qdata duplication/replace APIs, threads/random.
- **Integration role:** Verifies data attachment API semantics and thread-safe replacement primitive.
- **Risks:** `FAIL` mode intentionally races and can violate sum equality.
- **Study notes:** Threaded test compares aggregate per-thread deltas against final stored integer.

### `sources/desktop/glib/gobject/tests/reference.c`
- **Purpose:** Comprehensive object/type reference semantics suite: fundamentals, weak refs/pointers, toggle refs, dispose/run_dispose edge cases, qdata replacement, concurrent weak-ref races.
- **Important symbols/config:** Many focused tests (`/object/weak-ref/*`, `/object/toggle-ref/*`, `/object/qdata*`), custom `DisposeReffingObject`, concurrent stress constants.
- **Dependencies:** Broad GObject core APIs, weak/toggle/ref lifecycle, threading, optional valgrind gating.
- **Integration role:** Deep safety net for lifecycle correctness under reentrancy and concurrency.
- **Risks:** Complex and timing-sensitive paths; some checks depend on specific dispose/toggle ordering.
- **Study notes:** `test_toggle_ref_on_dispose` and `test_toggle_ref_and_notify_on_dispose` are critical for resurrection/dispose semantics.

### `sources/desktop/glib/gobject/tests/references.c`
- **Purpose:** Focused weak/toggle reference behavior tests, including many-callback ordering and `g_object_run_dispose()` under multithreaded weak-ref churn.
- **Important symbols/config:** Global flag matrix for callback observation; `test_references_many`; `RUN_DISPOSE_N_THREADS=5`, iterative weak-ref registration/removal.
- **Dependencies:** Weak/toggle ref APIs, run-dispose semantics, threads.
- **Integration role:** Regression suite for callback ordering, self-unregistration, resurrection, and dispose stability.
- **Risks:** Randomized branches and races can make failures intermittent and hard to diagnose.
- **Study notes:** `test_references_two` specifically guards weak-callback removal-from-callback behavior.

### `sources/desktop/glib/gobject/tests/signal-handler.c`
- **Purpose:** Performance-oriented tests for mass signal handler connect/disconnect/block patterns.
- **Important symbols/config:** `choose_n_handlers()` -> `500000` in perf mode, else 1; scenarios include ordered/inverse/random disconnect and cross-signal/object mixes.
- **Dependencies:** GSignal handler APIs and GLib perf timer/test reporting.
- **Integration role:** Tracks algorithmic behavior of handler list operations.
- **Risks:** Meaningful only in perf mode; non-perf runs are minimal sanity checks.
- **Study notes:** Good microbenchmark harness for regression in handler management complexity.

### `sources/desktop/glib/gobject/tests/signalgroup.c`
- **Purpose:** End-to-end tests for `GSignalGroup`: connect modes, target swapping, block/unblock depth, weak target behavior, parsing before class init, interface targets.
- **Important symbols/config:** `SignalTarget` with detailed signal; `connect_all_signals()` exercises `connect`, `connect_after`, `connect_swapped`, `connect_object`, `connect_data`, closure variants.
- **Dependencies:** `GSignalGroup`, standard signal system, object weak refs.
- **Integration role:** Validates high-level grouped-signal abstraction semantics and guardrails.
- **Risks:** Many critical-warning expectation tests; behavior tightly coupled to API diagnostics.
- **Study notes:** `signal-parsing` subprocess test confirms `GSignalGroup` triggers class initialization for signal name parsing.

### `sources/desktop/glib/gobject/tests/signals-refcount.c`
- **Purpose:** Stress test around signal/property emission and refcount safety across threads.
- **Important symbols/config:** `GTest` defines `test-signal1/2/3` and property `test-prop`; `run_thread()` behavior depends on compile-time `TESTNUM`.
- **Dependencies:** GSignal emission, property notify, threading, atomics.
- **Integration role:** Used as mode-driven harness to test different emission paths (`void`, class handler, return value, notify).
- **Risks:** `TESTNUM` is externally supplied (not defined in file); behavior/tests depend on build configuration.
- **Study notes:** `signal3` path validates returned heap string ownership from signal handlers (`g_strdup`/`g_free`).

