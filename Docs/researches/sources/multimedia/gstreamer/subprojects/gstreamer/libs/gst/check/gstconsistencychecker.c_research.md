# Research: sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstconsistencychecker.c

Source group: `group-025258-ddfb85cd4b4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/check-prelude.h`
- **Purpose:** Export/import/deprecation prelude for `gst-check` public API symbols.
- **Important symbols/config:** `GST_CHECK_API`, `BUILDING_GST_CHECK`, `GST_CHECK_DEPRECATED`, `GST_CHECK_DEPRECATED_FOR`.
- **Dependencies:** `gst/gst.h` (brings GLib/GStreamer visibility/deprecation macros).
- **Integration role:** Included by all `gst-check` public headers to keep ABI/visibility policy consistent.
- **Risks:** Wrong `BUILDING_GST_CHECK` setting causes broken symbol visibility; deprecation macro behavior flips with `GST_DISABLE_DEPRECATED`.
- **Study notes:** This is the first place to check when symbols are missing on shared-library builds.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/check.h`
- **Purpose:** Umbrella include for the gst-check library.
- **Important symbols/config:** Re-exports `gstbufferstraw`, `gstcheck`, `gstconsistencychecker`, `gstharness`, `gsttestclock`.
- **Dependencies:** `check-prelude.h` + all major check headers.
- **Integration role:** Single include entry point for test code.
- **Risks:** Header ordering/ODR issues are centralized here; changing includes can break downstream tests.
- **Study notes:** Good map of core gst-check surface area.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstbufferstraw.c`
- **Purpose:** Minimal buffer interception helper for unit tests via pad probes.
- **Important symbols/config:** Global `GCond/GMutex`, global `buf`, global probe `id`; APIs `gst_buffer_straw_start_pipeline/get_buffer/stop_pipeline`; internal `buffer_probe`.
- **Dependencies:** GStreamer pads/probes/states; Check’s `fail_if`.
- **Integration role:** Lets tests “suck” one buffer at a time from a running pipeline pad.
- **Risks:** Global singleton state means only one straw at a time; blocking waits can deadlock/hang without test timeout; probe ID/global buffer lifecycle is sensitive.
- **Study notes:** Behavior is intentionally test-only, not production-safe concurrency API.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstbufferstraw.h`
- **Purpose:** Public declarations for buffer straw helpers.
- **Important symbols/config:** Three `GST_CHECK_API` functions matching start/get/stop pipeline flow.
- **Dependencies:** `gstcheck.h` for types/macros.
- **Integration role:** Thin API boundary over `gstbufferstraw.c`.
- **Risks:** API does not encode singleton limitation; callers must respect documented usage pattern.
- **Study notes:** Use with strict start→get→stop sequencing.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstcheck.c`
- **Purpose:** Core gst-check runtime utilities for unit testing (init/logging/assert helpers/pad setup/suite running).
- **Important symbols/config:**  
  - Globals: `buffers`, thread sync globals, log expectation flags.  
  - Init/deinit: `gst_check_init`, `gst_check_deinit`.  
  - Log filter subsystem: `gst_check_add/remove/clear_log_filter`.  
  - Test selection env vars: `GST_CHECKS`, `GST_CHECKS_IGNORE`.  
  - Debug/env knobs: `GST_TEST_DEBUG`, `GST_CHECK_XML`, `CK_TIMEOUT_MULTIPLIER`, `GST_ABI`.
- **Dependencies:** GLib logging/regex/options, Check framework (`Suite`, `SRunner`, fail macros), GStreamer registry/pads/events.
- **Integration role:** Foundational utility layer used by gst-check macros and many test suites.
- **Risks:** Many global mutable states (buffers/log flags/thread lists) can leak across tests if teardown is incomplete; blocking waits rely on test timeouts; log handling is invasive and can fail tests on unexpected warnings.
- **Study notes:** Read with `gstcheck.h` together; this file defines real behavior behind most test macros/helpers.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstcheck.h`
- **Purpose:** Main public header for gst-check utilities/macros.
- **Important symbols/config:**  
  - API declarations from `gstcheck.c`.  
  - Extensive assertion macros (`fail_unless_equals_*`, `ASSERT_*`).  
  - Thread orchestration macros (`MAIN_*`, `THREAD_*`).  
  - Test entry macros (`GST_START_TEST`, `GST_END_TEST`, `GST_CHECK_MAIN`, `GST_CHECK_MAIN_NOFORK`).  
  - Test filtering hook `_gst_check_run_test_func`.
- **Dependencies:** `internal-check.h` (libcheck integration), `gst/gst.h`, `check-prelude.h`, GLib/C stdlib headers.
- **Integration role:** Primary developer-facing DSL for writing GStreamer unit tests.
- **Risks:** Macro-heavy API can hide side effects and make debugging harder; globals are exposed; custom `_tcase_add_test` override affects suite behavior.
- **Study notes:** Most day-to-day unit-test authoring interacts with this header, not direct C helpers.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstconsistencychecker.c`
- **Purpose:** Probe-based stream/event consistency validator for test pads.
- **Important symbols/config:** `GstStreamConsistency` state flags (`flushing/segment/eos/expect_flush/saw_*`), pad probe callbacks for src/sink directions, add/reset/free APIs.
- **Dependencies:** GStreamer pad probes/events/buffers; Check assertions (`fail_if`, `fail_unless`).
- **Integration role:** Asserts legal event/buffer sequencing during tests (segment-before-buffer, no buffer-after-EOS, flush rules, stream-start ordering).
- **Risks:** Shared state across all added pads in one checker can conflate multi-pad behaviors; strict assertions may reject edge but valid flows depending on element semantics.
- **Study notes:** Useful when debugging subtle protocol/order bugs in element streaming logic.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstconsistencychecker.h`
- **Purpose:** Public API for consistency checker lifecycle.
- **Important symbols/config:** Opaque `GstStreamConsistency`; `new/add_pad/reset/free`.
- **Dependencies:** `gstcheck.h`.
- **Integration role:** Small wrapper exposing the checker to tests.
- **Risks:** Parent constraint (`GST_OBJECT_PARENT` must match) enforced in impl; misuse fails early.
- **Study notes:** Reset between scenarios if reusing same checker.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstharness.c`
- **Purpose:** Full-featured deterministic test harness around elements/bins, with buffer/event queues, caps negotiation helpers, test-clock control, src/sink sub-harnesses, and stress threads.
- **Important symbols/config:**  
  - Core: `GstHarnessPrivate`, `gst_harness_new*`, `gst_harness_add_element_full`, `gst_harness_teardown`.  
  - Data path callbacks: `gst_harness_chain`, `gst_harness_sink_event`, `gst_harness_src_event`, query handlers.  
  - Control knobs: forwarding (`gst_harness_set_forwarding`), drop buffers, blocking push mode, latency/live flags, allocator proposal APIs.  
  - Clock integration: `gst_harness_use_testclock`, crank helpers.  
  - Stress subsystem: `gst_harness_stress_*`.
