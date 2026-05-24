# Research: sources/graphics/mesa/src/amd/vulkan/radv_shader_object.c

Source group: `group-020777-ba2fd82875de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_shader_info.c`
- **Purpose:** Core NIR analysis pass for RADV shader metadata; walks instructions and stage info to populate `radv_shader_info` for compilation, linking, register programming, and pipeline decisions.
- **Important symbols/config:** `radv_nir_shader_info_init/pass/link`, `radv_nir_shader_info_merge`, `radv_select_hw_stage`; per-stage gatherers (`gather_shader_info_vs/fs/gs/tcs/tes/mesh/task/rt`); NGG helpers (`gfx10_get_ngg_info`, `radv_determine_ngg_settings`); IO mapping (`radv_gather_unlinked_io_mask`, patch variant).
- **Dependencies:** NIR IR/intrinsics (`nir`, `nir_xfb_info`, `nir_tcs_info`), AMD compiler helpers (`ac_nir`, `ac_shader_util`), RADV state/key structs (`radv_graphics_state_key`, `radv_shader_stage_key`, pipeline/layout/device headers).
- **Integration role:** Sits between NIR generation and backend compilation; computes descriptor usage, push-constant inlining masks, FS interpolation/exports, VS/GS/TES linkage masks, NGG/legacy GS sizing, workgroup sizes, and merged-stage behavior.
- **Risks:** Dense stage-conditional logic and many hardware-generation branches (`GFX9+`, `GFX10_3`, `GFX11/12`) can regress subtly; descriptor-set usage mask is 32-bit; correctness depends on linked/unlinked assumptions and accurate `gfx_state`/`stage_key`.
- **Study notes:** Trace `gather_intrinsic_info` first (dataflow roots), then `radv_nir_shader_info_pass` orchestration, then linker path (`radv_link_shaders_info`) and NGG decisions to understand how final flags drive backend codegen.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_shader_info.h`
- **Purpose:** Schema for all shader-analysis outputs consumed by RADV compile/link/register setup paths.
- **Important symbols/config:** `struct radv_shader_info` with stage sub-structs (`vs/gs/tes/tcs/ps/cs/ms`), output/export structures (`radv_vs_output_info`, `radv_streamout_info`), GS/NGG unions (`radv_legacy_gs_info` vs `gfx10_ngg_info`), and precomputed register container `radv_shader_regs`.
- **Dependencies:** Mesa shader enums/types, `ac_nir` tess IO metadata, RADV constants and SGPR location structures.
- **Integration role:** Shared contract across shader info pass, stage linking, shader creation, and hardware register emitters.
- **Risks:** Bitfield-heavy ABI-like struct; layout or flag interpretation changes can break cross-file assumptions.
- **Study notes:** Keep this header open while reading `radv_shader_info.c`; most gather logic directly populates these fields.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_shader_object.c`
- **Purpose:** Implements `VK_EXT_shader_object` lifecycle: create/destroy shaders from SPIR-V or precompiled binary, handle linked-stage creation, and export/import shader binary blobs.
- **Important symbols/config:** `radv_CreateShadersEXT`, `radv_DestroyShaderEXT`, `radv_GetShaderBinaryDataEXT`; init paths (`radv_shader_object_init_graphics/compute/binary`); stage setup (`radv_shader_stage_init`); layout handling (`radv_get_shader_layout`, independent sets merge).
- **Dependencies:** RADV pipeline compile/create paths (`radv_graphics_shaders_compile/create`, `radv_compile_cs`), pipeline cache UUID, blob I/O (`util/blob.h`), Vulkan entrypoints and object base helpers.
- **Integration role:** Bridges Vulkan shader-object API with RADV’s existing pipeline-stage compiler, including variant creation for VS/TES adjacency (`as_ls`, `as_es`) and GS copy shader management.
- **Risks:** Complex cleanup/ownership across multiple variants and linked batches; correctness relies on `nextStage`/linking heuristics; binary compatibility checks depend on cache UUID + BLAKE3 integrity.
- **Study notes:** Follow control flow from `radv_CreateShadersEXT` (unlinked vs linked) and then binary serialization/deserialization format symmetry (`radv_write_shader_binary` vs `radv_shader_object_init_binary`).

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_shader_object.h`
- **Purpose:** Defines shader-object container used by `VK_EXT_shader_object` implementation.
- **Important symbols/config:** `struct radv_shader_object` with main shader plus variant slots (`as_ls`, `as_es`, `gs.copy`), `code_type`, `dynamic_offset_count`, and non-dispatch handle casts.
- **Dependencies:** `radv_shader.h` and Vulkan object base/handle macros.
- **Integration role:** Runtime object stored in Vulkan handle table; used by creation, destruction, and binary export paths.
- **Risks:** Multiple optional pointers require strict lifecycle discipline to avoid leaks/double-unrefs.
- **Study notes:** Map each field to assignment sites in `radv_shader_object.c` to understand variant ownership.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_spm.c`
- **Purpose:** Manages SPM (streaming performance monitor) capture buffers and trace retrieval for profiling/RGP workflows.
- **Important symbols/config:** `radv_spm_init/finish`, `radv_emit_spm_setup`, `radv_get_spm_trace`; BO helpers (`radv_spm_init_bo/finish_bo/resize_bo`); env size override `RADV_CACHE_COUNTERS_BUFFER_SIZE`.
- **Dependencies:** SQTT helpers (`radv_sqtt_allocate_buffer`, destroy helper), AC SPM API (`ac_init_spm`, `ac_emit_spm_setup`, `ac_spm_get_trace`), Vulkan memory mapping entrypoints.
- **Integration role:** Optional sidecar to SQTT capture; supplies counter streams and auto-resizes buffer (except per-submit mode).
- **Risks:** Resize path destroys/recreates buffers; failures can silently disable useful profiling data; staging-buffer logic depends on dGPU memory behavior.
- **Study notes:** Compare buffer lifecycle with SQTT buffer lifecycle in `radv_sqtt.c` for shared patterns and failure handling.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_spm.h`
- **Purpose:** Public SPM API surface for RADV profiling integration.
- **Important symbols/config:** `radv_emit_spm_setup`, `radv_spm_init/finish`, `radv_get_spm_trace`.
- **Dependencies:** `radv_device.h`, `radv_queue.h`, AC trace structs via included headers.
- **Integration role:** Called from SQTT start/stop/capture logic and device init/teardown flows.
- **Risks:** Minimal header risk; correctness mostly in implementation.
- **Study notes:** Use as an index when navigating SQTT+SPM call chains.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_sqtt.c`
- **Purpose:** Implements SQTT (thread-trace) capture control, queue-event/timestamp infrastructure, GPU buffer management, and RGP dump generation.
- **Important symbols/config:** capture control (`radv_sqtt_start_capturing`, `radv_sqtt_stop_capturing`, `radv_begin_sqtt`, `radv_end_sqtt`), trace fetch/reset (`radv_get_sqtt_trace`, `radv_reset_sqtt_trace`), userdata markers, timestamp allocation/writes, queue registration.
- **Dependencies:** AC SQTT/RGP/PM4 layers (`ac_sqtt_*`, `ac_rgp_*`, `ac_pm4`), RADV CS/queue/command-pool helpers, SPM module, Vulkan sync and calibrated timestamp APIs.
- **Integration role:** Profiling backbone for RADV RGP captures; coordinates GPU state changes, optional SPM collection, data movement to staging buffers, and metadata records.
- **Risks:** Concurrency and lifetime complexity (mutexes, linked lists, command pools, BO growth); queue submission and wait-idle sequencing are correctness-critical; capture can fail when buffers are undersized.
- **Study notes:** Read in this order: init/finish -> begin/end SQTT command emission -> stop-capture dump path -> reset cleanup; then inspect timestamp and queue-event subsystems.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_sqtt.h`
- **Purpose:** Declarations for SQTT capture, marker emission, timestamp handling, and barrier/event annotation helpers.
- **Important symbols/config:** barrier metadata (`radv_barrier_data`, `rgp_barrier_reason`), userdata flags (`RADV_SQTT_USERDATA_*`), API for capture lifecycle, cmdbuf allocation helpers, and trace-description entrypoints (`radv_describe_*`).
- **Dependencies:** `radv_device.h`, forward declarations for command/draw/dispatch/pipeline types, RGP marker enums from included headers.
- **Integration role:** Interface consumed across command buffer and profiling instrumentation code.
- **Risks:** API breadth means callers must obey queue-family and marker sequencing assumptions.
- **Study notes:** Cross-reference `radv_emit_sqtt_userdata` semantics when investigating marker corruption/misalignment in traces.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_video.c`
- **Purpose:** Main Vulkan video implementation for RADV decode/encode session management, profile/capability reporting, format selection, memory binding, and decode command construction (H264/H265/AV1/VP9).
- **Important symbols/config:** session lifecycle (`radv_Create/DestroyVideoSessionKHR`, params create/update), capability/format queries (`radv_GetPhysicalDeviceVideoCapabilitiesKHR`, `...VideoFormatPropertiesKHR`), decode submission (`radv_CmdDecodeVideoKHR`), codec-specific parameter packing (`get_h264_param`, `get_h265_param`, `get_av1_param`, `get_vp9_param`), VCN helpers (`radv_vcn_write_memory`, SQ header/tail).
- **Dependencies:** Vulkan video common helpers (`vk_video_*`), AMD decode backend (`ac_vcn_dec`, `ac_video_dec`), RADV image/buffer/cs/memory subsystems, DRM UAPI (non-Windows).
- **Integration role:** Frontend translation layer from Vulkan video API structs to AMD firmware command payloads and resource surfaces; also governs advertised feature matrix and constraints.
- **Risks:** High spec-surface area with many codec/profile branches and `pNext` struct expectations; app workarounds noted for AV1 tile metadata; tier/DPB handling and slot bookkeeping are error-prone.
- **Study notes:** Start from `radv_CmdDecodeVideoKHR` and follow per-codec fillers; separately study capability/format query logic to understand why apps see specific format/usage combinations.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_video.h`
- **Purpose:** Public RADV video declarations and session state definitions shared across decode/encode implementation files.
- **Important symbols/config:** `struct radv_video_session`, bind-slot indices (`RADV_BIND_*`), encode constants, helper declarations for decoder/encoder probing, memory requirements, profile alignment, DPB sizing, and command helpers.
- **Dependencies:** Vulkan video base types, RADV event/device/image abstractions, AMD video decode headers.
- **Integration role:** Contract between common video entrypoints and codec-specific encode/decode support files.
- **Risks:** Bind-index constants must stay consistent with memory-requirement emission and bind handling logic.
- **Study notes:** Verify `RADV_BIND_*` usage end-to-end in `GetVideoSessionMemoryRequirementsKHR` and `BindVideoSessionMemoryKHR` when debugging session init failures.

