# Research: sources/graphics/mesa/src/gallium/frontends/mediafoundation/d3d12_suballoc_mediabuffer.cpp

Source group: `group-021187-e1edc3a49fdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/.clang-format`
- **Purpose:** Local formatting policy for the Media Foundation frontend, inheriting parent style but overriding line width, brace wrapping, spacing, and constructor formatting.
- **Important config:** `ColumnLimit: 132`, `BreakBeforeBraces: Custom`, explicit `BraceWrapping` rules, `BinPackArguments/Parameters: false`, and broad spacing customizations (`SpaceBeforeParensOptions`, `SpacesInParentheses`).
- **Dependencies:** Used by `clang-format`; no runtime effect.
- **Integration role:** Keeps this subdirectory’s C/C++ style consistent with Windows/Microsoft-influenced conventions in this frontend.
- **Risks:** Atypical spacing choices (e.g., spaces inside parentheses) can create noisy diffs versus neighboring Mesa code if developers format outside this directory’s config.
- **Study notes:** Compare with repo-root style to understand intentional local divergence.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/codecapi.cpp`
- **Purpose:** Implements most `ICodecAPI` parameter handling for `CDX12EncHMFT` (support checks, ranges, get/set values, validation, and logging).
- **Important symbols/config:** `CalculateQPFromQuality`, `CalculateQualityFromQP`, `StringFromCodecAPI`, `StringFromVariant`, extensive `SetValue`/`GetValue` branches for bitrate/QP/slices/LTR/dirty rect/two-pass/statistics/recon-picture options.
- **Dependencies:** MF/CodecAPI GUIDs, COM `VARIANT`/`SAFEARRAY`, HMFT state (`m_EncoderCapabilities`, GOP state, RC state), helper macros (`CHECKHR_GOTO`, etc.), and logging (`MFE_INFO/MFE_ERROR`).
- **Integration role:** This is the control plane bridging app-facing CodecAPI knobs to Gallium/D3D12 encoder state consumed later by `PrepareForEncode*`.
- **Risks:**  
  - `StringFromVariant`: `else if( Value->vt = VT_UI8 )` is assignment, not comparison; can corrupt behavior/logging paths.  
  - `StringFromCodecAPI` has duplicated `CODECAPI_AVEncSliceGenerationMode` branch (harmless but error-prone).  
  - Layer selection check likely off-by-one (`Value->ulVal > m_uiLayerCount` instead of `>=` for 0-based index).  
  - Several methods remain `E_NOTIMPL`, so API surface is partial.
- **Study notes:** Trace `SetValue` fields into `encode_h264/hevc.cpp` rate-control/slice logic to verify end-to-end semantics.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/context.h`
- **Purpose:** Defines `DX12EncodeContext`, a per-frame/per-submit container for resources, fences, metadata, and codec-specific picture descriptors.
- **Important symbols/config:** `encoderPicInfo` union (`h264enc`/`h265enc`/`av1enc`), async fence members, stats/recon resources, helper methods (`IsSliceAutoModeEnabled`, DPB accessors, frame-type/rate helpers, `SetPipeQPMapBufferInfo`), destructor cleanup.
- **Dependencies:** D3D12 types, COM (`ComPtr`), Gallium pipe resources/fences/video buffers, `reference_frames_tracker` structures.
- **Integration role:** Shared handoff object between `PrepareForEncode`, codec-specific `PrepareForEncodeHelper`, and submission/completion paths.
- **Risks:** Destructor assumes some weak refs (e.g., `pVlScreen`) are valid when specific resources exist; partially initialized contexts could be fragile if invariants break.
- **Study notes:** Verify lifetime ordering with async completion and fence callbacks; this object owns most per-frame cleanup complexity.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/d3d12_suballoc_mediabuffer.cpp`
- **Purpose:** Implements custom `IMFMediaBuffer` (`CD3D12BitstreamMFBuffer`) over a subrange of a D3D12 resource for bitstream output.
- **Important symbols/config:** COM refcounting (`AddRef/Release`), `Lock/Unlock` using D3D12 `Map/Unmap` with offset/length, `SetCurrentLength`.
- **Dependencies:** MF buffer interfaces, D3D12 resource handle import via Gallium `resource_get_handle`, `pipe_resource_reference`.
- **Integration role:** Provides MF-consumable output buffers without extra copy, mapping encoder output resource slices/suballocations.
- **Risks:** No explicit `m_spResource` null check before `Map`; relies on constructor path success.
- **Study notes:** Pair with slice-output logic in `encode.cpp` to understand how per-slice offsets/lengths are surfaced upstream.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/d3d12_suballoc_mediabuffer.h`
- **Purpose:** Declaration of `CD3D12BitstreamMFBuffer`.
- **Important symbols/config:** Holds `ID3D12Resource`, offset/length, mapped pointer, and referenced `pipe_resource`.
- **Dependencies:** COM (`IUnknown`, `IMFMediaBuffer`), D3D12, Gallium pipe types.
- **Integration role:** Header contract used where output MF samples are constructed.
- **Risks:** `m_pScreen` appears unused in implementation (possible leftover).
- **Study notes:** Confirms intent: zero-copy-ish MF wrapping over GPU buffer suballocation.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/dpb_buffer_manager.cpp`
- **Purpose:** Simple pool manager for DPB `pipe_video_buffer` objects.
- **Important symbols/config:** `get_fresh_dpb_buffer`, `release_dpb_buffer`, constructor pre-allocates pool and optional shared/render-target binds for readable reconstructed picture support.
- **Dependencies:** Gallium codec/context/screen APIs, `create_dpb_buffer`, video capability query.
- **Integration role:** Used by GOP/reference tracking (especially two-pass/downscaled reference flows) to recycle DPB surfaces.
- **Risks:** Pool exhaustion hard-asserts; no blocking/wait/retry policy.
- **Study notes:** Pool size sizing is determined by codec tracker creation; validate against in-flight queue depth and low-latency mode.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/dpb_buffer_manager.h`
- **Purpose:** DPB pool manager declaration.
- **Important symbols/config:** `dpb_buffer_manager_pool_entry { buffer, used }`, constructor sizing inputs, get/release API.
- **Dependencies:** `hmft_entrypoints.h` for shared types/macros.
- **Integration role:** Lightweight allocator abstraction used by codec GOP trackers.
- **Risks:** No thread-safety primitives; assumes serialized access.
- **Study notes:** Check caller threading model before reuse in async/parallel encode scenarios.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/encode.cpp`
- **Purpose:** Core per-frame preparation path (`PrepareForEncode`) plus dirty-rect validation.
- **Important symbols/config:** D3D11/D3D12 input interop paths, staging fence synchronization, software-sample fallback allocator, optional two-pass downscale via VP blit, GOP tracker begin-frame, ROI/move/dirty metadata extraction, GPU stats buffer allocation, reconstructed-picture buffer allocation, sliced/full-frame output buffer allocation strategy.
- **Dependencies:** MF sample/attributes, D3D11/12 interop, Gallium video buffer and VPP interfaces, encoder capabilities, stats buffer manager, GOP tracker.
- **Integration role:** Main data-plane bridge from incoming MF sample to populated `DX12EncodeContext` + pipe descriptors consumed by backend encode submit.
- **Risks:**  
  - Alignment mismatch currently asserts instead of graceful error/repad path.  
  - Complex fence choreography across D3D11/12/shared handles is failure-prone.  
  - Many optional feature branches increase state interaction risk (slice mode, dirty rect, two-pass, recon output).
- **Study notes:** Build a sequence diagram for both D3D11 shared-path and D3D12 path; that’s key to understanding synchronization correctness.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/encode_av1.cpp`
- **Purpose:** AV1 codec hooks/stubs for the shared HMFT encode framework.
- **Important symbols/config:** `PrepareForEncodeHelper`, `UpdateAV1EncPictureDesc`, `GetCodecPrivateData`, `CreateGOPTracker` mostly stubbed; `CheckMediaTypeLevel` minimally maps level; `GetMaxReferences` returns `PIPE_AV1_REFS_PER_FRAME`.
- **Dependencies:** Shared HMFT scaffolding and AV1 enums/types.
- **Integration role:** Placeholder integration point; AV1 path is structurally wired but not functionally complete in this file.
- **Risks:** Major functionality returns `S_OK` without doing real work or `E_NOTIMPL` for GOP tracker; AV1 encode likely incomplete.
- **Study notes:** Treat as scaffolding; compare with H264/HEVC files to identify required implementation gaps.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/encode_h264.cpp`
- **Purpose:** H.264-specific encode descriptor construction, headers generation, media-level checks, and GOP tracker creation.
- **Important symbols/config:** `UpdateH264EncPictureDesc`, `PrepareForEncodeHelper`, `GetCodecPrivateData`, `CheckMediaTypeLevel`, `GetMaxReferences`, `CreateGOPTracker`; handling for ROI, dirty rects, move regions, intra-refresh, slice control, RC modes, temporal layers/LTR.
- **Dependencies:** `reference_frames_tracker_h264`, Gallium H.264 picture structs, encoder capabilities, MF codec-level enums.
- **Integration role:** Codec-specific mapping from HMFT state/CodecAPI settings into Gallium `pipe_h264_enc_picture_desc`.
- **Risks:** High complexity in interdependent modes (dirty rect vs slice/intra-refresh, RC vs QP constraints, LTR statefulness); subtle regressions likely.
- **Study notes:** Focus first on reference-list/DPB population and RC block; those drive correctness and bitrate behavior.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/encode_hevc.cpp`
- **Purpose:** HEVC-specific counterpart to H.264 path (descriptor filling, header generation, level checks, references, GOP tracker).
- **Important symbols/config:** `UpdateH265EncPictureDesc`, `PrepareForEncodeHelper`, `GetCodecPrivateData`, HEVC level conversion/limits, `GetMaxReferences`, `CreateGOPTracker`; includes range-extension feature negotiation.
- **Dependencies:** `reference_frames_tracker_hevc`, HEVC pipe descriptors/caps, MF HEVC enums.
- **Integration role:** Converts HMFT/CodecAPI state into `pipe_h265_enc_picture_desc` and related HEVC metadata.
- **Risks:**  
  - Slice descriptor generation appears to have an indexing bug in MB mode: loop writes `num_slice_descriptors` entries, then writes one extra tail entry using `i` after loop (potential OOB).  
  - Same cross-feature complexity risks as H264 path.
