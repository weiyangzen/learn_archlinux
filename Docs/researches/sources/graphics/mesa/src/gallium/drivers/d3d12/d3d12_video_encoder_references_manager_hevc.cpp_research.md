# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_references_manager_hevc.cpp

Source group: `group-021022-9e843d71b8d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_references_manager_h264.cpp`

- **Purpose**
  - Builds per-frame H.264 reference state for D3D12 encode: DPB descriptors, L0/L1 lists, MMCO commands, reconstructed-picture target, and picture-control payload.
- **Important symbols/configuration**
  - `begin_frame(...)`: central state builder from `pipe_h264_enc_picture_desc`.
  - `get_current_frame_picture_control_data(...)`: copies `m_curFrameState` into `D3D12_VIDEO_ENCODER_PICTURE_CONTROL_CODEC_DATA1`.
  - `get_current_reference_frames()`: returns texture/subresource refs except for intra-only frames (`IDR` and `I`).
  - Static conversion helpers: `d3d12_video_encoder_convert_frame_type_h264`, friendly-name logger.
  - MMCO handling appends terminating op `memory_management_control_operation=0` if missing on non-IDR.
  - Static layout checks (`static_assert`) enforce binary compatibility for shallow reinterpret-cast of ref-list modification entries.
- **Dependencies**
  - Gallium pipe structs (`pipe_h264_enc_picture_desc`, DPB/reflist/slice fields).
  - D3D12 video encode structs/enums.
  - `d3d12_video_buffer` -> `d3d12_resource_resource(...)` for underlying `ID3D12Resource*`.
  - Debug infra: `debug_printf`, `d3d12_debug`, `D3D12_DEBUG_VERBOSE`.
- **Integration role**
  - Codec-specific implementation behind a shared references-manager interface; called by encoder pipeline between picture setup and `EncodeFrame`.
- **Risks**
  - Multiple raw-pointer exports (`pList*`, `pReferenceFrames...`, `pRefPicMarking...`) require vector storage lifetime stability until consume.
  - Reinterpret-cast for mod lists relies on exact struct layout; guarded, but brittle if upstream structs change.
  - `assert`-only validation (e.g., end marker idc==3) may disappear in release builds.
  - IDR long-term reference path contains a validation workaround (count=1 with minimal ops), potential behavior sensitivity across drivers.
- **Study notes**
  - Good reference for how Mesa maps H.264 slice/DPB semantics into D3D12’s explicit per-frame control model.
  - `print_dpb`/`print_l0_l1_lists`/`print_mmco_lists` are useful to understand expected runtime state shape.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_references_manager_h264.h`

- **Purpose**
  - Declares H.264 reference manager class implementing `d3d12_video_encoder_references_manager_interface`.
- **Important symbols/configuration**
  - Public API: `begin_frame`, `get_current_frame_picture_control_data`, `get_current_reference_frames`, `is_current_frame_used_as_reference`, `get_current_frame_recon_pic_output_allocation`.
  - State containers:
    - `d3d12_video_dpb` (resource/subresource arrays).
    - `current_frame_references_data` (DPB descriptors, recon pic, L0/L1 lists, MMCO ops).
  - `m_fArrayOfTextures` toggles subresource behavior for array-of-textures mode.
- **Dependencies**
  - `d3d12_video_types.h`, base references-manager header, D3D12 video types.
- **Integration role**
  - Header boundary for codec-specific reference bookkeeping used by encoder codepaths.
- **Risks**
  - Declares `update_fifo_dpb_push_front_cur_recon_pic()` but this snippet does not show implementation/use, worth tracing for dead/legacy API.
- **Study notes**
  - Class is stateful per frame; consumers must respect begin/use/end ordering.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_references_manager_hevc.cpp`

- **Purpose**
  - HEVC counterpart of H.264 manager: prepares per-frame HEVC picture-control and reference descriptors for D3D12 encode.
- **Important symbols/configuration**
  - `begin_frame(...)` ingests `pipe_h265_enc_picture_desc`, populates DPB descriptors/resources, L0/L1 refs/modifications, and recon output.
  - `d3d12_video_encoder_count_valid_reflist_entries_hevc(...)` determines active L0/L1 lengths.
  - `IsRefUsedByCurrentPic` computed by searching current reflists.
  - `get_current_reference_frames()` excludes only `HEVC_IDR_FRAME` (I-frames may still carry DPB context).
  - Debug print methods are compiled only under `#ifdef MESA_DEBUG`.
- **Dependencies**
  - Gallium HEVC pipe descriptors/slice structures.
  - D3D12 HEVC encode structs (`...HEVC2` variants).
  - Helpers from `d3d12_video_enc_hevc.h`, plus resource/video-buffer conversion.
- **Integration role**
  - Codec-specific reference-state adapter feeding D3D12 HEVC encode command preparation.
- **Risks**
  - Per-DPB-entry `std::find` over reflists is simple but O(DPB * refs); acceptable at small HEVC bounds but still per-frame overhead.
  - Pointer fields in `m_curFrameState` depend on vector lifetime similarly to H.264 path.
