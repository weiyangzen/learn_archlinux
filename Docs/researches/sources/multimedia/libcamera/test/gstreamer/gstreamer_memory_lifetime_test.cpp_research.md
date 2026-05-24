# Research: sources/multimedia/libcamera/test/gstreamer/gstreamer_memory_lifetime_test.cpp

Source group: `group-025470-77ed06bc29c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/test/gstreamer/gstreamer_device_provider_test.cpp`
- Purpose: Validates that GStreamer `libcameraprovider` enumerates the same cameras as `libcamera::CameraManager`.
- Important symbols/configuration: `GstreamerDeviceProviderTest`, `run()`, `gst_device_provider_factory_get_by_name("libcameraprovider")`, `camera-name` property extraction from created device element.
- Dependencies: `libcamera` (`CameraManager`, camera IDs), GStreamer core device-provider APIs, shared test framework (`GstreamerTest`, `Test`, `TEST_REGISTER`).
- Integration role: Cross-check between two discovery paths (libcamera-native vs GStreamer provider) to catch provider mapping/regression issues.
- Risks: No explicit null-check for provider/device-list before iteration; early `return TestFail` inside loop skips explicit `g_list_free_full()` cleanup (minor leak in failing path); assumes `camera-name` string equality with `Camera::id()`.
- Study notes: Good reference for provider/device introspection flow and for validating plugin metadata consistency.

## `sources/multimedia/libcamera/test/gstreamer/gstreamer_memory_lifetime_test.cpp`
- Purpose: Ensures frame memory/resources stay valid after pipeline teardown while an app-held `GstSample` reference still exists.
- Important symbols/configuration: `appsink_`, `sample_`, `gst_app_sink_try_pull_sample(..., 5s)`, deliberate `GST_STATE_NULL` transition before releasing `sample_` in `cleanup()`.
- Dependencies: GStreamer core + `gstreamer-app` (`appsink`), base `GstreamerTest` pipeline helpers.
- Integration role: Lifetime/regression guard for `libcamerasrc` buffer ownership semantics and UAF-prone teardown paths.
- Risks: Test outcome depends on crash detection in cleanup (non-crash may miss subtle corruption); requires `appsink` plugin presence; hard timeout can cause flakiness on slow systems.
- Study notes: Demonstrates a useful “hold downstream ref across source shutdown” pattern for memory-lifetime testing.

## `sources/multimedia/libcamera/test/gstreamer/gstreamer_multi_stream_test.cpp`
- Purpose: Verifies multi-stream capture from `libcamerasrc` using one static source pad and one requested source pad.
- Important symbols/configuration: `GstreamerTest(2)` (requires camera with >=2 streams), `gst_element_request_pad_simple("src_%u")`, two bins from `"queue ! fakesink"`, pad-link checks.
- Dependencies: libcamera (stream-count capability gate), GStreamer pad APIs, compatibility shim for pre-1.19.1 (`gst_element_get_request_pad` fallback).
- Integration role: Confirms dynamic-pad multi-output behavior and stream fan-out compatibility in plugin/test harness.
- Risks: Request pad is not explicitly released (likely acceptable at teardown but worth noting); no per-stream data validation beyond successful run/event processing.
- Study notes: Good example of mixed static/request pad wiring and version-compat adapter use.

## `sources/multimedia/libcamera/test/gstreamer/gstreamer_single_stream_test.cpp`
- Purpose: Basic smoke test for single-stream capture pipeline `libcamerasrc -> fakesink`.
- Important symbols/configuration: `fakesink_` creation, `createPipeline()`, `gst_element_link`, `startPipeline()`, `processEvent()`.
- Dependencies: GStreamer core (`fakesink` element), shared base class/test framework.
- Integration role: Baseline health check; likely first failure signal for plugin loading/linking/runtime issues.
- Risks: Minimal assertions (success is mostly “no error/EOS unexpected”); depends on plugin availability and camera preconditions handled upstream.
- Study notes: Canonical minimal pipeline test pattern in this suite.

## `sources/multimedia/libcamera/test/gstreamer/gstreamer_test.cpp`
- Purpose: Implements common GStreamer/libcamera test scaffolding (init, camera selection, pipeline creation/start, event/error handling).
- Important symbols/configuration: `GstreamerTest` ctor/dtor, `checkMinCameraStreamsAndSetCameraName()`, `createPipeline()` sets `camera-name`, `processEvent()` timeout=2s, ASan hook `__asan_default_options()` with `detect_leaks=false`, `gst_registry_fork_set_enabled(false)`.
- Dependencies: libcamera `CameraManager`, GStreamer runtime/bus/state APIs, optional ASan interface.
- Integration role: Shared infrastructure used by all gstreamer tests; enforces skip logic when hardware capability is insufficient.
- Risks: Global ASan leak detection disable can hide unrelated leaks; unconditional `gst_deinit()` in each test object may be sensitive if lifecycle assumptions change; short event timeout may be environment-sensitive.
- Study notes: Key file for understanding suite semantics (pass/fail/skip behavior) and sanitizer-related runtime constraints.

## `sources/multimedia/libcamera/test/gstreamer/gstreamer_test.h`
- Purpose: Declares the shared `GstreamerTest` base API/state used by concrete test cases.
- Important symbols/configuration: Protected helpers `createPipeline()`, `startPipeline()`, `processEvent()`, `printError()`; state fields `cameraName_`, `pipeline_`, `libcameraSrc_`, `status_`; private camera capability check.
- Dependencies: GStreamer core headers and C++ std types.
- Integration role: Contract layer between generic setup logic and individual test implementations.
- Risks: Raw pointer members require disciplined lifecycle management (implemented in `.cpp` via GLib clear/unref helpers).
- Study notes: Read with `.cpp` to map ownership and expected override points.

## `sources/multimedia/libcamera/test/gstreamer/meson.build`
- Purpose: Build/test registration for the GStreamer test suite.
- Important symbols/configuration: `gstreamer_tests` list (4 executables), deps `gstreamer-1.0` + `gstreamer-app-1.0`, optional `-DHAVE_ASAN=1`, `test(... suite: 'gstreamer', is_parallel: false, env: gst_env)`.
- Dependencies: Meson build system, `gst_enabled` feature gate, `libcamera_private`, `test_libraries`, `test_includes_internal`.
- Integration role: Connects source files to executable targets and CI/runtime test invocation settings.
- Risks: `is_parallel: false` may lengthen CI but avoids shared-device contention; requires GStreamer app library even for tests not directly using appsink (uniform dependency choice).
- Study notes: Central place to add new gstreamer tests or tweak sanitizer/build flags and execution environment.

