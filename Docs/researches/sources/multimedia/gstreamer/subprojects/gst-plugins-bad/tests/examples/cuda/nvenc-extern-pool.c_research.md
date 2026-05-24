# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/cuda/nvenc-extern-pool.c

Source group: `group-024651-21ca33debe3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cuda-template.c`
**Purpose**
- Interactive CUDA example pipeline for the template in-place transform plugin (`cuda-transform-ip`), mainly for manual behavior testing.

**Important symbols / config**
- `GST_PLUGIN_STATIC_DECLARE/REGISTER(cuda_template)`: statically registers the local test plugin.
- Globals: `loop`, `filter`, `update_image`.
- `keyboard_cb()`: `q` quits; `t` toggles `update-image` property on `filter`.
- Pipeline string:
  - `videotestsrc ! cudaupload ! cuda-transform-ip name=filter ! cudadownload ! videoconvert ! queue(...) ! autovideosink`.

**Dependencies**
- GStreamer core (`gst/gst.h`), GLib main loop/signals.
- Local `key-handler` utility (`../key-handler.h` + sibling C file in build).
- Statically linked template plugin sources (from `template-plugin/` in Meson).

**Integration role**
- Serves as a runnable harness for validating plugin registration, property wiring, and runtime toggling behavior on CUDA frames.

**Risks**
- Minimal error recovery: many failures exit early without full cleanup.
- Global mutable state (`filter`, `update_image`) assumes single-threaded control path.
- Relies on interactive keyboard handler environment.

**Study notes**
- Good reference for static plugin registration + runtime property toggling.
- Bus watch pattern is standard EOS/error shutdown flow.

---

### `cudamemory-sync.c`
**Purpose**
- Demonstrates app-owned CUDA context sharing with GStreamer and correct synchronization when mapping `GstCudaMemory` via `GST_MAP_CUDA`.

**Important symbols / config**
- CLI options:
  - `--location/-l` (required JPEG output path)
  - `--shared-stream/-s` (use GStreamer CUDA stream vs app stream + explicit sync).
- `AppData`: mutex/cond + shared `GstCudaContext` + received buffer.
- `bus_sync_handler()`: handles `GST_MESSAGE_NEED_CONTEXT` and injects `GST_CUDA_CONTEXT_TYPE`.
- Runtime-compiled kernel (`kernel_func_str`) via NVRTC to scale/sample RGBA texture to fixed 640x480 render target.
- Key sync branch:
  - Shared stream: `gst_cuda_memory_get_stream()` + native handle.
  - Separate stream: `gst_cuda_memory_sync()` before app stream work.
- Uses `gst_video_convert_sample()` to encode resulting host buffer to JPEG.

**Dependencies**
- GStreamer (`gst`, `gstvideo`, `gstcuda`), GLib threading primitives.
- CUDA Driver API wrappers (`Cu*`) via GstCUDA dynamic loader.
- NVRTC support through GstCUDA (`gst_cuda_nvrtc_load_library`, compile cubin).

**Integration role**
- Canonical end-to-end interop sample: GStreamer CUDA producer -> app CUDA processing -> host download -> image encode.

**Risks**
- Many early `return 1` paths leak resources (CUDA objects, pipeline, buffers) because cleanup is not centralized.
- `gst_cuda_memory_sync()` branch correctness depends on caller choosing proper stream mode.
- Minor message typo (`"cuCtxPopCurrent failed"` in push-failure branch) can mislead debugging.
- Fixed dimensions in kernel (`640x480`) are hard-coded, reducing generality.

**Study notes**
- Key takeaway: `GST_MAP_CUDA` does **not** imply completion sync; synchronization ownership shifts to application.
- Shows practical use of sync bus handler for context propagation, which is required early in element setup.

---

### `cudamemorypool.c`
**Purpose**
- Demonstrates supplying an application-owned CUDA memory pool to `GstCudaBufferPool` and observing stream-ordered allocation memory accounting.

