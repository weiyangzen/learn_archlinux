# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12decodercpbpool.cpp

Source group: `group-024541-c4652abaa1e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12convert.h`
- **Purpose:** Declares a D3D12 video-convert base class and three concrete element types (`d3d12convert`, `d3d12colorconvert`, `d3d12scale`).
- **Important symbols/config:** `GstD3D12BaseConvertClass` extends `GstD3D12BaseFilterClass` and exposes class-level feature toggles `enable_color_balance` and `enable_mip_levels`.
- **Dependencies:** GObject type system, GStreamer core, and local `gstd3d12basefilter.h`.
- **Integration role:** Shared type contract used by implementation files that register/instantiate D3D12 conversion-related filters.
- **Risks/study notes:** Header is minimal and type-centric; behavior depends entirely on corresponding `.cpp` implementations.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12decoder.cpp`
- **Purpose:** Full D3D12/DXVA decoder runtime: device open/close, session configure, decode submission, async output thread, caps negotiation/allocation, and class-data generation for codec-specific decoder elements.
- **Important symbols/config:** `format_list` (codec/profile/format matrix), `GstD3D12Dpb` (reference-frame slot manager), `GstD3D12DecoderPicture` (per-picture miniobject with DPB slot lifetime), `DecoderSessionData`/`DecoderCmdData` (state), `GST_D3D12_DECODER_OUTPUT_*` (system/D3D12/D3D11 paths), `ASYNC_DEPTH=4`.
- **Dependencies:** Heavy coupling to D3D12 video decode APIs, GStreamer video decoder framework, local CPB pool, D3D12 buffer pools/fences/queues; optional D3D11 interop behind `HAVE_GST_D3D11`.
- **Integration role:** Core backend used by codec proxy elements; bridges bitstream args (`GstDxvaDecodingArgs`) to D3D12 decode command lists and downstream buffers.
- **Risks:** Concurrency is complex (stream lock, recursive/session locks, condition vars, output thread); DPB index type is `guint8` (potential overflow if very large DPB sizes); fallback/copy paths are numerous and easy to regress.
- **Risks (code-quality):** In allocation negotiation, D3D11 branch checks `GST_IS_D3D12_BUFFER_POOL(pool)` before casting to D3D11 pool, which looks suspicious and worth validating.
- **Study notes:** Read together with `gstd3d12decoder.h`, `gstd3d12decodercpbpool.*`, and queue/fence helpers in plugin utils to understand lifetime/fence ownership.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12decoder.h`
- **Purpose:** Public/internal interface for the D3D12 decoder object and utility helpers for codec-specific proxy element registration.
- **Important symbols/config:** `GstD3D12DecoderSubClassData`, `GstD3D12DecoderClassData`, large `GST_D3D12_DECODER_DEFINE_TYPE*` macros wiring codec elements to shared decoder backend.
- **Dependencies:** GStreamer video/codec headers, DXVA enums, local D3D12 plugin utils.
- **Integration role:** Contract layer between codec-specific element classes (H264/H265/VP9/AV1 etc.) and common D3D12 decode engine.
- **Risks/study notes:** Macro-heavy API can hide lifecycle mistakes; verify generated open/stop/flush/configure bindings when adding new decoder subclasses.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12decodercpbpool.cpp`
- **Purpose:** Manages compressed bitstream upload buffers (CPB) and per-submit command allocators for decode submissions.
- **Important symbols/config:** `DecoderBuffer` (mapped upload resource + in-use flag), `GstD3D12DecoderCpb` miniobject (holds `D3D12_VIDEO_DECODE_COMPRESSED_BITSTREAM` and command allocator), pool acquire/release lifecycle via miniobject `dispose`.
- **Dependencies:** D3D12 resource allocation/mapping, GStreamer miniobject/object model, mutex-protected internal pools.
- **Integration role:** Used by decoder backend to upload bitstreams and reuse allocators safely across frames.
- **Risks:** Buffer ordering logic claims size-sorted pool, but insertion uses default `std::lower_bound` on `shared_ptr` (address ordering), so reuse policy may not match intent; performance/memory behavior should be reviewed.
- **Study notes:** Disposal path is non-trivial (`dispose` requeues CPB then returns `FALSE`); follow ref/unref call chains to avoid leaks/use-after-return.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12decodercpbpool.h`
- **Purpose:** Declares CPB pool and CPB accessors used by decoder code.
- **Important symbols/config:** `gst_d3d12_decoder_cpb_pool_acquire`, `gst_d3d12_decoder_cpb_get_bitstream`, `gst_d3d12_decoder_cpb_get_command_allocator`.
- **Dependencies:** GStreamer core and D3D12 public headers.
- **Integration role:** Narrow API boundary that hides CPB reuse internals from decoder logic.
- **Risks/study notes:** Callers must honor miniobject refcounting and unref CPBs only after GPU fence notification ownership is set.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12deinterlace.cpp`
- **Purpose:** Implements `d3d12deinterlace` element using D3D12 YADIF, including caps handling, latency reporting, optional pre/post color conversion, and GPU command submission.
- **Important symbols/config:** Properties `fields` (`all/top/bottom`) and `engine` (`auto/3d/compute`); `DeinterlaceConvCtx` for conversion path; `gst_d3d12_yadif_*` push/pop/drain pipeline.
- **Dependencies:** `GstD3D12BaseFilter`, `gstd3d12yadif`, D3D12 converters, command allocator pool, fence data pool.
- **Integration role:** Post-decode/post-capture filter for interlaced streams; negotiates D3D12-memory caps and preserves overlay-composition meta.
- **Risks:** Stateful behavior across events/segments/flush plus internal buffering can cause ordering bugs; conversion fallback is format-specific (RGB15/16 special-case), so unsupported edge formats should be tested.
- **Study notes:** Key flow is `submit_input_buffer -> yadif_push -> generate_output -> optional post-convert`; passthrough is enabled for progressive streams.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12deinterlace.h`
- **Purpose:** Type declaration for `GstD3D12Deinterlace`.
- **Important symbols/config:** `GST_TYPE_D3D12_DEINTERLACE`, final type deriving from `GstD3D12BaseFilter`.
- **Dependencies:** GStreamer core + local base filter header.
- **Integration role:** Public class declaration used by plugin registration and downstream compile units.
- **Risks/study notes:** No behavior here; all functional concerns are in `.cpp`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12dpbstorage.cpp`
- **Purpose:** DPB storage helper for encoder reconstructed/reference frame management.
- **Important symbols/config:** `OwnedTexture` pool entries, `array_of_textures` vs single-array-texture mode, DPB vectors of resource pointers/subresources.
- **Dependencies:** D3D12 resource creation, GStreamer object lifecycle, plugin utility helpers.
- **Integration role:** Supplies `D3D12_VIDEO_ENCODER_RECONSTRUCTED_PICTURE` and `D3D12_VIDEO_ENCODE_REFERENCE_FRAMES` to encoder-side logic.
- **Risks:** No internal locking; assumes single-threaded or externally synchronized access. Non-array mode cannot grow and fails hard when no free slot.
- **Study notes:** `clear_dpb/remove_oldest_frame` drive texture reuse; good target for reference-lifetime tests under B-frame pressure.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12dpbstorage.h`
- **Purpose:** Declares encoder DPB storage API.
- **Important symbols/config:** constructors/accessors for acquire/add/reference/remove/clear/size queries.
- **Dependencies:** GStreamer video and D3D12 plugin utils.
- **Integration role:** Clean interface for encoder modules needing reconstructed/reference picture bookkeeping.
- **Risks/study notes:** API exposes mutable state operations; caller sequencing correctness is critical (acquire -> add -> remove/clear).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12dxgicapture.cpp`
- **Purpose:** DXGI desktop duplication capture backend for D3D12 screen capture, including HDR handling, dirty/move rect composition, and optional mouse cursor blending.
- **Important symbols/config:** Global reuse list `g_dupl_list` (one duplication session per monitor/process), `DesktopDupCtx` (D3D11 duplication pipeline), `PtrInfo` cursor-shape decoding, SDR white-level probing, shader-based dirty-rect render path.
- **Dependencies:** DXGI desktop duplication (D3D11), D3D12 interop/shared fences, GStreamer D3D12 converter/fence pools, Win32 display APIs, shader blobs from `gst/d3dshader`.
- **Integration role:** Concrete `GstD3D12ScreenCapture` implementation used to capture monitor frames into D3D12-backed buffers with synchronization and overlay options.
- **Risks:** Many platform edge cases (HDR/SDR switching, DPI-awareness requirements, session disconnect/device removed errors); capture reset/retry logic is essential and non-trivial.
- **Risks (maintainability):** Mixed D3D11/D3D12 command/fence ownership and multiple shader paths (SDR, scRGB, tone-map) increase regression surface.
- **Study notes:** Follow lifecycle `new/open -> prepare -> do_capture`; mouse rendering path (`gst_d3d12_dxgi_capture_draw_mouse`) is separate GPU pass over captured frame.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12dxgicapture.h`
- **Purpose:** Declares DXGI capture class and capture entry points.
- **Important symbols/config:** `gst_d3d12_dxgi_capture_new`, `gst_d3d12_dxgi_capture_do_capture`.
- **Dependencies:** GStreamer video and local `gstd3d12screencapture.h`.
- **Integration role:** Public API surface used by D3D12 screen-capture elements to instantiate and drive per-frame capture.
- **Risks/study notes:** Callers must pass valid crop bounds and handle non-OK flow returns signaling expected transient capture failures or mode changes.

