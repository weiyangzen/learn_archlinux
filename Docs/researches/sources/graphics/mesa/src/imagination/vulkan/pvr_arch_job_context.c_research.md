# Research: sources/graphics/mesa/src/imagination/vulkan/pvr_arch_job_context.c

Source group: `group-021442-b3f2cb7a2a88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_job_compute.c`

- **Purpose:** Builds compute job firmware streams/flags and submits compute work to winsys (`compute_submit`) with optional debug dump of control stream.
- **Important symbols/configuration:** `pvr_submit_info_stream_init()`, `pvr_submit_info_ext_stream_init()`, `pvr_submit_info_flags_init()`, `pvr_compute_job_ws_submit_info_init()`, `pvr_arch_compute_job_submit()`. Key packed regs: `CR_CDM_CTRL_STREAM_BASE`, `CR_CDM_CONTEXT_STATE_BASE`, `CR_CDM_CONTEXT_PDS1`, `CR_COMPUTE_CLUSTER`, `CR_TPU_*`, `KMD_STREAM_HDR/EXTHDR`.
- **Dependencies:** Device/runtime feature gates (`PVR_HAS_FEATURE`, `PVR_HAS_QUIRK`), context-switch BOs from compute context setup, control stream address from sub-command, border color table BO, winsys ops vtable.
- **Integration role:** Final per-dispatch bridge from Vulkan command recording data (`pvr_sub_cmd_compute`) to firmware-consumable submit packet; aligns HW state with context programs prepared in context code.
- **Risks/limitations:** Multiple `pvr_finishme()` paths (`core_count > 1` multicore handling, execute_count emission), atomic-op phantom masking logic is feature-dependent and easy to regress, strict stream length/layout assumptions guarded mostly by asserts.
- **Study notes:** Compare with render stream builders for shared patterns (main header + extension header + feature-conditional words). Verify how `uses_atomic_ops`, `uses_barrier`, and `num_shared_regs` are populated upstream.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_job_context.c`

- **Purpose:** Creates/destroys render/compute/transfer contexts and all context-switch assets (BOs, PDS/USC programs, static state blobs) needed by firmware.
- **Important symbols/configuration:** Context entry points: `pvr_arch_render_ctx_create/destroy`, `pvr_arch_compute_ctx_create/destroy`, `pvr_arch_transfer_ctx_create/destroy`. Program setup: `pvr_ctx_sr_programs_setup()`, `pvr_pds_*_ctx_sr_program_create_and_upload()`, `pvr_pds_sr_fence_terminate_program_create_and_upload()`, PT helpers, transfer EOT shader init. Constants: `PVR_VDM_CALLSTACK_MAX_DEPTH`, `ROGUE_PDS_TASK_PROGRAM_SIZE`.
- **Dependencies:** PDS/USC generators and precompiled USC library (`pco_usclib_common`), BO allocator/suballocator, device heaps, winsys context create/destroy ops, hardware feature/quirk checks, transfer fragment-store support.
- **Integration role:** Central lifecycle layer that prepares reusable low-level state referenced later by job submission streams (`compute_state_bo`, VDM/TA state BOs, uploaded PDS/USC programs, static register words in winsys create info).
- **Risks/limitations:** Several unimplemented quirks (`brn51764`, `brn58839`, `brn62269`) and multicore/shared-reg TODOs; duplicated “render vs compute SR program” logic can drift; fixed temporary staging size (`ROGUE_PDS_TASK_PROGRAM_SIZE`) relies on assertions not dynamic bounds.
- **Study notes:** Track cleanup/error-unwind labels carefully (good pattern for resource ownership). Cross-read with `pvr_arch_job_compute.c` and `pvr_arch_job_render.c` to see where `ctx_switch` fields are consumed at submit time.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_job_render.c`

- **Purpose:** Implements render-target dataset allocation/sizing and render job submission stream construction for geometry + fragment (+ partial render variant).
- **Important symbols/configuration:** Dataset path: `pvr_arch_rt_mtile_info_init()`, `pvr_arch_render_target_dataset_create()`, helpers for vheap/rtc/tpc/mlist/region headers. Submit path: `pvr_geom_state_stream_init/ext`, `pvr_frag_state_stream_init/ext`, `pvr_render_job_ws_submit_info_init()`, `pvr_arch_render_job_submit()`. Key flags/features: ISP/ZLS setup, multicore quirks (`72168`, `72463`), atomic phantom masking, BRN49927 extension stream patch.
- **Dependencies:** HWdefs/util sizing helpers (`rogue_get_*`), free-list subsystem, border color table, query pool buffer, job view state and prepacked PBE/PDS background words, winsys `render_submit` and render-target dataset creation.
- **Integration role:** Converts high-level render-job state into exact firmware register stream layout and manages RT dataset backing allocations used across geometry/fragment phases and pipelined RT data slots.
- **Risks/limitations:** Heavy manual stream offset accounting (`pvr_frag_km_stream_*_offset`) is brittle; multiple `pvr_finishme()` multicore TODOs; many feature/quirk branches increase combinatorial test surface; PR state is cloned via “massive copy”, so layout changes must keep offset helpers in sync.
- **Study notes:** Focus on invariants enforced by asserts around offsets and struct sizes; these are critical for correctness. Follow `rt_dataset->need_frag`/`rt_data_idx` transitions to understand geometry-fragment overlap behavior.

