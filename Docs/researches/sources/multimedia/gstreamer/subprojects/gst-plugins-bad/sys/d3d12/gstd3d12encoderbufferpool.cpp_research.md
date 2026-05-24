# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12encoderbufferpool.cpp

Source group: `group-024542-6da02ab372b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12encoder.cpp`
- **Purpose:** Abstract D3D12 video-encoder base (`GstVideoEncoder` subclass) that manages device/session/command submission, input upload, async output handling, and bitstream extraction.
- **Important symbols/config:**
  - `GstD3D12EncoderPrivate`, `EncoderCmdData`, `EncoderSessionData`, `EncoderOutputData`
  - `ASYNC_DEPTH=4`
  - Vfunc flow: `open/start/set_format/handle_frame/finish/flush/stop/close`
  - Capability/feature checks via D3D12 `CheckFeatureSupport`
  - Threaded output queue (`gst_vec_deque` + condition variable)
- **Dependencies:** GStreamer video encoder base, GStreamer D3D12 helpers (device, queue, fences, pools), Direct3D12 Video Encode (`ID3D12VideoDevice3`, command list2), local `gstd3d12encoderbufferpool`.
- **Integration role:** Core reusable engine used by codec-specific encoders (e.g., H.264) through class hooks (`new_sequence`, `start_frame`, `end_frame`).
- **Risks:**
  - `gst_d3d12_encoder_flush()` returns `GST_FLOW_OK` in a `gboolean` API; `GST_FLOW_OK==0` can be interpreted as `FALSE`.
  - Bitstream buffer size is hardcoded (`8MB`) with TODO; oversized frames can fail/truncate depending on HW behavior.
  - DTS handling for B-frames is TODO (`dts=pts`), can break proper reordering/timestamps.
- **Study notes:** Understand fence lifetime ownership (`GstD3D12FenceData`) and barrier construction in `gst_d3d12_encoder_build_command()`; this is the synchronization-critical path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12encoder.h`
- **Purpose:** Public/semipublic base API and type contract for D3D12 encoders.
- **Important symbols/config:**
  - `GstD3D12EncoderConfig` (profile/level/codec config/gop/layout/rate-control/support flags)
  - Class hooks: `new_sequence`, `start_frame`, `end_frame`
  - Enum exports for rate-control, subregion layout, SEI insert modes
  - `gst_d3d12_encoder_check_needs_new_session()`
- **Dependencies:** GStreamer core/video, GStreamer D3D12 headers, D3D12 video encode structs.
- **Integration role:** Shared ABI layer between generic encoder core and codec implementations.
- **Risks:** Struct is large and pointer-rich (embedded D3D12 config pointers); caller must keep pointees valid across use.
- **Study notes:** The `CHECK_SUPPORT_FLAG` macro is central to reconfiguration decisions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12encoderbufferpool.cpp`
- **Purpose:** Custom miniobject pool holding three D3D12 resources per frame: HW metadata, CPU-readable resolved metadata, and bitstream buffer.
- **Important symbols/config:**
  - `_GstD3D12EncoderBuffer` miniobject with custom `dispose` returning to pool
  - `GstD3D12EncoderBufferPoolPrivate` queue + condvar
  - `gst_d3d12_encoder_buffer_pool_acquire()` blocking behavior when fixed-size pool is empty
- **Dependencies:** GStreamer miniobject/object, D3D12 resource allocation, WRL `ComPtr`.
- **Integration role:** Used by encoder core to recycle encode output resources and reduce per-frame allocation overhead.
- **Risks:**
  - Uses CPU write-back heap for resolved metadata/bitstream; readback performance characteristics may vary.
  - Blocking acquire path can stall upstream if output thread cannot keep up.
- **Study notes:** Disposal model is unusual but efficient: unref triggers pool-return rather than immediate free.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12encoderbufferpool.h`
- **Purpose:** API surface for encoder buffer pool and buffer accessors.
- **Important symbols/config:** `gst_d3d12_encoder_buffer_pool_new/acquire`, `get_metadata/get_resolved_metadata/get_bitstream`, ref/unref helpers.
- **Dependencies:** GStreamer + D3D12.
- **Integration role:** Interface consumed directly by encoder core.
- **Risks:** Callers must release returned `ID3D12Resource*` refs (functions `AddRef` before returning).
- **Study notes:** Pool size `0` means effectively unbounded alloc-on-demand behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12fisheyedewarp.cpp`
- **Purpose:** D3D12 compute-shader fisheye dewarp filter with multiple projection modes and runtime camera/view controls.
- **Important symbols/config:**
  - Projection/rotation enums exported as plugin API
  - Rich property set: fisheye center/radius, viewport, ROI, FOVs, rotation space/order/angles, inner radius
  - `DewarpConstBuf` passed as root constants; LUT texture `uv_remap` rebuilt when properties change
  - Uses `GstD3D12Converter` for final remap application/output formatting
- **Dependencies:** `GstD3D12BaseFilter`, D3D12 compute pipeline/root signature, shader blobs from `gst/d3dshader`.
- **Integration role:** Hardware-accelerated video transform element (`d3d12fisheyedewarp`) in D3D12 pipeline graphs.
- **Risks:**
  - High property flexibility means many invalid-but-accepted combinations (extreme FOV/ROI values) can produce distorted output.
  - Projection `PASSTHROUGH` switches to queued buffer forwarding path; behavior differs from compute path (important for metadata/latency expectations).
