# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_bitstream.c

Source group: `group-021131-40de162dd3fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_bitstream.c`

- **Purpose**: Core bitstream writer for encoder headers and syntax elements across H.264, HEVC, and AV1.
- **Important symbols/config**:
  - Low-level packing: `radeon_bs_code_fixed_bits`, `radeon_bs_flush_headers`, `radeon_bs_byte_align`.
  - Entropy helpers: `radeon_bs_code_ue`, `radeon_bs_code_se`, `radeon_bs_code_uvlc`, `radeon_bs_code_ns`.
  - Codec emitters: `radeon_bs_h264_sps/pps`, `radeon_bs_hevc_vps/sps/pps`, `radeon_bs_av1_seq`.
  - Emulation-prevention logic guarded by `emulation_prevention`.
- **Dependencies**: `pipe/p_video_state.h` codec param structs, `radeon_cmdbuf` for direct CS emission mode.
- **Integration role**: Shared header-generation backend used by VCE/UVD/VCN encode paths.
- **Risks**:
  - AV1 OBU size write path uses single-byte LEB128 in `radeon_bs_av1_seq`; assumes small payload.
  - Many spec fields are hardcoded/reserved defaults; capability mismatches can appear on new FW.
- **Study notes**: Read with the codec spec tables open (SPS/PPS/VUI/HRD field order) to validate each emitted bitfield.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_bitstream.h`

- **Purpose**: Public interface/state for bitstream generation.
- **Important symbols/config**:
  - `struct radeon_bitstream` tracks packing state (`shifter`, `bits_in_shifter`, `bits_output`) and output mode (`buf` vs `cs`).
  - AV1 control constants: `AV1_SELECT_SCREEN_CONTENT_TOOLS`, `AV1_SELECT_INTEGER_MV`.
  - Declares all generic coding helpers + codec-specific header writers.
- **Dependencies**: Gallium video param types and winsys command buffer types.
- **Integration role**: Contract layer consumed by all encoder backends that need software-built headers.
- **Risks**: Dual-output abstraction (`buf`/`cs`) requires careful reset/flush ordering by callers.
- **Study notes**: Treat this as the map of reusable primitives; implementation details are in `radeon_bitstream.c`.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_uvd_enc.c`

- **Purpose**: HEVC encode driver path for UVD ENC firmware packet protocol.
- **Important symbols/config**:
  - IB packet builders: `RADEON_ENC_BEGIN/CS/END`, `radeon_uvd_enc_add_buffer`.
  - Session/task lifecycle: `begin`, `encode`, `destroy`.
  - Header injection: `radeon_uvd_enc_encode_headers` + `radeon_uvd_enc_write_{vps,sps,pps}` using bitstream helpers.
  - Per-frame config: slice control, RC init/per-pic, deblocking, context/bitstream/feedback buffers.
- **Dependencies**: `radeon_bitstream`, winsys CS/buffer APIs, Gallium HEVC picture descriptors, `si_resource` allocation.
- **Integration role**: Implements `pipe_video_codec` callbacks for UVD-based HEVC encoding.
- **Risks**:
  - Many firmware assumptions (fixed command IDs, struct packing, task-size bookkeeping).
  - Dynamic DPB resize and staged header writes are error-prone if offsets drift.
- **Study notes**: Follow call chain from `begin_frame` → `encode_bitstream` → `end_frame`; that reveals control/data flow cleanly.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_uvd_enc.h`

- **Purpose**: UVD ENC protocol constants, packet payload structs, encoder object layout.
- **Important symbols/config**:
  - Command IDs: `RENC_UVD_IB_PARAM_*`, `RENC_UVD_IB_OP_*`.
  - Encoded packet structs (`ruvd_enc_*`) that mirror firmware ABI.
  - Runtime state: `struct radeon_uvd_encoder`, per-picture aggregate `struct radeon_uvd_enc_pic`.
- **Dependencies**: `si_video.h` types, winsys/buffer structs, Gallium codec interfaces.
- **Integration role**: ABI definition layer used by `radeon_uvd_enc.c`.
- **Risks**: ABI drift risk if firmware updates without synchronized struct/enum updates.
- **Study notes**: Cross-check each `RADEON_ENC_BEGIN(RENC_UVD_IB_PARAM_...)` writer against the corresponding struct here.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vce.c`