**Important symbols / config**
- `NeedPoolCbData.mem_pool` and `on_need_pool()` callback.
- `gst_cuda_register_allocator_need_pool_callback(...)`: global hook to provide pool during allocator configuration.
- Checks `GstCudaContext` property `"stream-ordered-alloc"`.
- Configures `CU_MEMPOOL_ATTR_RELEASE_THRESHOLD` to retain allocations.
- Repeatedly creates/destroys CUDA buffer pools, acquires one buffer, prints `reserved/current` memory pool stats.

**Dependencies**
- GStreamer (`gst`, `gstvideo`, `gstcuda`).
- CUDA memory pool attributes via Driver API (`CuMemPoolSet/GetAttribute`), context push/pop.

**Integration role**
- Focused diagnostic/example for custom pool injection and allocator behavior across pool lifecycle events.

**Risks**
- Callback registration is process-global; side effects possible if reused in larger test process.
- Multiple early exits skip cleanup.
- Uses `g_assert(data->mem_pool)` and assumes callback order/validity.

**Study notes**
- Useful for understanding relationship between GStreamer pool objects and underlying CUDA mempool retention/reuse.
- Demonstrates requirement to pass CUDA stream for stream-ordered allocation configs.

---

### `meson.build`
**Purpose**
- Build definitions for CUDA example executables under `tests/examples/cuda`.

**Important symbols / config**
- Gate: `if not gstcuda_dep.found() subdir_done()`.
- Optional GL headers fallback:
  - `dependency('', fallback: ['gl-headers', ...], required:false)`
  - includes `compatibility_includes` when internal fallback is used.
- Builds executables:
  - `cudamemory-sync`
  - `cuda-template` (includes `../key-handler.c` and template plugin sources)
  - `cudamemorypool`
  - `nvenc-extern-pool`
- Common C args include `-DGST_USE_UNSTABLE_API`.

**Dependencies**
- `gst_dep`, `gstvideo_dep`, `gstcuda_dep`; plus optional `gl_header_dep` for relevant targets.
- Includes `configinc`, `cuda_stubinc`, optional compat include dirs.

**Integration role**
- Central wiring tying test/example C sources and helper/plugin files into runnable binaries for CUDA feature validation.

**Risks**
- Use of unstable API macro may break with internal API churn.
- Build silently skipped when CUDA dep missing (expected but can hide absent test coverage).

**Study notes**
- `cuda-template` is a mixed executable + embedded plugin build pattern, unlike the other standalone examples.

---

### `nvenc-extern-pool.c`
**Purpose**
- Demonstrates using a preconfigured external CUDA buffer pool with NVENC (`nvh264enc`), including sharing one pool across two encoder branches.

**Important symbols / config**
- `g_setenv("GST_CUDA_ENABLE_STREAM_ORDERED_ALLOC","1",TRUE)` enables global default mode.
- Explicitly disables stream-ordered alloc on pool config:
  - `gst_buffer_pool_config_set_cuda_stream_ordered_alloc(config, FALSE)`
  - comment notes NVENC incompatibility with stream-ordered allocated CUDA memory.
- Preallocates 16 buffers from pool, returns them, then injects pool into encoders via `extern-cuda-bufferpool` property.
- Pipeline: `videotestsrc -> cudaupload -> tee` to two encode/decode/display branches (`enc0`, `enc1`).
- `bus_sync_handler()` provides shared CUDA context on `NEED_CONTEXT`.

**Dependencies**
- GStreamer core/video/cuda.
- NV codec plugins/elements (`nvh264enc`, `nvh264dec`) and CUDA-capable transforms (`cudaupload`, `cudascale`).

**Integration role**
- Practical multi-encoder resource-sharing scenario; validates external pool handoff and context propagation for NVENC pipelines.

**Risks**
- Hard dependency on NVENC/NVDEC-capable environment; pipeline creation/runtime fails otherwise.
- Early failure paths often return without releasing acquired objects.
- Shared pool sizing assumptions documented but not programmatically validated against runtime needs.

**Study notes**
- Important compatibility nuance: global stream-ordered alloc may be on, but per-pool disable is required for NVENC path.
- Shows both sync bus context injection and async bus watch usage together in one sample.

