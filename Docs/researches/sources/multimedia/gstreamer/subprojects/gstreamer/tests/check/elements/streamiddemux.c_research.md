# Research: sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/elements/streamiddemux.c

Source group: `group-025287-5c888ecf7cf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/elements/queue.c`

**Purpose**
- Comprehensive unit/regression coverage for `queue` element behavior in push mode under normal, leaky, timing, flushing, event, and query edge cases.
- Focuses heavily on race-prone transitions (`overrun`/`underrun`, flush, state changes, blocked src pad).

**Important symbols/configuration**
- Global test harness state: `queue`, `mysrcpad`, `mysinkpad`, `qsrcpad`, `buffers`/`check_mutex` from `gstcheck`.
- Synchronization helpers/macros: `UNDERRUN_LOCK/WAIT/SIGNAL`, `events_lock/events_cond`.
- Signal callbacks: `queue_overrun`, `queue_underrun`, `queue_overrun_link_and_activate`.
- Pad helpers: `block_src()`, `unblock_src()`, custom `setup_sink_pad()` (activates sink pad before linking for PLAYING-state scenarios).
- Key properties exercised:
  - `max-size-buffers`, `max-size-time`
  - `leaky` (upstream/downstream modes)
  - `min-threshold-buffers`
  - observed levels: `current-level-time`, `current-level-buffers`

**Dependencies**
- `gst/check/gstcheck.h` (check framework, shared globals/utilities).
- GLib threading primitives (`GMutex`, `GCond`, `GThread`).
- Core Gst primitives: pads, events, segments, buffer lists, probes, buffer pools.

**Integration role**
- Guards queue correctness in real pipeline conditions: blocking downstream, late linking, serialized query handling, flush/start-stop behavior, sticky event forwarding, and time-level accounting before/deferred output.
- Includes explicit regression-style tests (`test_flush_on_error`, `test_state_change_when_flushing`, query while flushing loop).

**Risks / fragility**
- Concurrency timing sensitivity (`g_usleep`, waits on conditions) can still be platform-load dependent.
- Some checks intentionally avoid strict exact counts due to known race windows (documented in comments).
- One large scenario (`test_newsegment`) is `#if 0` (not executed), leaving potential uncovered behavior.
- `event_func` appends raw event refs to global list; cleanup correctness depends on fixture discipline.

**Study notes**
- This file is a good map of queue semantics under stress; read alongside queue element internals for lock ordering/flow-return propagation.
- Distinguish tests validating steady-state logic vs. tests validating non-deadlock/non-crash behavior.

---

## `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/elements/queue2.c`

**Purpose**
- Unit/regression tests for `queue2` covering buffering model, ring-buffer mode, shutdown behavior, pull-read behavior, bitrate-query integration, overflow robustness, and flush-on-error cleanup.

**Important symbols/configuration**
- Pipeline setup helper: `setup_queue2(pipe, input, output)`.
- Buffering assertion macro: `CHECK_FOR_BUFFERING_MSG(...)`.
- Query/probe helpers:
  - `queue2_dummypad_query` for caps passthrough.
  - `block_without_queries_probe` to stall data while allowing queries.
  - `bitrate_query_probe` to answer downstream bitrate query with `DOWNSTREAM_BITRATE`.
- Key properties exercised:
  - `ring-buffer-max-size`, `temp-template`
  - `use-buffering`, `low-watermark`, `high-watermark`
  - deprecated compatibility: `low-percent`, `high-percent`
  - `use-bitrate-query`, `use-rate-estimate`
  - max limits: bytes/time/buffers
- Reuses `FlushOnErrorData` + probe pattern similar to `queue.c`.

**Dependencies**
- GStreamer check framework + bus message polling (`EOS`, `ERROR`, `BUFFERING`, `ASYNC_DONE`).
- Threads for async push and blocked buffer-pool acquire tests.

