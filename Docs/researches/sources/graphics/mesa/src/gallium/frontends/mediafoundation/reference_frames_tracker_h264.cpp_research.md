# Research: sources/graphics/mesa/src/gallium/frontends/mediafoundation/reference_frames_tracker_h264.cpp

Source group: `group-021188-d9138043c499`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/hmft_entrypoints.h`
- **Purpose:** Central declaration hub for the DX12 Media Foundation encoder MFT (`CDX12EncHMFT`), including COM interfaces, codec-specific compile-time wiring, constants, and encoder state.
- **Important symbols/config:** `CDX12EncHMFT` (implements `IMFTransform`, `ICodecAPI`, `IMFMediaEventGenerator`, `IMFShutdown`, `IMFRealTimeClientEx`), `HMFT_GUID` selected by `MFT_CODEC_*`, `MFT_INPUT_QUEUE_DEPTH`, `MFT_STAT_POOL_MIN_SIZE`, FOURCC macros, custom experimental `CODECAPI_*` GUIDs.
- **Dependencies/integration:** Bridges MF + D3D11/D3D12 + Gallium (`pipe_video_codec`, `vl_winsys`), inherits device plumbing from `CMFD3DManager`, uses `reference_frames_tracker` and `encoder_capabilities`.
- **Risks:** Very large mutable state surface (threading + mode flags) increases regression risk; many feature paths are codec-conditional; external experimental GUID contracts may drift across SDKs.
- **Study notes:** Start from class lifecycle (`Initialize`, `SetOutputType`, `SetInputType`, `ProcessInput/Output`, `Shutdown`) and map each member group to that lifecycle.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/macros.h`
- **Purpose:** Common HRESULT/cleanup convenience macros for this frontend.
- **Important symbols/config:** `CHECKHR_GOTO`, `CHECKBOOL_GOTO`, `CHECKNULL_GOTO`, `SAFE_RELEASE`, `SAFE_DELETE`, `SAFE_CLOSEHANDLE`.
- **Dependencies/integration:** Relies on local `hr` variable convention and `debug_printf`; heavily used in MFT methods for structured error flow.
- **Risks:** Macro control flow obscures ownership/lifetime; `SAFE_RELEASE`/`SAFE_DELETE` are unsafe with smart pointers and can hide double-release bugs if mixed.
- **Study notes:** When reading call sites, always identify the local `done:` path and which resources are expected to remain valid after jump.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/meson.build`
- **Purpose:** Build orchestration for mediafoundation frontend and per-codec static libraries.
- **Important symbols/config:** warning-as-error flags (`mf_cpp_args`), SDK probe for `InputQPSettings.step` vs `steps`, codec matrix via `-DMFT_CODEC_*`, WPP preprocess target, option gates (`mediafoundation-codecs`, `mediafoundation-store-dll`).
- **Dependencies/integration:** Couples Mesa Gallium build with Windows tracing (`tracewpp`) and DirectX-Headers; emits one static library per enabled codec (`h264enc`,`h265enc`,`av1enc`).
- **Risks:** SDK compatibility probe is brittle to future struct changes; codec-option mismatch with global `video-codecs` hard-fails configure.
- **Study notes:** For build/debug issues, inspect generated defines and confirm only one `MFT_CODEC_*` is active per target.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mfbufferhelp.cpp`
- **Purpose:** Utility layer for media-type sizing, MF buffer resource extraction, sample copying, and attaching Gallium resources as MF sample extensions.
- **Important symbols/config:** `MFTypeToBitmapInfo`, `MFTypeToImageSize`, `MFBufferToDXType` (D3D11/D3D12 overloads), `MFCopySample`, `MFAttachPipeResourceAsSampleExtension`.
- **Dependencies/integration:** Uses MF DXGI buffer APIs, `VideoBufferLock`, Gallium `resource_get_handle`, and D3D12 sync object command interface.
- **Risks:** `MFCopySample` has CPU/GPU path complexity and potential source/destination confusion; extension attachment depends on correct queue/fence signaling.
- **Study notes:** Track lock/unlock and buffer length paths carefully; verify extension GUID usage matches consumer expectations.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mfbufferhelp.h`
- **Purpose:** Public declarations for MF buffer/type helper functions used by transform code.
- **Important symbols/config:** Function prototypes above; explicit D3D12 queue + `guidExtension` contract for extension attachment.
- **Dependencies/integration:** Shared include between encode/transform units; ties MF sample metadata to Gallium resources.
- **Risks:** API-level assumptions (non-null pointers, valid subresource indices) are enforced only at runtime.
- **Study notes:** Use this as quick index before diving into helper implementation behavior in `.cpp`.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mfd3dmanager.cpp`
- **Purpose:** Device-manager bridge between MF DXGI manager, D3D11/12 devices, Gallium screen/context creation, and queue-priority scheduler registration.
- **Important symbols/config:** `CMFD3DManager::xOnSetD3DManager`, `xReopenDeviceManager`, `GetDeviceInfo`, `UpdateGPUFeatureFlags`, `MFTRegisterWorkQueue`/`MFTUnregisterWorkQueue`.
- **Dependencies/integration:** IMFDXGIDeviceManager services + fallback D3D11->D3D12 creation, Gallium winsys/screen/context setup, optional MF DXGI scheduler client.
- **Risks:** Reopen/shutdown ordering is delicate; partial scheduler support across SDK/runtime versions can create divergent behavior.
- **Study notes:** Understand `Shutdown(false)` vs full shutdown and why queue registrations are explicitly cleared before handle close.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mfd3dmanager.h`
- **Purpose:** Declarations and state for D3D/MF/Gallium device management subsystem.
- **Important symbols/config:** `CMFD3DManager` members for devices, allocators, stats pools, interop info, GPU feature flags, plus local forward declarations for experimental `IMFDXGIScheduler*`.
- **Dependencies/integration:** Pulls Gallium interop public API (`d3d12_interop_public.h`) and Windows MF/D3D headers; base class for `CDX12EncHMFT`.
- **Risks:** Forward-declared experimental interfaces may diverge from future official SDK signatures.
- **Study notes:** Use this header to map ownership boundaries: what transform inherits vs what transform owns directly.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mfmediaeventgenerator.cpp`
- **Purpose:** Implements MF event-generator methods by forwarding to internal `IMFMediaEventQueue`.
- **Important symbols/config:** `BeginGetEvent`, `EndGetEvent`, `GetEvent`, `QueueEvent`, special-case `METransformDrainComplete` stream-id tagging.
- **Dependencies/integration:** Depends on `m_spEventQueue`, lock discipline, and `CheckShutdown`.
- **Risks:** Event ordering correctness depends on callers maintaining lock/state transitions; partial logging only.
- **Study notes:** Correlate with `ProcessMessage`/thread output paths that trigger `METransformNeedInput` and `METransformHaveOutput`.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mfpipeinterop.cpp`
- **Purpose:** Conversion utility layer between MF/D3D codec enums, Gallium profiles/formats, and helper mappings.
- **Important symbols/config:** `ConvertAVEncVProfileToPipeVideoProfile`, `ConvertPipeProfileToSpecProfile`, `ConvertFourCCToPipeFormat`, `ConvertProfileToSubtype`, `GetChromaFormatIdc`, `ConvertErrnoRetToHR`.
- **Dependencies/integration:** Used by media-type validation and encoder setup paths in `mftransform.cpp`.
- **Risks:** Default/fallthrough behavior can hide unsupported profile handling; one switch (`ConvertAVEncH265VProfileToPipeVideoProfile`) has a likely fallthrough bug around `Main_444_8`.
- **Study notes:** Validate each mapping against actual driver capabilities (`PIPE_VIDEO_CAP_SUPPORTED`) to avoid accepting impossible configurations.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mfpipeinterop.h`
- **Purpose:** Exposes profile/format/HRESULT conversion helpers to other frontend modules.
- **Important symbols/config:** Declarations matching `.cpp`; central interface for translating MF-facing values into Gallium-facing values.
- **Dependencies/integration:** Included by transform and codec-control logic.
- **Risks:** Header API stability is critical since mappings encode behavior policy, not just type conversion.
- **Study notes:** Keep header and implementation in sync; any new codec/profile needs explicit declaration here.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mfrealtimeclientex.cpp`
- **Purpose:** Stub implementation of `IMFRealTimeClientEx`.
- **Important symbols/config:** `RegisterThreadsEx`, `UnregisterThreads`, `SetWorkQueueEx` all return `E_NOTIMPL` (with minor argument checks in `RegisterThreadsEx`).
- **Dependencies/integration:** Interface is declared/implemented to satisfy COM contract but not functionally integrated.
- **Risks:** Clients expecting real-time scheduling hints get no-op behavior.
- **Study notes:** If latency/scheduling issues arise in host pipelines, this file is a likely extension point.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mfshutdown.cpp`
- **Purpose:** Implements transform shutdown state checks and teardown entrypoint.
- **Important symbols/config:** `CheckShutdown`, `GetShutdownStatus`, `Shutdown` calling `OnFlush` + `CleanupEncoder`.
- **Dependencies/integration:** Synchronizes through `m_lockShutdown`, participates in all other API guards via `CheckShutdown`.
- **Risks:** `OnFlush`/`CleanupEncoder` side effects during concurrent calls are sensitive; correctness depends on broader lock discipline.
- **Study notes:** Pair this with thread loop exit logic in `CleanupEncoder`/`xThreadProc`.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/mftransform.cpp`
- **Purpose:** Core MFT behavior: media-type negotiation, input submission, async encode thread, output sample assembly, metadata attachment, and message/event flow.
- **Important symbols/config:** `CheckMediaType`, `OnInputTypeChanged`, `OnOutputTypeChanged`, `InitializeEncoder`, `ProcessInput`, `xThreadProc`, `FinalizeAndEmitOutputSample`, `ProcessOutput`, `SetEncodingParameters`, `CalculateMaxOutputBitstreamSize`.
- **Dependencies/integration:** Integrates MF COM surface, Gallium `pipe_video_codec`, DPB/reference trackers, D3D12 fences/events, stats buffer pools, and sample-extension helpers.
- **Risks:** High concurrency complexity (`m_lock`, `m_encoderLock`, output queue lock, events, concurrent_queue); multi-path output (full-frame vs sliced, contiguous vs non-contiguous NALs) is fragile; fence lifetime and handle conversion errors can hard-fail encoding.
- **Study notes:** Best reading order: type negotiation -> encoder init -> `ProcessInput` submission -> `xThreadProc` completion path -> `ProcessOutput`; track counters (`m_dwNeedInputCount`, etc.) as protocol invariants.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/pipe_headers.h`
- **Purpose:** Thin aggregation header for Gallium video codec/state enums and structs.
- **Important symbols/config:** Includes `p_video_codec.h`, `p_video_enums.h`, `p_video_state.h`.
- **Dependencies/integration:** Used broadly to standardize access to Gallium video types.
- **Risks:** Minimal; mainly include-order and compile dependency surface.
- **Study notes:** Treat as compatibility shim to reduce repetitive includes.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/reference_frames_tracker.h`
- **Purpose:** Abstract interfaces/types for reference-frame and intra-refresh tracking independent of codec-specific implementation.
- **Important symbols/config:** `reference_frames_tracker` virtual API (`begin_frame`, `advance_frame`, `release_reconpic`, `get_frame_descriptor`), async token object, `intra_refresh_tracker`, `intra_refresh_slices_config`.
- **Dependencies/integration:** Consumed by transform encode path to prepare per-frame DPB/reference metadata and deferred buffer release.
- **Risks:** Empty base descriptor type forces downcast in codec-specific code; contract misuse can become UB.
- **Study notes:** Understand ownership of `reference_frames_tracker_dpb_async_token` (allocated/consumed across async boundary).

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/reference_frames_tracker_av1.cpp`
- **Purpose:** Placeholder compile unit for AV1 tracker path.
- **Important symbols/config:** Guarded by `#if MFT_CODEC_AV1ENC` but currently empty.
- **Dependencies/integration:** Built conditionally, but no logic yet.
- **Risks:** AV1 path likely lacks dedicated DPB/reference management, implying reliance on generic/minimal behavior elsewhere.
- **Study notes:** This is an intentional gap; AV1 feature parity work will likely start here plus companion header.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/reference_frames_tracker_av1.h`
- **Purpose:** Placeholder header for AV1 reference tracker declarations.
- **Important symbols/config:** Guarded and empty.
- **Dependencies/integration:** None yet beyond include scaffolding.
- **Risks:** Signals incomplete AV1-specific tracking API.
- **Study notes:** Compare against H264/H265 tracker headers when implementing AV1 parity.

### `sources/graphics/mesa/src/gallium/frontends/mediafoundation/reference_frames_tracker_h264.cpp`
- **Purpose:** Full H.264 reference/GOP/LTR/intra-refresh tracking implementation, including DPB allocation/release coordination and picture-descriptor state generation.
- **Important symbols/config:** `reference_frames_tracker_h264::begin_frame`, `PrepareFrameRefLists`, MMCO emitters, GOP state (`ResetGopStateToIDR`, `GOPStateBeginFrame`, `advance_frame`), `intra_refresh_tracker_row_h264`.
- **Dependencies/integration:** Works with `dpb_buffer_manager`, codec profile/format conversion, transform async token release model, and DX12 two-pass optional downscaled DPB manager.
- **Risks:** Complex state machine (LTR bitmaps, temporal layers, MMCO ordering, force-key/IDR reset); asserts encode assumptions (e.g., max L0 refs, B-frame count handling) that may not hold if configs evolve.
- **Study notes:** Track three evolving states separately: GOP counters/POC, DPB contents, and LTR validity bitmaps; verify how `dirtyRectFrameNum` threads through snapshot state.

