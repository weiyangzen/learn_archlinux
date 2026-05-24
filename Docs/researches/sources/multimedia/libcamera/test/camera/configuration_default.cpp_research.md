# Research: sources/multimedia/libcamera/test/camera/configuration_default.cpp

Source group: `group-025468-f4939b5b9b15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/test/camera/buffer_import.cpp`
- **Purpose:** Verifies that buffers allocated/exported by an external source (`BufferSource`, likely VIVID output path) can be imported into libcamera requests and used for repeated capture.
- **Important symbols/configuration:** `BufferImportTest`, `bufferComplete()`, `requestComplete()`, `config_` from `StreamRole::VideoRecording`, frame target `nFrames = cfg.bufferCount * 2`, request reuse via `Request::ReuseBuffers`.
- **Dependencies:** `CameraTest` harness, `Test` framework, libcamera event loop (`EventDispatcher`, `Thread`, `Timer`), `buffer_source.h`, camera signals (`bufferCompleted`, `requestCompleted`).
- **Integration role:** Exercises cross-device buffer ownership/import path and async request lifecycle, beyond basic allocator-only capture tests.
- **Risks:** No explicit `camera_->release()` in this test path; relies on fixture cleanup. Signal connections are not explicitly disconnected. Time-based completion threshold may be flaky on slow environments.
- **Study notes:** Compare with `capture.cpp` to isolate import-specific behavior (only allocator/source changes); request recycling pattern is central to throughput testing.

## `sources/multimedia/libcamera/test/camera/camera_reconfigure.cpp`
- **Purpose:** Repeatedly reconfigure/start/stop the same camera and assert no FD leaks in isolated IPA IPC proxy process.
- **Important symbols/configuration:** `CameraReconfigure`, `kCamId_`, `kIpaProxyName_ = "vimc_ipa_proxy"`, `kNumOfReconfigures_ = 10`, `startAndStop()`, `findProxyPid()`, `fdsOpen()`, one-time buffer allocation guard `allocated_`.
- **Dependencies:** `FrameBufferAllocator`, `/proc` scanning (`/proc/*/comm`, `/proc/<pid>/fd`), `libcamera::File::exists`, event dispatcher + short timer-run loop.
- **Integration role:** Adds regression coverage for lifecycle churn + IPC resource accounting, complementing functional capture/state tests.
- **Risks:** `startAndStop()` return value is ignored in `run()` (potential silent failures). `/proc` parsing is Linux-specific and assumes proxy process naming stability. FD count equality is strict and may be environment-sensitive.
- **Study notes:** Good reference for “resource leak” test structure in libcamera; verify whether proxy discovery could misidentify process in multi-instance runs.

## `sources/multimedia/libcamera/test/camera/capture.cpp`
- **Purpose:** Baseline end-to-end capture test using libcamera-managed buffer allocation and recycled requests.
- **Important symbols/configuration:** `Capture`, `allocator_` (`FrameBufferAllocator`), `bufferComplete()`, `requestComplete()`, `nFrames = allocator_->buffers(stream).size() * 2`, timer loop with dispatcher interrupt.
- **Dependencies:** `CameraTest`, `Test`, libcamera async callbacks/signals, event dispatcher and timer primitives.
- **Integration role:** Canonical functional capture smoke test; validates request queueing, completion callbacks, and buffer metadata success.
- **Risks:** Error message uses `expected at least nFrames * 2` while condition checks `< nFrames` (diagnostic inconsistency). Manual `new/delete` allocator is less robust than `unique_ptr`. No explicit `camera_->release()` call.
- **Study notes:** Very similar control flow to `buffer_import.cpp`; key delta is internal allocator instead of imported buffers.

## `sources/multimedia/libcamera/test/camera/configuration_default.cpp`
- **Purpose:** Validates default `generateConfiguration()` behavior for normal and empty stream-role inputs.
- **Important symbols/configuration:** `ConfigurationDefault`, roles tested: `{ VideoRecording }` and `{}`; expected config sizes: `1` and `0`.
- **Dependencies:** `CameraTest` + `Test`; no capture/start path, pure configuration API checks.
- **Integration role:** Low-complexity API contract test for configuration generation semantics.
- **Risks:** Minimal; only checks presence/size, not detailed field validity.
- **Study notes:** Useful first-stage sanity test before state/configure/capture sequences.

## `sources/multimedia/libcamera/test/camera/configuration_set.cpp`
- **Purpose:** Tests camera configuration application, acquisition preconditions, and acceptance/rejection of modified/invalid sizes.
- **Important symbols/configuration:** `ConfigurationSet`, default config from `VideoRecording`; explicit checks around `acquire()`, `configure()`, `release()`, reacquire; mutation `cfg.size *= 2`; invalid config `cfg.size = {0,0}`.
- **Dependencies:** `CameraTest` + `Test`; relies on VIMC behavior that doubled default size is valid.
- **Integration role:** Validates configure-path state gating and basic validation logic, bridging default config and full capture tests.
- **Risks:** Hardware/pipeline assumption (“doubling works”) may not generalize beyond targeted VIMC setup. No explicit cleanup release at end (likely fixture-handled).
- **Study notes:** Encodes expected failure mode when calling `configure()` without acquired state.

## `sources/multimedia/libcamera/test/camera/meson.build`
- **Purpose:** Declares/compiles camera test executables and registers them in Meson test suite.
- **Important symbols/configuration:** `camera_tests` ordered list (increasing complexity comment), per-test `name` and source file; `is_parallel : false`.
- **Dependencies:** `libcamera_private`, `test_libraries`, `test_includes_internal`.
- **Integration role:** Build/test orchestration point; test order documents intended progression from config to lifecycle/capture/reconfigure.
- **Risks:** Serial-only execution can increase CI runtime; ordering comments can drift from real complexity over time.
- **Study notes:** If adding tests, maintain intentional order rather than alphabetical placement.

## `sources/multimedia/libcamera/test/camera/statemachine.cpp`
- **Purpose:** Verifies allowed/forbidden Camera API operations across lifecycle states (Available, Acquired, Configured, Running).
- **Important symbols/configuration:** `Statemachine`, per-state methods `testAvailable()`, `testAcquired()`, `testConfigured()`, `testRuning()`; expected errno-style returns (`-EACCES`, `-EBUSY`); internal `FrameBufferAllocator` for running-state queue test.
- **Dependencies:** `CameraTest`, `FrameBufferAllocator`, request/buffer APIs, libcamera state machine semantics.
- **Integration role:** Core behavioral contract test for API state transitions; catches regressions in permission/state enforcement.
- **Risks:** Method name typo `testRuning` (cosmetic but can hinder search/readability). Relies on exact negative errno returns, so behavior changes in error mapping will break test.
- **Study notes:** Good map of intended state transition graph and operation validity matrix in libcamera’s Camera API.