- **Dependencies:** GStreamer pads/events/queries/allocators/bins/parser; `gsttestclock`; `gstharnesslink` for safe concurrent teardown; GLib async queues/threads/locks.
- **Integration role:** Main high-level testing utility for black-box element/pipeline testing.
- **Risks:** Complex multithreaded state; heavy `g_assert` usage aborts hard on misuse; forwarding/queue behavior can mask or reorder expectations if misunderstood; teardown correctness is critical.
- **Study notes:** Best read in layers: lifecycle/setup → push/pull API → forwarding/allocation → stress helpers.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstharness.h`
- **Purpose:** Public API for GstHarness and stress interfaces.
- **Important symbols/config:** `GstHarness` struct layout, all constructor/setup/caps/clock/push-pull/event/latency/allocation/sub-harness/stress APIs.
- **Dependencies:** `gst/gst.h`, `gsttestclock.h`, `check-prelude.h`.
- **Integration role:** Contract for test authors; maps directly to behavior implemented in `gstharness.c`.
- **Risks:** Large API surface can lead to incompatible usage combinations; many functions assume prior setup (pads/caps/state).
- **Study notes:** Use this header as capability index, then inspect corresponding `gstharness.c` path for exact semantics.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstharnesslink.c`
- **Purpose:** Thread-safe refcounted link object that arbitrates pad→harness access during concurrent use/teardown.
- **Important symbols/config:** `GstHarnessLink` with `GRWLock`; APIs `gst_harness_pad_link_set/lock/unlock/tear_down`; GObject pad data key `"harness-link"`.
- **Dependencies:** GLib atomic rc box, RW locks, GObject data APIs, GStreamer pad objects.
- **Integration role:** Prevents use-after-free races in harness pad callbacks while harness is being torn down.
- **Risks:** Incorrect lock/unlock pairing can stall teardown; teardown blocks until readers release.
- **Study notes:** This is a targeted concurrency hardening layer added around harness callbacks.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gstharnesslink.h`
- **Purpose:** Internal header declaring harness-link synchronization APIs.
- **Important symbols/config:** Forward decls for `GstHarness`/`GstHarnessLink`; internal (`G_GNUC_INTERNAL`) helper function declarations.
- **Dependencies:** `gst/gst.h`, `check-prelude.h`.
- **Integration role:** Shared internal contract used by harness implementation.
- **Risks:** Not intended as stable public API; internal visibility suggests ABI can change.
- **Study notes:** Focus on lock lifecycle when reading call sites in `gstharness.c`.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gsttestclock.c`
- **Purpose:** Deterministic `GstClock` implementation for tests, with explicit control over time and pending clock IDs.
- **Important symbols/config:**  
  - Type: `GstTestClock` (`G_DEFINE_TYPE_WITH_CODE`).  
  - Private state: `internal_time`, `entry_contexts`, `entry_added_cond`, `entry_processed_cond`, `clock_type/start_time`.  
  - Core APIs: `set_time`, `advance_time`, `wait_for_*pending_ids`, `process_*id*`, `crank`.
- **Dependencies:** GStreamer clock base class/interfaces, GLib lists/conds/locking.
- **Integration role:** Enables deterministic, non-wall-clock testing; heavily used by `GstHarness`.
- **Risks:** API assumes monotonic progression and uses assertions on misuse; waits may block indefinitely without external test timeout discipline.
- **Study notes:** Understand pending-ID lifecycle (add → wait/process → remove) to write stable timing tests.

### `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/check/gsttestclock.h`
- **Purpose:** Public type/macros/API for `GstTestClock`.
- **Important symbols/config:** Type-check/cast macros, constructors, pending-ID wait/process helpers, deprecated `wait_for_pending_id_count`, `G_DEFINE_AUTOPTR_CLEANUP_FUNC`.
- **Dependencies:** `gst/gst.h`, `check-prelude.h`.
- **Integration role:** Exposes deterministic clock controls to tests and to higher-level tools like `GstHarness`.
- **Risks:** Easy to misuse if callers ignore monotonic-time assumptions and blocking semantics.
- **Study notes:** Pair with `gsttestclock.c` docs/examples for intended timing-control workflows.