**Integration role**
- Validates `queue2` in realistic pipeline state changes and buffering UX semantics (posted buffering percentages normalized by high watermark and limits).
- Confirms behavior consistency between plain and ring-buffer-backed operation.
- Ensures no regressions on historical crash/deadlock cases (small ring buffer, shutdown while running, flush-on-error).

**Risks / fragility**
- Several tests are timing/scheduling sensitive (sleep-based pauses, threaded pushes).
- Some checks prioritize non-error/non-hang over deterministic internal ordering.
- `test_percent_overflow` appears primarily crash/regression-oriented (does not assert a specific level value), so semantic regressions in computed percentage may slip unless they hard-fail.

**Study notes**
- Strong reference for how `queue2` buffering percentages are expected to map from fill level and watermark normalization.
- Compare with `queue.c` to see divergence between `queue` and `queue2` around buffering policy and pull/ring-buffer paths.

---

## `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/elements/selector.c`

**Purpose**
- Tests `output-selector` and `input-selector` routing, switching, EOS behavior, and output-selector caps negotiation modes.

**Important symbols/configuration**
- Constants: `NUM_SELECTOR_PADS`, `NUM_INPUT_BUFFERS`.
- Probe-based counting (`probe_cb`) stores per-pad `buffer_count` / `event_count` in `g_object_set_data`.
- Pad lifecycle helpers:
  - `setup_output_pad`, `setup_input_pad`, `cleanup_pad`
  - `selector_set_active_pad`, `push_newsegment_events`, `push_switched_buffers`
- Main test harness routines:
  - `run_output_selector_buffer_count`
  - `run_input_selector_buffer_count`
- EOS/switch tests use globals: `selector`, `output_pad`, `stream1_pad`, `stream2_pad`, `eos_probe_lock/cond`.
- Negotiation tests use `pad-negotiation-mode` values:
  - `0` = none (ANY)
  - `1` = all (intersection)
  - `2` = active (active peer caps)

**Dependencies**
- `gst/check/gstcheck.h` and standard Gst pad/event APIs.
- Threading used for pushing EOS on inactive pad (to avoid blocking main test thread).

**Integration role**
- Verifies selector behavior under dynamic active-pad switching and mixed stream lifecycles.
- Ensures caps negotiation behavior matches documented selector negotiation modes.
- Validates EOS forwarding rules: inactive-stream EOS not forwarded immediately, active-stream EOS behavior preserved.

**Risks / fragility**
- Explicitly acknowledges race potential in inactive-pad EOS test (sleep-based mitigation).
- Uses object data counters; misuse across future refactors could hide count resets.
- Heavy global mutable state in certain tests increases coupling between setup/teardown correctness and reliability.

**Study notes**
- Good file for understanding selector contract boundaries: routing vs. negotiation vs. EOS semantics.
- The negotiation sub-suite is especially useful for pad-template/caps-mode reasoning.

---

## `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/elements/streamiddemux.c`

**Purpose**
- Validates `streamiddemux` behavior for dynamic pad creation/selection by `stream-start` stream-id, event propagation per stream, high-volume multi-stream dispatch, and EOS/flush fan-out.

**Important symbols/configuration**
- Scale constants: `NUM_SUBSTREAMS=100`, `NUM_BUFFER=1000`.
- Central state struct `TestData` storing demux, sink/src pads, per-stream caps/segments/ids.
- Dynamic pad handling: `src_pad_added_cb` links new demux src pads to pre-created sinks.
- Active pad tracking via demux property `"active-pad"` and global `active_srcpad`.
- Validation callbacks:
  - `chain_ok` checks buffer lands on sink linked to current active demux src pad + stream-id match.
  - `sink_event_func` validates CAPS/SEGMENT against expected per-stream lists.
  - `event_func` counters for stream-start/flush-stop/EOS (note naming mismatch: stream-start increments `num_flush_start`).
- Stress/random routing in `test_streamiddemux_num_buffers`.

**Dependencies**
- GStreamer check APIs + dynamic pad signals/events.
- `rand()` from stdlib for randomized stream switching.