- **Study notes:** Verify slice descriptor loop against H264 implementation; this is a likely correctness bug.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/encoder_capabilities.cpp`
- **Purpose:** Queries and caches all relevant Gallium encode capabilities for a profile.
- **Important symbols/config:** `encoder_capabilities::initialize`; populates dimensions, refs/DPB, RC support, intra-refresh, ROI/dirty/move, stats maps, sliced notifications, two-pass, PSNR, SAQ, readable recon picture, queue-priority support.
- **Dependencies:** `pipe_screen->get_video_param`, D3D12 interop device info query.
- **Integration role:** Central feature gate used throughout CodecAPI support checks and per-frame preparation logic.
- **Risks:** Capability assumptions propagate globally; incorrect cap mapping causes broad misbehavior.
- **Study notes:** This file defines the “truth” of what features should be exposed in `IsSupported` and enforced in `SetValue`.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/encoder_capabilities.h`
- **Purpose:** Data model for cached encoder capabilities.
- **Important symbols/config:** Large set of `UINT/BOOL` and bitfield unions mirroring Gallium cap enums; slice mode booleans; reconstructed picture and queue-priority flags.
- **Dependencies:** Gallium pipe headers/types, Windows base types.
- **Integration role:** Shared struct consumed across codecapi/encode codepaths for validation and feature branching.
- **Risks:** Wide mutable state object; adding new caps requires synchronized updates in both initialize and usage sites.
- **Study notes:** Keep this aligned with Gallium cap definitions to avoid stale/undefined fields.

## `sources/graphics/mesa/src/gallium/frontends/mediafoundation/hmft_entrypoints.cpp`
- **Purpose:** Public HMFT object lifecycle and class initialization entrypoints; defines available input/output MF media types and transform attributes.
- **Important symbols/config:** `CDX12EncHMFT` ctor/dtor, `Initialize`, `RuntimeClassInitialize`, `CreateInstance`; codec-conditional `rgOutputInfo`; default input types array (`NV12/P010/AYUV`); async MFT attributes (`MF_TRANSFORM_ASYNC`, `MF_SA_D3D11_AWARE`, `MF_SA_D3D12_AWARE`).
- **Dependencies:** MF runtime, `CMFD3DManager`, compile-time codec macros (`MFT_CODEC_H264ENC/H265ENC/AV1ENC`).
- **Integration role:** Entry boundary between COM/MF runtime and internal HMFT implementation modules.
- **Risks:** Strong compile-time codec exclusivity assumption (enforced with `static_assert`); misconfiguration breaks build/runtime availability.
- **Study notes:** Good top-level file to start when mapping exported DLL interface to internal implementation files.