- **Purpose**: Legacy VCE (H.264) encode backend with firmware command stream construction.
- **Important symbols/config**:
  - Lifecycle/config blocks: `session`, `create`, `config`, `encode`, `destroy`.
  - Param translators: `get_rate_control_param`, `get_motion_estimation_param`, `get_pic_control_param`.
  - Header path: `si_vce_encode_headers` + `write_sps/pps` via `radeon_bitstream`.
  - Relocation handling: `si_vce_add_buffer` supports VM and non-VM paths.
- **Dependencies**: Gallium H.264 descriptors, winsys CS/fence, `si_video` resource utilities.
- **Integration role**: Provides `pipe_video_codec` implementation for VCE hardware generations.
- **Risks**:
  - Extensive FW-version branches (`fw_version >= 50/52`) increase compatibility complexity.
  - Alignment/copy fallback for non-16-aligned input adds extra failure paths.
- **Study notes**: Compare with UVD/VCN paths to separate common encoder concepts from VCE-specific packet ABI.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vce.h`

- **Purpose**: VCE constants, packet macros, state structs, and public backend hooks.
- **Important symbols/config**:
  - Command helpers: `RVCE_BEGIN/CS/END`, relocation macros.
  - Large struct model (`rvce_h264_enc_pic`) mirroring firmware command payload fields.
  - Buffer and encoder state tracking in `struct rvce_encoder`.
- **Dependencies**: `si_pipe.h`, `pipe/p_video_codec.h`.
- **Integration role**: Defines ABI/data contract for `radeon_vce.c`.
- **Risks**:
  - `RVCE_MAX_BITSTREAM_OUTPUT_ROW_SIZE` uses `2.5` expression; implicit type conversion deserves caution.
  - Tight coupling to command word ordering means struct edits are high-risk.
- **Study notes**: Use as glossary for opaque fields seen in `encode()` packet emission.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn.c`

- **Purpose**: Minimal helper for unified VCN queue IB framing.
- **Important symbols/config**:
  - `rvcn_sq_header`: emits engine info and reserves package-size location.
  - `rvcn_sq_tail`: backfills package size in bytes.
- **Dependencies**: `radeon_cmdbuf`, `ac_vcn.h` constants (`RADEON_VCN_ENGINE_*`).
- **Integration role**: Shared utility used by VCN encode/decode command builders.
- **Risks**: Caller must pair header/tail correctly; otherwise IB size remains invalid.
- **Study notes**: Small but foundational for command integrity on unified queue firmware paths.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn.h`

- **Purpose**: Header for VCN SQ helper API.
- **Important symbols/config**: Declares `rvcn_sq_header`/`rvcn_sq_tail`, includes `ac_vcn.h` types.
- **Dependencies**: `ac_vcn.h`, forward-declared `radeon_cmdbuf`.
- **Integration role**: Lightweight interface between VCN common helpers and backend command emitters.
- **Risks**: Very low; correctness is mostly in caller sequencing.
- **Study notes**: Read with `radeon_vcn.c`; it is intentionally thin.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn_enc.c`

- **Purpose**: Main modern VCN encoder backend (H.264/HEVC/AV1) for `pipe_video_codec`.
- **Important symbols/config**:
  - Per-codec param marshaling: `radeon_vcn_enc_{h264,hevc,av1}_get_param`.
  - Shared policy: quality/RC/ROI/intra-refresh/input-output format helpers.
  - Buffer orchestration: DPB/meta/CDF/ROI setup (`setup_dpb`, `setup_cdf`, `generate_roi_map`).
  - Header staging: `radeon_vcn_enc_encode_headers` delegates to codec-specific emitters.
- **Dependencies**: Winsys CS/buffers, Gallium codec descriptors, `ac_vcn` capabilities, `radeon_bitstream` via header writer helpers.
- **Integration role**: Central encode pipeline for VCN generations, with heavy IP-version branching.
- **Risks**:
  - Complex version/capability matrix (VCN1.x→5.x, tiered DPB) risks subtle regressions.
  - ROI mapping is intricate; notable suspicious bound usage in ROI dimension mapping (`height` path uses width bound).
  - Many conditional defaults/workarounds tied to firmware quirks.
- **Study notes**: Best studied in layers: (1) per-frame param translation, (2) resource layout, (3) command emission hooks initialized by `radeon_enc_*_init`.