**Integration role**
- Exercises demux in realistic multiplexed-stream scenarios where stream-id changes frequently and per-stream sticky events must remain coherent.
- Confirms control events (flush, EOS) propagate to all internally linked pads.

**Risks / fragility**
- Global state (`active_srcpad`, `expected[]`, event counters) requires strict teardown discipline.
- `rand()` usage without deterministic seeding can make failures harder to reproduce.
- Counter variable names (`num_flush_start` incremented on STREAM_START) are semantically confusing and easy to misread during maintenance.

**Study notes**
- High-value file for stream-id-driven demux semantics and dynamic-pad lifecycle expectations.
- Randomized section is more regression/stability-oriented than exact deterministic sequencing.

---

## `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/elements/tee.c`

**Purpose**
- Regression and functional tests for `tee`: fan-out buffer delivery, request-pad churn, flow-return aggregation rules, internal link iteration, and allocation-query aggregation semantics.

**Important symbols/configuration**
- `test_num_buffers`: pipeline fan-out to 15 branches with `queue ! fakesink`, verifies exact per-branch counts via `handoff`.
- `test_stress`: repeated request/release pad loop while streaming (`50k` iterations).
- `BufferAllocHarness`: scaffolding for release-during-buffer-alloc scenarios; currently test bodies minimal because related threading/alloc callbacks are `#if 0`.
- `test_internal_links`: validates iterator resync and pad topology consistency.
- `test_flow_aggregation`: explicit matrix of linked/unlinked/inactive/error sink pad states and expected aggregated flow return.
- `allow-not-linked` behavior test.
- Allocation query helpers (`allocation_query1/2/3/fail/empty`) and tests for merging behavior:
  - pool size/min/max coalescing
  - allocation params max-align/prefix/padding behavior
  - meta intersection behavior
  - failure and unlinked-pad handling with `allow-not-linked`.

**Dependencies**
- Gst check framework, pad/query APIs, bus polling, parse-launch.
- Uses Check timeout override (`180s`) due to long stress tests.

**Integration role**
- Defines tee’s contract for downstream aggregation semantics and query propagation, crucial for multi-branch pipeline correctness/performance.
- Stress and internal-links tests target thread-safety and dynamic pad management robustness.

**Risks / fragility**
- Two buffer-alloc race tests currently do not execute original race simulation logic (`#if 0`), reducing direct coverage of that scenario.
- Stress test can be flaky under extreme CI load due to timing/throughput dependence.
- Aggregation expectations are strict and may fail if tee policy intentionally evolves; tests are effectively spec locks.

**Study notes**
- `test_flow_aggregation` and allocation-query tests are core for understanding tee’s observable API behavior, beyond simple duplication.
- Disabled code blocks indicate historical behavior areas worth auditing in current tee implementation.

---

## `sources/multimedia/gstreamer/subprojects/gstreamer/tests/check/elements/valve.c`

**Purpose**
- Small focused tests for `valve` element drop behavior and sticky-event forwarding semantics.

**Important symbols/configuration**
- Uses `GstHarness` (`gstharness.h`) rather than manual pad wiring.
- `test_valve_basic`:
  - `drop=FALSE` forwards buffers.
  - `drop=TRUE` drops buffers while still maintaining expected event accounting.
- `test_valve_upstream_events_dont_send_sticky`:
  - with dropping enabled, sticky events are withheld downstream;
  - toggling drop off + upstream reconfigure should not force sticky replay;
  - first downstream buffer triggers sticky event push.

**Dependencies**
- `gst/check/gstharness.h` harness utilities and standard Gst objects/properties.

**Integration role**
- Provides fast behavioral regression checks for valve’s key contract: controlled data suppression without incorrect sticky-event side effects.

**Risks / fragility**
- Narrow scope: does not cover concurrency/state transitions or nontrivial pipeline interactions.
- Event-count assertions depend on harness internals/order; useful but limited in diagnosing deeper routing issues.

**Study notes**
- Good minimal reference for expected sticky-event timing around `drop` toggling.
- Complements, rather than replaces, full pipeline-level valve behavior tests.

