# Research: sources/graphics/mesa/src/gallium/frontends/mediafoundation/reference_frames_tracker_hevc.cpp

Source group: `group-021189-17589f8f280e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/reference_frames_tracker_h264.h`
- **Purpose**: Declares H.264 reference/GOP tracking and optional row-based intra-refresh wrapper for MediaFoundation encoder frontend.
- **Important symbols/config**:
  - `frame_descriptor_h264`: per-frame control/state (GOP periods, frame type, frame numbers/POC, LTR metadata, `long_term_reference_frame_info`).
  - `reference_frames_tracker_frame_descriptor_h264`: frame descriptor exposed to encoder backend, including L0 refs, ref-list mods, MMCO ops, DPB snapshot.
  - `reference_frames_tracker_h264`: core tracker (`begin_frame`, `advance_frame`, `release_reconpic`, GOP helpers, LTR bitmap/validity tracking, DPB managers).
  - `intra_refresh_tracker_row_h264`: decorator-like tracker combining ref tracking + intra-refresh wave state.
- **Dependencies**: gated by `MFT_CODEC_H264ENC`; uses Gallium/Mesa video types (`pipe_h2645_enc_picture_type`, `pipe_h264_enc_dpb_entry`, `pipe_video_buffer`), `dpb_buffer_manager`, base `reference_frames_tracker`.
- **Integration role**: Defines the H.264 control contract consumed by encode path; implementation likely mirrors HEVC file behavior (DPB lifecycle, GOP progression, LTR mark/use policy).
- **Risks**:
  - Bitmaps (`m_ActiveLTRBitmap`, `m_ValidLTRBitmap`) and pending LTR state can desync if call ordering is wrong.
  - Multiple state flags (`m_bLayerCountSet` vs `m_layer_count_set`) suggest possible duplication/confusion.
  - Interface exposes many optional knobs (`dirtyRectFrameNumSet`, LTR mask, layer count); correctness depends on caller consistency.
- **Study notes**: Compare with H.264 `.cpp` to confirm MMCO emission strategy and how `m_checkValidSTR`/`m_ValidSTRFrameNumNoWrap` are enforced.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/reference_frames_tracker_hevc.cpp`
- **Purpose**: Implements HEVC frame-reference tracking, DPB buffer lifecycle, GOP scheduling, LTR handling, and row-based intra-refresh wrapper.
- **Important symbols/config**:
  - Constructor initializes DPB capacity from codec refs + queue depth; asserts `m_MaxL0References == 1`.
  - `begin_frame(...)`: central state transition; allocates fresh DPB buffers, handles forced key/IDR reset, LTR mark/use, builds `dpb_snapshot` and L0 list, schedules old buffers for deferred release.
  - `PrepareFrameRefLists()`: picks max-POC prior frame as sole L0 reference; returns used-LTR bitmask.
  - GOP logic: `ResetGopStateToIDR`, `GetNextFrameType`, `GOPStateBeginFrame`, `advance_frame`.
  - Intra-refresh wrapper `intra_refresh_tracker_row_hevc`: forwards to underlying tracker and overlays IR wave (`start_ir_wave`, `reset_ir_state_desc`).
- **Dependencies**: `reference_frames_tracker_hevc.h`, `hmft_entrypoints.h`, `wpptrace.h`; Mesa/Gallium video structures; optional second-pass DPB manager.
- **Integration role**: Supplies per-frame encode descriptor and DPB state for HEVC MFT path; coordinates hardware buffer retention/release via async token.
- **Risks**:
  - `begin_frame` assumes non-null `pAsyncDPBToken` (dereferences without guard in multiple paths).
  - `PrepareFrameRefLists` assumes at least one previous frame (`assert` only).
  - LTR mask is truncated to `0xFFFF`; potential mismatch if configured LTR count exceeds 16.
  - IR `region_size = total_macroblocks / duration` may drop remainder macroblocks.
- **Study notes**: Verify caller always allocates async token; inspect encode submission path to confirm `l0_reference_list` index interpretation against `dpb_snapshot` ordering.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/reference_frames_tracker_hevc.h`
- **Purpose**: Declares HEVC tracker/intra-refresh structures and APIs used by MediaFoundation encoding frontend.
- **Important symbols/config**:
  - `frame_descriptor_hevc`: GOP/frame fields (`frame_type`, POC, reference kind, temporal/LTR info).
  - `reference_frames_tracker_frame_descriptor_hevc`: exported frame control block with L0 list and DPB snapshot.
  - `reference_frames_tracker_hevc`: main tracker class with DPB/LTR/GOP state.
  - `intra_refresh_tracker_row_hevc`: wrapper class implementing `intra_refresh_tracker`.
