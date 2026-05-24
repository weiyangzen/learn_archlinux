# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/cuda/template-plugin/cuda-transform-ip-template.c

Source group: `group-024652-00da7df90daa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/cuda/template-plugin/cuda-transform-ip-template.c`

**Purpose**
- Example `GstBaseTransform` CUDA in-place element (`cuda-transform-ip`) showing correct CUDA context negotiation and per-buffer processing.
- Demonstrates two modes:
  - `update-image=true`: writes gray chroma to U/V planes.
  - `update-image=false`: reads Y plane back to host for analysis-style flow.

**Important symbols / configuration**
- Static caps restrict both pads to CUDA memory + `Y444`:
  - `GST_VIDEO_CAPS_MAKE_WITH_FEATURES(GST_CAPS_FEATURE_MEMORY_CUDA_MEMORY, "Y444")`
- Properties:
  - `cuda-device-id` (`-1` auto/default, otherwise explicit GPU selection).
  - `update-image` (`TRUE` default).
- State fields:
  - `GstCudaContext *context`
  - host pinned buffers: `read_host_mem`, `write_host_mem`
  - `stride`, `size`, `GRecMutex lock`
- Lifecycle and vfuncs:
  - `set_context`, `start`, `stop`, `set_caps`, `query`, `before_transform`, `transform_ip`.
- Context helpers used:
  - `gst_cuda_handle_set_context`
  - `gst_cuda_ensure_element_context`
  - `gst_cuda_handle_context_query`

**Dependencies**
- GStreamer core/base/video (`gst`, `gstbasetransform`, `GstVideoInfo`, `GstVideoFrame`).
- GStreamer CUDA (`gst/cuda/gstcuda.h`, `GstCudaMemory`, stream/context helpers).
- CUDA driver APIs (`CuMemAllocHost`, `CuMemFreeHost`, `CuMemcpy2DAsync`, `CuStreamSynchronize`).

**Integration role**
- Serves as template code for plugin authors needing:
  - pipeline-wide CUDA context sharing via `GstContext`,
  - dynamic context switch when upstream CUDA memory comes from another GPU (`before_transform`),
  - async stream-aware memory transfer and sync signaling (`GST_CUDA_MEMORY_TRANSFER_NEED_SYNC`).

**Risks / caveats**
- Explicitly omits CUDA API error checking; production code must validate every CUDA call.
- Uses `g_assert(gst_is_cuda_memory(mem))`; non-CUDA buffers crash in debug/assert builds.
- Context pointer compare in `before_transform` is lockless before update block; practical but racy pattern awareness needed.
- `set_caps` reallocates host resources each caps change; failure handling for alloc/map is minimal.
- Writes only U/V planes in update mode; assumes `Y444` and correct plane layout/strides.

**Study notes**
- Good reference for `GstBaseTransform` + CUDA context plumbing.
- Key pattern: lock around mutable context/property state; push/pop CUDA context around driver calls.
- Shows difference between write path (async upload, mark need-sync) vs read path (sync before host use).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/cuda/template-plugin/cuda-transform-ip-template.h`

**Purpose**
- Minimal public type declaration for the transform element.

**Important symbols / configuration**
- `GST_TYPE_CUDA_TRANSFORM_IP`
- `G_DECLARE_FINAL_TYPE (GstCudaTransformIp, ..., GstBaseTransform)`

**Dependencies**
- `<gst/gst.h>`
- `<gst/base/gstbasetransform.h>`

**Integration role**
- Exposes the GObject type used by `plugin.c` for registration.

**Risks / caveats**
- No ABI surface beyond type declaration; low risk.
- Being `FINAL` prevents subclass extension (intentional for template simplicity).

**Study notes**
- Standard GStreamer element header pattern; implementation details are intentionally private to `.c`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/cuda/template-plugin/plugin.c`

**Purpose**
- Plugin entrypoint that conditionally enables registration of the CUDA template element.

**Important symbols / configuration**
- `plugin_init()`:
  - calls `gst_cuda_load_library()`
  - calls `CuInit(0)`
  - registers `"cuda-transform-ip"` as `GST_TYPE_CUDA_TRANSFORM_IP`
- `GST_PLUGIN_DEFINE(...)` metadata:
  - plugin name `cuda_template`
  - description `"CUDA template plugin"`

**Dependencies**
- GStreamer plugin API.
- GStreamer CUDA loader utilities.
- CUDA driver init (`CuInit`).
- Element type from `cuda-transform-ip-template.h`.

**Integration role**
- Bridges runtime CUDA availability with element registration.
- Keeps plugin load non-fatal when CUDA is unavailable by returning `TRUE` early (without registering element).

**Risks / caveats**
- Silent “no element registered” outcome when CUDA init/load fails can confuse discovery unless logs are checked.
- No explicit diagnostic logging on load/init failure paths.

**Study notes**
- Useful pattern for optional-hardware plugins: plugin can load even if feature element is absent.
- Registration rank is `GST_RANK_NONE`, so pipelines must select element explicitly.