- **Study notes:** `rotation-space` changes matrix multiplication order semantics (intrinsic vs extrinsic); test this explicitly in validation pipelines.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12fisheyedewarp.h`
- **Purpose:** Final type declaration for fisheye dewarp element.
- **Important symbols/config:** `GST_TYPE_D3D12_FISHEYE_DEWARP`.
- **Dependencies:** `gstd3d12basefilter.h`.
- **Integration role:** Minimal public hook for element registration/typing.
- **Risks:** None beyond base-class contract.
- **Study notes:** Most behavior is intentionally private to `.cpp`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12graphicscapture.cpp`
- **Purpose:** Windows Graphics Capture backend for D3D12 screen/window capture, including dispatcher-thread orchestration and D3D11↔D3D12 interop.
- **Important symbols/config:**
  - Dynamic API loading (`g_vtable`) from `d3d11/combase/user32/coremessaging`
  - `QueueManger` singleton hosting dispatcher queue thread
  - `GraphicsCapture` COM runtime class handling `FrameArrived` and `ItemClosed`
  - Dual output paths: `GetD3D12Frame()` (GPU memory + shared fence), `GetVideoFrame()` (CPU BGRA via staging)
  - Crop support + optional client-area cropping
- **Dependencies:** WinRT capture APIs, D3D11.4/5, D3D12, DXGI, DWM, GStreamer D3D12 screen-capture abstraction.
- **Integration role:** Backend implementation behind `GstD3D12ScreenCapture` for screen-capture elements.
- **Risks:**
  - Heavy cross-thread/COM/event coordination; shutdown races are possible if queue/thread teardown ordering changes.
  - Dynamic loading failures degrade feature availability at runtime (platform/version dependent).
- **Study notes:** Shared-fence signaling (`ID3D11Fence` to `ID3D12Fence`) is the key zero-copy bridge for D3D12 output mode.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12graphicscapture.h`
- **Purpose:** Public API for graphics-capture backend creation and controls.
- **Important symbols/config:** `gst_d3d12_graphics_capture_new`, cursor/border/client-only toggles, `do_capture`, global `deinit`.
- **Dependencies:** `gstd3d12screencapture.h`, Win32 `HWND/HMONITOR`.
- **Integration role:** Called by higher-level d3d12 screen capture elements to instantiate and operate backend.
- **Risks:** Requires valid window/monitor handles and supported OS runtime components.
- **Study notes:** `deinit()` matters for global dispatcher cleanup.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12h264dec.cpp`
- **Purpose:** D3D12 H.264 decoder element wrapper around shared D3D12 decoder proxy + DXVA H.264 parser/driver logic.
- **Important symbols/config:**
  - Type via `GST_D3D12_DECODER_DEFINE_TYPE_FULL`
  - Most operations forward to `gst_d3d12_decoder_*` helpers
  - Registration probes capability and creates per-device element names
- **Dependencies:** `GstDxvaH264Decoder`, shared `gstd3d12decoder` framework.
- **Integration role:** Concrete decode element (`d3d12h264dec`) registered per-capable adapter.
- **Risks:** Mostly delegation-based; correctness depends on shared decoder framework behavior.
- **Study notes:** Good entry point for understanding D3D12 decoder proxy lifecycle, not codec bitstream logic itself.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12h264dec.h`
- **Purpose:** Registration declaration for D3D12 H.264 decoder.
- **Important symbols/config:** `gst_d3d12_h264_dec_register(...)`.
- **Dependencies:** `gstd3d12decoder.h`.
- **Integration role:** Plugin init hook.
- **Risks:** None in header.
- **Study notes:** Decoder instances are type-generated dynamically per device.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12h264enc.cpp`
- **Purpose:** Concrete H.264 encoder built atop `GstD3D12Encoder`; handles profile negotiation, rate-control/GOP/slice reconfiguration, DPB management, SPS/PPS/AUD/SEI generation.
- **Important symbols/config:**
  - `GstD3D12H264EncPrivate` property/state hub
  - `GstD3D12H264EncGop` (frame numbering/IDR cadence)
  - `GstD3D12H264EncDpb` (reference/recon picture bookkeeping)
  - Reconfigure path: `update_gop`, `update_rate_control`, `update_slice`, `reconfigure`
  - Metadata path: CEA-708 caption conversion to H.264 registered-user-data SEI
- **Dependencies:** Base encoder, D3D12 video feature queries, GStreamer H.264 parser/bitwriter, DPB storage helper.
- **Integration role:** Actual `d3d12h264enc` element exposed to users; supplies codec-specific callbacks consumed by base encoder engine.
- **Risks (notable code issues):**
  - Property registration bug: `"qp-b"` is installed with `PROP_QP_I` ID (likely should be `PROP_QP_B`).
  - Getter bug: `PROP_QP_B` returns `qp_p` instead of `qp_b`.
  - Reconfigure compare bug: in QVBR branch, `cur = &config->cbr` (likely should be `&config->qvbr`), causing wrong change detection.
  - Profile mapping for `"constrained-baseline"` uses D3D12 main profile fallback; behavior may diverge from strict expectation.
- **Study notes:** This file is the policy layer; the base encoder file is the execution layer. Debug both together for runtime issues.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/d3d12/gstd3d12h264enc.h`
- **Purpose:** Registration declaration for D3D12 H.264 encoder.
- **Important symbols/config:** `gst_d3d12_h264_enc_register(...)`.
- **Dependencies:** GStreamer core/video + plugin utils.
- **Integration role:** Plugin init entry for encoder type registration.
- **Risks:** None in header.
- **Study notes:** Capability probing and type creation are fully implemented in `.cpp`.