- **Study notes**
  - HEVC path deep-copies modification arrays (unlike H.264 shallow cast), reducing ABI-layout coupling risk.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_encoder_references_manager_hevc.h`

- **Purpose**
  - Declares HEVC reference manager class and its per-frame storage.
- **Important symbols/configuration**
  - Constructor pre-reserves vector capacities with `PIPE_H265_MAX_DPB_SIZE` / `PIPE_H265_MAX_NUM_LIST_REF` to reduce frame-time reallocations.
  - Public surface mirrors H.264 manager API.
  - Debug helpers only declared under `MESA_DEBUG`.
- **Dependencies**
  - `d3d12_video_types.h`, base interface header, and `pipe/p_video_state.h` for HEVC max constants.
- **Integration role**
  - Provides HEVC-specific implementation plugged into common encode flow.
- **Risks**
  - Reserve improves performance but does not cap; unexpected larger inputs still resize dynamically.
- **Study notes**
  - Compare against H.264 header: HEVC stores list modifications as `UINT` indices (not struct-typed operations).

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_proc.cpp`

- **Purpose**
  - Implements Gallium video post-processing backend on D3D12 (`ID3D12VideoProcessor1`): lifecycle, frame batching, caps negotiation, command submission, fences, and synchronization.
- **Important symbols/configuration**
  - Pipe callbacks: `begin_frame`, `process_frame`, `end_frame`, `flush`, `destroy`, `fence_wait`.
  - `d3d12_video_processor_create(...)`: initializes D3D12 video device, processor, command queue/list/allocators/fences, and callback wiring.
  - Dynamic VP recreation in `end_frame` when input count or input/output formats differ from current processor object.
  - Resource state transitions around `ProcessFrames1`: `COMMON -> VIDEO_PROCESS_{READ/WRITE} -> COMMON`.
  - Residency handling: `d3d12_promote_to_permanent_residency` for output and all inputs before execution.
  - Sync model:
    - Rolling async pool index: `fenceValue % D3D12_VIDEO_PROC_ASYNC_DEPTH`.
    - Pre-begin wait for old in-flight slot.
    - Fence/event wait helpers and allocator reset after completion.
  - Capability probing:
    - `CheckFeatureSupport(D3D12_FEATURE_VIDEO_PROCESS_SUPPORT)` across descending resolution list.
    - `...REFERENCE_INFO` query to set past/future frame requirements.
- **Dependencies**
  - D3D12 COM interfaces (`ID3D12VideoDevice`, `ID3D12VideoProcessor1`, command queue/list, fences).
  - Mesa D3D12 glue: screen/context, fence utils, residency, format/color-space helpers.
  - Gallium pipe video codec/vpp interfaces and regions/orientation enums.
- **Integration role**
  - Core bridge from Gallium VPP requests into D3D12 video-process command stream; also integrates with frontend priority manager queue registration.
- **Risks**
  - Heavy `assert`-driven error handling; non-debug behavior may be abrupt/limited recovery.
  - `flush()` blocks CPU on multiple waits (frontend flush fence, input surface fence, residency fence), which can hurt throughput/latency.
  - VP recreation path can be frequent if stream formats/counts vary frame-to-frame.
  - Capability check logs unsupported flags but continues; later create/execute may fail depending on driver behavior.
- **Study notes**
  - Good file to trace command submission ordering and cross-queue synchronization in Mesa’s D3D12 video stack.
  - `D3D12_VIDEO_PROC_ASYNC_DEPTH = 36` is a key pipeline-depth tuning constant.

---

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_proc.h`

- **Purpose**
  - Declares D3D12 video processor API surface and `d3d12_video_processor` state struct.
- **Important symbols/configuration**
  - Pipe-facing functions: create/destroy/begin/process/end/flush/fence_wait.
  - Internal helpers: caps creation, command-object creation, rotation conversion, fence sync, pool index.
  - `d3d12_video_processor` struct captures:
    - D3D12 objects (video device, processor, queue, list, allocators, fences).
    - Current frame batch (`m_OutputArguments`, `m_ProcessInputs`, `m_InputBuffers`).
    - Scratch vectors (`m_barrierTransitionsScratch`, `m_inputFormatsScratch`).
    - Sync state (`m_fenceValue`, `m_needsGPUFlush`, input-surface fence fields).
  - Constant `D3D12_VIDEO_PROC_ASYNC_DEPTH = 36`.
- **Dependencies**
  - `d3d12_video_types.h` and transitively D3D12/Gallium video types.
- **Integration role**
  - Contract between video-proc implementation and rest of D3D12 Gallium driver; also defines operational state layout.
- **Risks**
  - Large mutable state struct increases coupling; correctness depends on strict begin/process/end/flush sequencing.
- **Study notes**
  - Header is the map for understanding which fields are persistent across frames vs per-batch scratch/state.

