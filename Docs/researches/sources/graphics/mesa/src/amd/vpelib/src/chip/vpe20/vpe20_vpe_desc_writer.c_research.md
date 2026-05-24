# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_vpe_desc_writer.c

Source group: `group-020755-d13b50d573f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_resource.c`

**Purpose**
- Central VPE2.0 resource/pipe orchestration unit: declares hardware capabilities, instantiates block objects (CDC FE/BE, DPP, MPC, OPP), performs segmentation/scaler setup, builds command graph (`vpe_cmd_info`), and programs frontend/backend registers per command/segment.
- Acts as the chip-specific implementation bound into generic `resource` function pointers via `vpe20_construct_resource()`.

**Important symbols / configuration**
- `static struct vpe_caps caps`: authoritative feature table for VPE2.0 (pipe counts, format support, LUT/shaper constraints, scaling limits, alpha/blending support, DCC input/output support, FROD/histogram flags).
- Register tables/masks/shifts: `cdc_fe_regs`, `cdc_be_regs`, `dpp_regs`, `opp_regs`, `mpc_regs` + corresponding `*_mask`/`*_shift`.
- Command population path:
  - `vpe20_calculate_segments()` -> `segment_stream()` -> `vpe20_populate_cmd_info()`
  - mode-specific fillers: `vpe20_fill_performance_mode_cmd_info`, `vpe20_fill_non_performance_mode_cmd_info`, `vpe20_fill_blending_cmd_info`, `vpe20_fill_alpha_through_luma_cmd_info`
- Programming path:
  - FE: `vpe20_program_frontend()`, stream-op cache helper `vpe20_create_stream_ops_config()`
  - BE: `vpe20_program_backend()`
  - LUT fast-load: `vpe20_program_3dlut_fl()`
- Segmentation/scaler helpers:
  - `init_scaler_data`, `vpe20_set_num_segments`, `vpe20_update_opp_adjust_and_boundary`, `vpe20_update_recout_dst_viewport`, `vpe20_update_src_viewport`
  - packed 4:2:2 special handling: `adjust_packed_422_scaler_params()`
- Format/color checks and mappings:
  - `vpe20_check_input_format`, `vpe20_check_output_format`, `vpe20_check_output_color_space`
  - HW format encode: `vpe20_get_hw_surface_format()`
  - gamma/bg conversion: `vpe20_update_blnd_gamma`, `vpe20_update_output_gamma`, `vpe20_bg_color_convert`, `vpe20_check_bg_color_support`

**Dependencies**
- Tight coupling to SPL scaler library (`SPL_NAMESPACE(...)`, `spl_calculate_scaler_params`, tap/line-buffer callbacks).
- Uses shared vpe10 logic where reused (`vpe10_construct_vpec`, `vpe10_calculate_shaper`, `vpe10_check_alpha_fill_support`, etc.).
- Heavy dependency on block vtables (`cdc_fe/be`, `dpp`, `mpc`, `opp`) and config writer callbacks (`vpe_frontend_config_callback`, `vpe_backend_config_callback`).
- Uses utility/color/math helpers (`vpe_color_*`, fixed-point helpers, FP16/custom-float conversion, scan-direction utilities).

**Integration role**
- This file is effectively the VPE2.0 “execution planner + hardware dispatcher” between high-level build params and low-level register/config descriptors.
- It decides:
  - how streams are segmented and blended,
  - which commands are emitted and in what order,
  - what gets programmed once per stream vs per segment,
  - how backend output/boundary/FROD/background behavior is applied.
- Exposes capability and check-function hooks consumed by upper build/validation layers (`vpe20_get_capability`, `vpe20_setup_check_funcs`).

**Risks / fragility**
- High branch complexity across modes (performance, blending, alpha-through-luma, MPS, FROD, visual confirm) increases regression risk when changing sequencing.
- Boundary/subsampling adjustments (`opp_recout_adjust`, `FMT_SUBSAMPLING_BOUNDARY_*`) are subtle; mismatch can cause seam artifacts or off-by-one viewport errors.
- Multiple assumptions enforced mostly with `VPE_ASSERT`; release builds may not protect from all invalid runtime state.
- Hardcoded limits/sizes (`VPE20_GENERAL_EMB_USAGE_*`, LUT constants, line-buffer constants) can drift from hardware/firmware realities if not updated together.
- `vpe20_get_bufs_req()` accumulates `emb_req` per loop iteration into `req->emb_buf_size`; auditing this accumulation behavior is important for avoiding over/under allocation in edge command mixes.

**Study notes**
- Best read order for understanding flow:
  1. `vpe20_construct_resource()`
  2. `vpe20_calculate_segments()` + `segment_stream()`
  3. `vpe20_populate_cmd_info()` and all `fill_*_cmd_info`
  4. `vpe20_program_frontend()` / `vpe20_program_backend()`
  5. format/color helpers and capability table.
- Track `cmd_info` lifecycle end-to-end (creation -> vector push -> FE/BE programming) to understand per-command semantics.
- Pay special attention to conditions that force single-pipe operation: FROD, 3DLUT resource count, blend/topology constraints.

---

## `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/vpe20_vpe_desc_writer.c`

**Purpose**
- VPE2.0-specific descriptor writer for command buffer emission: initializes command header, appends plane descriptor address, appends config descriptor addresses.
- Provides function bindings in `vpe20_construct_vpe_desc_writer()`; reuses `vpe10_vpe_desc_writer_complete` for finalization.

**Important symbols / configuration**
- `vpe20_vpe_desc_writer_init()`:
  - Initializes writer state and writes first dword `VPE_DESC_CMD_HEADER(cd)`.
- `vpe20_vpe_desc_writer_add_plane_desc()`:
  - Writes low/high address dwords, enforces 64-byte alignment (`!(addr & 0x3f)`), tracks `plane_desc_added`.
- `vpe20_vpe_desc_writer_add_config_desc()`:
  - Writes low/high dwords for config descriptor address; packs `reuse` bit and `tmz` into low dword; increments `num_config_desc`.
- Buffer management is manual pointer arithmetic (`cpu_va/gpu_va/size` decrements), with overflow signaling via `writer->status`.

**Dependencies**
- Macros and helpers from `vpe20_command.h`, `reg_helper.h`, `common.h` (`ADDR_LO/ADDR_HI`, header encoding).
- Structural contract with generic descriptor writer (`struct vpe_desc_writer`) and inherited vpe10 completion logic.

**Integration role**
- Sits at the final command packaging boundary: converts already-prepared plane/config descriptor GPU addresses into hardware-consumable command stream layout.
- `tmz` and `reuse` bits are critical integration metadata for secure memory and descriptor reusability semantics.

**Risks / fragility**
- Strict alignment assumptions guarded by asserts; invalid address alignment could fail hard in debug or misprogram in non-assert contexts.
- No recovery once `writer->status` becomes overflow; callers must check status/size budgeting beforehand.
- Plane descriptor is assumed singular (`plane_desc_added`); misuse/order errors upstream can silently block correct command assembly after first violation.
- Reuse/TMZ bit packing is low-level and easy to break with field-definition drift.

**Study notes**
- Pair this file with descriptor consumer definitions in `vpe20_command.h` and vpe10 writer `complete` implementation to verify exact DW layout.
- For debugging buffer issues, trace `writer->buf->size` evolution across init/add-plane/add-config/complete and compare against `vpe20_get_bufs_req()` estimations.

