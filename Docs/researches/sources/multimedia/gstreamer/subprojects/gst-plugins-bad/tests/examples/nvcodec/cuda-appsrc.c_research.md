# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/nvcodec/cuda-appsrc.c

Source group: `group-024663-17a9a503878e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/nvcodec/cuda-appsrc.c`

- **Purpose:** End-to-end example of pushing CUDA-backed RGB frames into `appsrc`, converting/encoding with NVENC, and writing `output.mp4`.
- **Important symbols/config:** `FPS=15`, `DURATION_S=10`, `WIDTH=1920`, `HEIGHT=1080`; `AppSrcData`/`AppData`; `bus_sync_handler()` for `GST_MESSAGE_NEED_CONTEXT` + EOS; caps feature `memory:CUDA_MEMORY`; pipeline string: `appsrc ! queue ! cudaconvert ! nvh264enc ! h264parse ! mp4mux ! filesink`.
- **Dependencies:** GStreamer core/app/video/cuda APIs, CUDA runtime (`cuda_runtime.h`), GStreamer-loaded CUDA driver wrappers (`CuInit`, `CuGetErrorName`, etc.), GLib threading/main loop.
- **Integration role:** Demonstrates how an external CUDA producer can share `GstCudaContext` with downstream elements and feed device memory through `GstAppSrc` in blocking push mode.
- **Risks:** Mixed API checker misuse (`check_cuda_result()` used with runtime API calls like `cudaMemcpy`/`cudaMemcpy2DAsync`/`cudaStreamSynchronize`); allocated `cuda_mem` is never freed; several early-return paths leak mapped/allocated objects; `CUSTOM_META_NAME` registered but unused.
- **Study notes:** Key learning points are context propagation via `need-context`, CUDA-capable caps negotiation, and `GST_MAP_WRITE_CUDA` mapping for device-to-device copies.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/nvcodec/cudaipc.c`

- **Purpose:** Minimal server/client example for CUDA IPC transport (`cudaipcsink`/`cudaipcsrc`) and custom metadata propagation checks.
- **Important symbols/config:** `CUSTOM_META_NAME`; `server_probe_cb()` adds `GstCustomMeta` with fields `foo="bar"` and `timestamp=PTS`; `client_probe_cb()` retrieves and prints meta; CLI options `--server` and `--address`.
- **Dependencies:** GStreamer core, custom meta API, CUDA IPC elements from nvcodec plugin set, GLib option parsing/main loop.
- **Integration role:** Validates cross-process/frame-path behavior when attaching app-defined metadata around CUDA IPC boundaries.
- **Risks:** `server_probe_cb()` serializes structure to `str` but never frees it (per-buffer leak); no bus/error/EOS handling to quit loop cleanly; long-running process depends on external termination.
- **Study notes:** Good reference for pad-probe-based metadata injection/inspection and runtime-selectable IPC endpoint address.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/nvcodec/meson.build`

- **Purpose:** Build wiring for nvcodec example binaries in this test/examples directory.
- **Important symbols/config:** Targets: `nvcodec`, `cudaipc`, conditional `cuda-appsrc`; compile args include `gst_plugins_bad_args` and `-DGST_USE_UNSTABLE_API` for `nvcodec`.
- **Dependencies:** Common `gst_dep`, `gstbase_dep`, `gstvideo_dep`; `nvcodec` also includes `../key-handler.c`; `cuda-appsrc` requires both `gstcuda_dep` and CUDA runtime dep (`dependency('cuda', version: '>=11', required: false)`).
- **Integration role:** Ensures CUDA-specific sample is only built when toolchain/runtime support exists; prevents failing builds on non-CUDA systems via `subdir_done()`.
- **Risks:** Entire subdir exits early if CUDA runtime dep missing, so CUDA-related sample coverage can silently disappear in CI unless explicitly monitored.
- **Study notes:** This file documents the feature gate strategy for optional CUDA examples.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/nvcodec/nvcodec.c`

- **Purpose:** Interactive dynamic reconfiguration demo for NVENC pipeline (resolution and bitrate changes at runtime via keyboard).
- **Important symbols/config:** Globals `width=320`, `height=240`, `bitrate=2000`; `TestCallbackData` holds pipeline/capsfilter/encoder/probe; `keyboard_cb()` handles ASCII + arrow keys; `resolution_change_probe()` updates caps on-the-fly; `check_nvcodec_available()` verifies encoder/decoder can reach PAUSED.
- **Dependencies:** GStreamer core/video/navigation messages, nvcodec elements (`nvh264enc`, `nvh264dec`), optional GL path (`gltestsrc`, `glcolorconvert`, `glimagesink`), local `key-handler`.
- **Integration role:** Serves as a stress/behavior example for runtime caps and property changes across encode/decode path, with debug graph dumps on state transitions/errors.
- **Risks:** Width/height can be decremented without lower bounds (invalid caps risk); mutable globals are updated asynchronously (no synchronization); limited error checks for element creation/linking can hide partial setup failures.
- **Study notes:** Useful for understanding dynamic caps mutation via pad probes and keyboard-driven control flow over a live GStreamer pipeline.

