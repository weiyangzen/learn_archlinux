# Research: sources/graphics/xserver/test/sync/meson.build

Source group: `group-022528-7f89e96a36ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/test/sync/meson.build`

- **Purpose**: Defines build/test wiring for an XSync protocol test binary (`sync`) in the X server test suite.
- **Important symbols/config**:
  - `dependency('xcb', required: false)` and `dependency('xcb-sync', required: false)` make XCB/XSync optional.
  - `get_option('xvfb')` gates the whole test on Xvfb-enabled test configuration.
  - `executable('sync', 'sync.c', dependencies: [...])` builds the test program only when both deps are present.
  - `test('sync', simple_xinit, args: [sync, '--', xvfb_server])` runs it under the existing xinit/Xvfb harness.
- **Dependencies**:
  - Build-time/runtime linkage on `xcb` and `xcb-sync`.
  - Harness symbols `simple_xinit` and `xvfb_server` (provided elsewhere in the test framework).
- **Integration role**:
  - Conditional test registration prevents hard failure on systems missing XCB sync pieces.
  - Ensures this protocol-level test runs only in environments with virtual X server support.
- **Risks**:
  - Silent coverage loss: if deps or `xvfb` option are absent, the test is skipped entirely.
- **Study notes**:
  - This file is purely orchestration; behavior assertions live in `sync.c`.

## `sources/graphics/xserver/test/sync/sync.c`

- **Purpose**: End-to-end XSync protocol conformance test focused on 64-bit counter/alarm value handling, including overflow/error semantics.
- **Important symbols/config**:
  - `some_values`: `{0, 1, -1, LLONG_MAX, LLONG_MIN}` stress set for signed 64-bit boundaries.
  - Conversion helpers:
    - `sync_value(int64_t)` splits signed 64-bit into XSync hi/lo fields.
    - `pack_sync_value(xcb_sync_int64_t)` recombines hi/lo into host `int64_t`.
  - Core tests:
    - `test_create_counter`: create counters with boundary values and read back.
    - `test_set_counter`: repeatedly set one counter to boundary values.
    - `test_change_counter_basic`: additive updates `[0,1,2,3]`.
    - `test_change_counter_overflow`: verifies overflow triggers `BadValue` (`XCB_VALUE`) and no state mutation.
    - `test_change_alarm_value` / `test_change_alarm_delta`: alarm `wait_value` and `delta` round-trip checks.
  - `main`:
    - Uses `xcb_get_extension_data(..., &xcb_sync_id)` and exits `77` if extension missing (test skip convention).
- **Dependencies**:
  - `xcb` connection APIs and `xcb/sync.h` protocol APIs.
  - X server with XSync extension enabled.
  - Standard C headers for limits/assert/IO/memory.
- **Integration role**:
  - Protocol regression test in server test suite; validates server-side handling of signed 64-bit sync values and overflow error behavior as observed through XCB.
- **Risks**:
  - Several reply/error allocations are assumed non-null (`*_reply` results not null-checked), so transport/protocol failures could crash instead of reporting cleanly.
  - No explicit `xcb_connection_has_error` checks; connection issues may surface indirectly.
  - `assert.h` included but unused (minor hygiene issue).
- **Study notes**:
  - Good reference for XSync wire-level 64-bit packing and expected overflow behavior.
  - Shows when to use checked requests (`xcb_sync_change_counter_checked`) plus `xcb_request_check` for protocol error validation.

