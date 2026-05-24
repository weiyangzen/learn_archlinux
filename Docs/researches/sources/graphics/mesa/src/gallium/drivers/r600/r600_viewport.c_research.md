# Research: sources/graphics/mesa/src/gallium/drivers/r600/r600_viewport.c

Source group: `group-021110-d025d859c04b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_texture.c`
- **Purpose:** Core texture lifecycle and transfer path for r600g: surface layout selection, BO allocation/import/export, metadata handling, CPU mapping via staging, and aux surface management (CMASK/FMASH/HTILE).
- **Important symbols/configuration:** `r600_choose_tiling`, `r600_init_surface`, `r600_texture_create_object`, `r600_texture_get_handle`, `r600_texture_transfer_map/unmap`; aux state helpers (`r600_texture_discard_cmask`, `r600_texture_allocate_{fmask,cmask,htile}`); sharing/memobj entry points (`r600_texture_from_handle`, `r600_texture_from_memobj`).
- **Dependencies:** Gallium `pipe_resource/transfer/blit`; winsys `surface_init`, BO metadata APIs, handle import/export; util format/box/range helpers; r600 context DMA/blit/depth-decompress callbacks.
- **Integration role:** Bridge between Gallium resource API and ASIC-specific layout/metadata rules; ensures external sharing correctness (handle params, explicit flush semantics) and dynamic path selection (SDMA vs 3D blit vs staging).
- **Risks:** Many hardware-specific constraints and fast-clear state transitions; shared-handle path can force in-place reallocation; depth/MSAA/CMASK combinations have strict fallback rules; incorrect dirty-mask or metadata handling can cause corruption or stale rendering.
- **Study notes:** Track the decision trees for map/copy/share separately; understand `dirty_level_mask` + CMASK elimination semantics first, then follow tiling/import/export flows.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_uvd.c`
- **Purpose:** r600-side glue for UVD decode and VCE encode entry points plus UVD-compatible video-buffer creation.
- **Important symbols/configuration:** `R600_UVD_ENABLE_TILING` (set `0`), `r600_video_buffer_create`, `r600_uvd_set_dtb`, `r600_uvd_create_decoder`, `r600_vce_get_buffer`.
- **Dependencies:** `vl_video_buffer_template` helpers, `rvid_join_surfaces`, UVD/VCE backends (`ruvd_create_decoder`, `rvce_create_encoder`), r600 texture internals.
- **Integration role:** Allocates planes, optionally forces linear layout, then normalizes/joins surfaces so UVD/VCE consume expected memory layout.
- **Risks:** Tiling disable knob and interlaced constraints can affect perf/layout assumptions; multi-plane join mutates offsets and shared BO usage.
- **Study notes:** Follow plane creation -> join -> address reset sequence; this explains why UVD target offsets are valid later.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600_viewport.c`
- **Purpose:** Viewport/scissor/window-rectangle state tracking and command emission, including guardband computation and ASIC workarounds.
- **Important symbols/configuration:** `GET_MAX_SCISSOR`, `GET_MAX_VIEWPORT_RANGE`; emit paths `r600_emit_scissors`, `r600_emit_viewports`, `r600_emit_depth_ranges`, `r600_emit_window_rectangles`; workaround hooks for Evergreen/Cayman.
- **Dependencies:** r600 atom dirty system, cmdbuf emit helpers, TGSI shader info (`writes_viewport_index`, window-space position), util viewport z-range helper.
- **Integration role:** Converts API viewport/scissor state into register programming with correct unioning/clipping when shaders write viewport index.
- **Risks:** Edge-case workarounds (1x1 Cayman, zero-sized scissors) are fragile; guardband math depends on viewport/scissor reconstruction and clip discard distance.
- **Study notes:** Read in order: state setters -> emit-one helpers -> multi-viewport emit loops -> shader-info-triggered re-emission.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r600d_common.h`
- **Purpose:** Shared packet/register/event bitfield macros for PM4 command construction across r600-family paths.
- **Important symbols/configuration:** `PKT3(...)`, packet opcodes (`PKT3_EVENT_WRITE`, `PKT3_WAIT_REG_MEM`, etc.), event types, predication flags, color swap constants, fast-clear bits (`EG_S_028C70_FAST_CLEAR`, `SI_S_028C70_FAST_CLEAR`).
- **Dependencies:** Consumed by command emit code in draw/query/sync/texture paths.
- **Integration role:** Single source of truth for low-level encoding constants; keeps emit code readable and consistent.
- **Risks:** Macro misuse can silently generate invalid packets; cross-generation opcode assumptions are easy to get wrong.
- **Study notes:** Useful to cross-reference when decoding command streams or reviewing register programming in driver emit code.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r700_asm.c`
- **Purpose:** Assembler/disassembler helpers for R700 shader bytecode words (CF/ALU/MEM fetch instructions).
- **Important symbols/configuration:** `r700_bytecode_cf_vtx_build`, `r700_bytecode_alu_build`, `r700_bytecode_alu_read`, `r700_bytecode_fetch_mem_build`.
- **Dependencies:** ISA mapping helpers (`r600_isa_*`), bitfield macros from `r700_sq.h`.
- **Integration role:** Converts internal bytecode IR structs to packed dwords submitted to SQ, and reads packed ALU words back for analysis/debug.
- **Risks:** OP2/OP3 encoding split and predicate/execute-mask bits are error-prone; wrong opcode-class mapping can produce invalid shaders.
- **Study notes:** Keep a side-by-side map of struct fields to `S_/G_` macros; that’s the fastest way to audit encoding correctness.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/r700_sq.h`
- **Purpose:** Large register/bitfield macro table for R700 shader queue instruction words (CF/ALU/VTX/TEX/MEM).
- **Important symbols/configuration:** `S_/G_/C_` macros for every field, plus opcode enums for OP2/OP3 ALU instructions.
- **Dependencies:** Used heavily by assembler and command emission code.
- **Integration role:** Encodes/decodes instruction dwords without handwritten shifts/masks in logic code.
- **Risks:** Pure macro headers are difficult to validate; duplicated or misaligned constants can propagate subtle compiler/runtime faults.
- **Study notes:** Treat as reference data; practical understanding comes from tracing specific instruction builders in `r700_asm.c`.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/radeon_uvd.c`
- **Purpose:** UVD decode engine implementation: session lifecycle, message construction, bitstream handling, DPB sizing, and command submission.
- **Important symbols/configuration:** `struct ruvd_decoder`; ring of `NUM_BUFFERS` message/feedback/bitstream buffers; codec message builders (`get_h264_msg`, `get_vc1_msg`, `get_mpeg2_msg`); `ruvd_begin_frame/decode_bitstream/end_frame`; `calc_dpb_size`.
- **Dependencies:** winsys CS/BO APIs, Gallium video descriptors, `radeon_uvd.h` protocol structs, `radeon_video` buffer utilities.
- **Integration role:** Converts Gallium decode calls into UVD firmware protocol + buffer bindings and submits command stream on UVD IP.
- **Risks:** Many size/alignment/protocol assumptions; JPEG path manually builds headers; legacy vs VM addressing modes differ in command programming.
- **Study notes:** Read flow as state machine: create -> begin -> append bitstream -> end (emit commands) -> destroy. Validate buffer map/unmap ownership carefully.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/radeon_uvd.h`
- **Purpose:** UVD protocol contract: packet/register macros, command/message enums, and packed decode message payload structs.
- **Important symbols/configuration:** `RUVD_PKT0/PKT2`, `RUVD_CMD_*`, `RUVD_MSG_*`, codec IDs, tile/array/tile-config macros, `struct ruvd_msg` and codec sub-structs.
- **Dependencies:** Consumed by UVD implementation and r600 integration glue.
- **Integration role:** Defines exact ABI between userspace driver command builder and UVD firmware expectations.
- **Risks:** Layout changes are ABI-breaking; reserved fields and profile-specific payload expectations must match firmware generation.
- **Study notes:** Use as authoritative field map when debugging decode message contents.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/radeon_vce.c`
- **Purpose:** VCE encoder core plumbing: CPB management, session/config/encode packet sequencing, feedback handling, and encoder object lifecycle.
- **Important symbols/configuration:** firmware version constants; CPB helpers (`reset_cpb`, `sort_cpb`, `get_cpb_num`, slot accessors, `rvce_frame_offset`); encoder callbacks (`begin_frame`, `encode_bitstream`, `end_frame`, `get_feedback`); `rvce_add_buffer`.
- **Dependencies:** winsys CS/BO APIs, Gallium H.264 encode descriptors, VCE protocol/version init functions from other source units, `radeon_video` buffer utils.
- **Integration role:** Translates Gallium encode API into VCE command stream and maintains reference-picture bookkeeping.
- **Risks:** Version-dependent callback wiring is external and critical; CPB ordering errors break inter prediction; notable control-flow anomaly shown: `rvce_create_encoder` has `goto error;` before success return in this snippet, implying unconditional failure if unchanged.
- **Study notes:** Verify complete file/history for missing version-init block around the apparent `goto error`; then inspect task/bitstream index handling under dual-instance modes.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/radeon_vce.h`
- **Purpose:** VCE interface/ABI header: packet emit macros, encoder state structs, and versioned function declarations.
- **Important symbols/configuration:** `RVCE_BEGIN/END`, `RVCE_READ/WRITE`; `struct rvce_encoder`; packed config sub-structs (`rvce_rate_control`, `rvce_pic_control`, `rvce_enc_operation`, etc.); CPB slot struct and helpers.
- **Dependencies:** Used by VCE implementation and version-specific packet builders.
- **Integration role:** Shared schema for building command payloads and maintaining encoder runtime state across firmware generations.
- **Risks:** Large mutable state object with many firmware-facing fields; mismatched initialization between versions can cause non-obvious encode failures.
- **Study notes:** Start from `rvce_encoder` function-pointer table and track which version init populates which callbacks.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/radeon_video.c`
- **Purpose:** Common video utility layer for r600: stream handles, buffer helpers, multi-plane surface joining, and capability/format reporting.
- **Important symbols/configuration:** `rvid_alloc_stream_handle`, `rvid_{create,destroy,resize,clear}_buffer`, `rvid_join_surfaces`, `rvid_get_video_param`, `rvid_is_format_supported`.
- **Dependencies:** r600 resource helpers, winsys map/unmap/create APIs, VL video helpers, VCE firmware support check.
- **Integration role:** Shared infrastructure used by both UVD decode and VCE encode modules.
- **Risks:** `rvid_join_surfaces` rewrites surface offsets/tiling and replaces BO references across planes; incorrect alignment/tiling selection can corrupt decode targets.
- **Study notes:** Useful first stop for understanding why video paths often use `PIPE_BIND_SHARED` and non-suballocated buffers.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r600/radeon_video.h`
- **Purpose:** Public header for shared radeon video utilities and buffer wrapper type.
- **Important symbols/configuration:** `struct rvid_buffer`, `RVID_ERR` macro, declarations for stream-handle, buffer lifecycle, surface join, capability and format queries.
- **Dependencies:** Included by UVD/VCE modules and other video path code.
- **Integration role:** Thin contract layer exposing reusable video plumbing functions.
- **Risks:** `RVID_ERR` prints directly to `stderr`; error visibility is good for debugging but noisy in production logs.
- **Study notes:** Pair with `radeon_video.c` for behavior details; header alone is intentionally minimal.