- **Dependencies**: gated by `MFT_CODEC_H265ENC`; depends on `dpb_buffer_manager.h`, `reference_frames_tracker.h`, Gallium video structs.
- **Integration role**: Public interface between encoder orchestration and HEVC-specific reference management implementation.
- **Risks**:
  - LTR bitmap operations rely on `m_MaxLongTermReferences` assertions; release builds may not guard invalid indices.
  - `std::deque<PrevFrameInfo>` is central mutable state; thread-safety is not provided at class level.
- **Study notes**: Header indicates only L0 refs and no explicit list1 handling; confirm B-frame reference strategy is intentionally simplified.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/staticasynccallback.h`
- **Purpose**: Macro utilities to embed `IMFAsyncCallback` implementations as inner members forwarding calls to parent object methods.
- **Important symbols/config**:
  - `STATICASYNCCALLBACK`: minimal callback, `QueryInterface` always `E_NOINTERFACE`.
  - `METHODASYNCCALLBACKEX`: full callback with `QI` for `IMFAsyncCallback`/`IUnknown`, configurable flags/queue.
  - Convenience variants: `METHODFASTCALLBACK`, `METHODASYNCCALLBACK`, `METHODASYNCRTCALLBACK`, `METHODASYNCIOCALLBACK`, `...EX2/EX3`.
  - Parent lookup via `offsetof(Parent, m_x##Callback)` pointer arithmetic.
- **Dependencies**: Media Foundation async interfaces/constants (`IMFAsyncCallback`, `MFASYNC_*`), COM conventions.
- **Integration role**: Reused by classes (e.g., stats manager) needing allocator/sample callbacks without separate COM object allocations.
- **Risks**:
  - `STATICASYNCCALLBACK` has non-compliant `QueryInterface` for cross-thread/DCOM marshalling; comment acknowledges this, hence EX macro.
  - `offsetof`-based container-of pattern assumes standard layout and exact member naming.
- **Study notes**: Prefer `METHODASYNCCALLBACKEX` forms in components that can cross apartment/process boundaries.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/stats_buffer_manager.cpp`
- **Purpose**: Manages pooled D3D12 “stats” resources, exposes them as Gallium `pipe_resource`, and reclaims them asynchronously when MF tracked samples are released.
- **Important symbols/config**:
  - COM lifetime: `QueryInterface` (`IUnknown` only), `AddRef`, `Release`.
  - Resource creation: `PipeFormatToD3D12Format`, `CreateSample`.
  - Factory: `stats_buffer_manager::Create(...)` with initial/max pool sizing.
  - Bridge helper: `AllocatePipeResourceFromD3D12Resource(...)` uses `resource_from_handle`.
  - Pool operations: `get_new_tracked_buffer`, `release_tracked_buffer` (mutex-protected).
  - `OnSampleAvailable`: MF callback waits on D3D12 sync object final release then returns entry to pool.
  - `AttachPipeResourceAsSampleExtension`: wraps pipe resource in `IMFMediaBuffer`, syncs with command queue, stores as sample extension GUID.
- **Dependencies**: Windows MF (`mfapi`, `mfidl`, tracked sample APIs), D3D12, WRL `ComPtr`, Gallium screen/context/resource handles, tracing/log macros.
- **Integration role**: Key interop layer between Gallium resources and MF sample extension mechanism for encoder side-channel/stat buffers.
- **Risks**:
  - `WaitForSingleObject(INFINITE)` in callback can block callback thread indefinitely if sync signaling fails.
  - Pool exhaustion currently asserts/logs and returns `NULL` (no dynamic grow despite max pool vector existing).
  - `QueryInterface` intentionally narrow (`IID_IUnknown` only); callers requesting other interfaces fail.
  - `AllocatePipeResourceFromD3D12Resource` manual `AddRef`/release path is subtle; misuse can leak or prematurely free.
- **Study notes**: Validate expected pool pressure vs `initial_pool_size/max_pool_size`; check whether callback queue and blocking wait are acceptable for target latency.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/stats_buffer_manager.h`
- **Purpose**: Declares pooled stats buffer manager API and embedded async callback member.
- **Important symbols/config**:
  - Public API: `get_new_tracked_buffer`, `release_tracked_buffer`, `AttachPipeResourceAsSampleExtension`, `Create`.
  - Embedded callback: `METHODASYNCCALLBACKEX(OnSampleAvailable, ..., MFASYNC_CALLBACK_QUEUE_MULTITHREADED)`.
  - Internal state: D3D12 device, GUID key for sample extension, `pipe_resource` template, vector pool entries.
- **Dependencies**: Gallium/vl headers, Windows COM/D3D12/MF, `staticasynccallback.h`, WRL.
- **Integration role**: Header contract consumed by encoder components needing reusable GPU-side stats surfaces and MF attachment.
- **Risks**:
  - Global `using namespace std;` in header broadens namespace pollution.
  - Raw `void*` target in `release_tracked_buffer` relies on exact resource identity matching.
- **Study notes**: Check includers for compile-time namespace collisions and ensure callback member naming aligns with macro assumptions.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/videobufferlock.cpp`
- **Purpose**: Implements RAII lock/unlock over `IMFMediaBuffer` with 2D-aware lock paths and optional remap/copy to normalized layout.
- **Important symbols/config**:
  - `lock(flags)`: tries `IMF2DBuffer2::Lock2DSize`, then `IMF2DBuffer::Lock2D`, then raw `IMFMediaBuffer::Lock`; validates min image size/stride.
  - Uses media type (`MF_MT_SUBTYPE`, `MF_MT_FRAME_SIZE`) + `MFGetStrideForBitmapInfoHeader`/`MFCalculateImageSize` for expected layout.
  - `lockRemap(...)`: optional top-down/restride copy using `MFCopyImage`; sets `_localAlloc`.
  - `unlock()`: unlocks the active lock interface and frees remap buffer.
  - Move assignment transfers lock ownership flags/pointers.
- **Dependencies**: Media Foundation APIs, helper `mfbufferhelp.h`, standard memory ops.
- **Integration role**: Utility for transform stages that need safe direct pixel access regardless of underlying MF buffer flavor.
- **Risks**:
  - `lockRemap` allocates `new BYTE[newPitch * lines()]`; overflow/huge allocation not explicitly guarded.
  - Move assignment doesn’t clear all moved-from pointers/data fields (flags are cleared), increasing accidental misuse risk if accessed post-move.
  - `unlock()` overwrites `hr` on each branch; earlier unlock failure can be masked by later success/failure.
- **Study notes**: Confirm callers depend only on destructor unlock and do not reuse moved-from objects.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/videobufferlock.h`
- **Purpose**: Declares `VideoBufferLock` RAII helper around MF media buffers with optional remap and metadata-derived stride/size behavior.
- **Important symbols/config**:
  - Ctors for direct buffer or sample+index.
  - Move-only semantics (`VideoBufferLock(VideoBufferLock&&)`, move assignment; no copy support).
  - Accessors: `data`, `dataTop`, `size`, `stride`, `lines`, `validate`.
  - Internal lock-state flags for three lock mechanisms and optional local remap allocation.
- **Dependencies**: Windows/MF headers, WRL `ComPtr`.
- **Integration role**: Shared low-level utility to simplify buffer handling across encode/processing components.
- **Risks**:
  - `lines()` divides by `abs(_lPitch)`; undefined if `_lPitch==0` and called before successful lock.
  - API exposes raw pointer access; lifetime depends on lock state discipline.
- **Study notes**: Callers should gate accessor use on successful `lock/lockRemap` results.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/wpptrace.cpp`
- **Purpose**: Initializes/tears down WPP + TraceLogging providers for codec-specific MediaFoundation encoder tracing.
- **Important symbols/config**:
  - Compile-time provider selection by codec macro:
    - H264: provider name `h264enc.etw`, GUID `0000e264-...`
    - H265: `h265enc.etw`, GUID `0000e265-...`
    - AV1: `av1enc.etw`, GUID `0000eaa1-...`
  - `WppInit()`: `TraceLoggingRegister`, `WPP_INIT_TRACING`, info log.
  - `WppClean()`: info log, `WPP_CLEANUP`, `TraceLoggingUnregister`.
- **Dependencies**: `wpptrace.h`, generated `wpptrace.tmh`, Windows tracing infra.
- **Integration role**: Central tracing lifecycle hooks likely called at module startup/shutdown.
- **Risks**:
  - Build hard-fails if no `MFT_CODEC_*` macro defined (`#error`).
  - Provider registration order matters; callers must pair init/cleanup correctly.
- **Study notes**: Confirm single-init/single-clean semantics in module entrypoints.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/wpptrace.h`
- **Purpose**: Declares WPP control GUID/macros and TraceLogging event helpers used across encoder frontend.
- **Important symbols/config**:
  - Codec-conditioned `DEFINE_MFE_WPP_GUID`.
  - WPP control macros (`WPP_CONTROL_GUIDS`, `WPP_FLAG_LEVEL_*`, `WPP_LEVEL_FLAGS_*`).
  - WPP function declarations via comments (`MFE_INFO`, `MFE_ERROR`, `MFE_WARNING`, `MFE_VERBOSE`).
  - TraceLogging provider declaration `TRACELOGGING_DECLARE_PROVIDER(g_hEtwProvider)`.
  - ETW helper macros: `HMFT_ETW_EVENT_START/STOP/INFO` writing pointer payload tagged by codec module string.
- **Dependencies**: Windows headers, `TraceLoggingProvider.h`, WPP preprocessing pipeline.
- **Integration role**: Shared observability layer for both textual WPP logs and ETW timeline-style events.
- **Risks**:
  - Macros assume global `g_hEtwProvider` availability and valid registration state.
  - Event helpers pass raw `this` pointers; useful for correlation but potentially sensitive in some telemetry contexts.
- **Study notes**: Ensure WPP tooling generates `.tmh` for all translation units using `MFE_*` macros.

