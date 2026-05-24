# Research: sources/graphics/mesa/src/amd/common/ac_vcn_vp9_default.h

Source group: `group-020703-58342f119162`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/ac_vcn_dec.c`

**Purpose**
- Core AMD VCN decode command builder/initializer for multiple codecs (AVC/HEVC/VP9/AV1/MPEG2/VC1) plus JPEG decode path.
- Translates Mesa decode session/frame parameters into firmware message buffers and ring/IB command packets.
- Handles session sizing, DPB sizing/alignment, per-generation register programming, and protected-content (DRM/CENC) setup.

**Important symbols/configuration**
- Decoder state: `struct ac_vcn_decoder`, transient command state: `struct cmd_buffer`.
- Session/embedded sizing: `get_session_size`, `get_embedded_size`, codec-specific context size helpers.
- Codec message builders: `build_avc_msg`, `build_hevc_msg`, `build_vp9_msg`, `build_av1_msg`, `build_mpeg2_msg`, `build_vc1_msg`.
- AV1 probability + film grain init: `ac_vcn_av1_init_probs`, `ac_vcn_av1_init_film_grain_buffer`.
- Command emission paths:
  - Legacy decode IP: register writes via `RDECODE_PKT0`.
  - Unified IP: IB package with `rvcn_decode_buffer_t`, `sq_header/sq_tail`.
- Protected content structs and handling:
  - `DECRYPT_PARAMETERS` (legacy),
  - `amd_secure_buffer_format` + keyblob/subsample conversion (CENC).

**Dependencies**
- Internal Mesa AMD headers: `ac_vcn.h`, `ac_vcn_dec.h`, `ac_uvd_dec.h`, `ac_cmdbuf.h`.
- Default probability tables from `ac_vcn_av1_default.h` and `ac_vcn_vp9_default.h`.
- Surface/address metadata via addrlib types (`addrtypes.h`), gfx swizzle/pitch fields.
- Utility macros/functions: `align`, `CLAMP`, `ROUND_POWER_OF_TWO`, `MAX2`, etc.

**Integration role**
- Main bridge between frontend codec parameter structs (`ac_video_dec_*`) and VCN firmware packet/message ABI (`rvcn_dec_message_*`).
- Selected by `ac_vcn_create_video_decoder` / `ac_vcn_create_jpeg_decoder`, which set function pointers in `ac_video_dec`.
- Encodes hardware-generation behavior (VCN1→VCN5 register sets, tier capabilities, AV1 version selection, JPEG engine variants).

**Risks / fragile areas**
- Heavy generation/version branching (`VCN_*`, tier-specific DPB modes) increases regression risk on new ASICs.
- Many fixed-size message/table copies and offsets; correctness depends on strict struct/layout ABI matching.
- Several failure paths return `1` with little context (`codec_size == 0`, unmapped tier2 refs), making debugging harder.
- Protected-content path uses subsample accumulation/assertions; malformed inputs can trip assertions.
- Hardcoded AV1/VP9 context sizing constants are sensitive to firmware expectations.

**Study notes**
- Trace `vcn_build_decode_cmd` end-to-end first; it is the control hub.
- Then study per-codec `build_*_msg` mapping to understand bitfield semantics.
- For AV1, separately study:
  - probability table init,
  - film grain buffer generation/layout differences by `RDECODE_AV1_VER_*`.
- Compare unified vs legacy send path (`send_cmd`) to understand why buffer flags and IB packages differ.

---

## `sources/graphics/mesa/src/amd/common/ac_vcn_dec.h`

**Purpose**
- Shared decode/JPEG firmware ABI header for AMD common code (Gallium + Vulkan): packet macros, command IDs, message IDs, flags, register constants, and message struct layouts.

**Important symbols/configuration**
- Packet constructors/macros: `RDECODE_PKT0`, `RDECODE_PKTJ`.
- Buffer command IDs/flags: `RDECODE_CMD_*`, `RDECODE_CMDBUF_FLAGS_*`.
- Decode message IDs/types and per-codec profile/flag enums.
- Decode flag masks: dynamic DPB, PAL, low-latency, unified DT.
- DRM control/command bit shifts/masks.
- AV1/VP9 frame-header bit mask definitions.
- ABI structs:
  - `rvcn_decode_buffer_t`,
  - `rvcn_dec_message_*` families,
  - dynamic DPB structs (`_t`, `_t2`),
  - AV1 film grain/segment/probability auxiliary structs,
  - feedback/profiling structs.
- Public API declarations:
  - `ac_vcn_dec_dpb_size`,
  - `ac_vcn_dec_dpb_alignment`,
  - decoder constructors.

**Dependencies**
- Depends on `ac_video_dec.h` and AMD family/version definitions.
- Consumed directly by `ac_vcn_dec.c` and other VCN users expecting exact wire layout.

**Integration role**
- Acts as the canonical host<->firmware interface contract for decode/JPEG command submission.
- Centralizes ASIC register offsets and protocol constants that decode implementation uses.

**Risks / fragile areas**
- Struct packing/layout drift would break firmware ABI; changes require strict compatibility validation.
- Large macro surface encourages accidental mismatch between mask/shift and caller usage.
- Register constants are generation-specific; incorrect pairing can break decode/JPEG engine control.

**Study notes**
- Read this alongside `ac_vcn_dec.c`; map each emitted field to its struct definition here.
- Validate assumptions around array bounds (e.g., fixed ref lists, tile arrays) when extending codecs.

---

## `sources/graphics/mesa/src/amd/common/ac_vcn_enc.c`

**Purpose**
- Small encode-side capability/config helper:
  - initializes firmware IB parameter IDs in `rvcn_enc_cmd_t` per VCN generation,
  - reports variable slice mode support based on IP/firmware revisions.

**Important symbols/configuration**
- Parameter ID sets:
  - baseline `RENCODE_IB_PARAM_*`,
  - v2 overrides,
  - v4 AV1/stat/slice-info additions,
  - v5 metadata/context override and AV1/HEVC updates.
- `ac_vcn_enc_init_cmds(rvcn_enc_cmd_t *cmd, enum vcn_version version)`.
- `ac_vcn_enc_variable_slice_mode_supported(const struct radeon_info *info, bool preencode)` with generation+minor/fw revision thresholds.

**Dependencies**
- `ac_vcn_enc.h` for command struct/definitions.
- `ac_gpu_info.h` for firmware/IP version fields in `radeon_info`.

**Integration role**
- Provides canonical per-generation command opcode mapping to higher-level encode command builders.
- Encodes firmware gating policy for variable slice mode feature exposure.

**Risks / fragile areas**
- Hardcoded firmware revision thresholds can become stale when new firmware branches appear.
- Missing initialization for newly added IB params would cause subtle command stream failures.

**Study notes**
- Treat this as version-policy glue; real encode payload layout is in `ac_vcn_enc.h` and callers.
- When adding new VCN generation support, update both ID remap and feature gate logic together.

---

## `sources/graphics/mesa/src/amd/common/ac_vcn_enc.h`

**Purpose**
- Encode-side firmware ABI definitions: operation codes, command package IDs, enums, limits, and all encode package structs for H.264/HEVC/AV1 workflows.

**Important symbols/configuration**
- Operation IDs: `RENCODE_IB_OP_*` (initialize/session control/encode presets).
- Standards/modes: codec standard IDs, preencode modes, preset modes, RC methods, slice control modes.
- AV1-specific instruction and tile/metadata constants (`RENCODE_V4_*`, `RENCODE_V5_*`, OBU/metadata types).
- Context/layout limits:
  - reconstructed picture counts,
  - AV1 tile limits,
  - metadata/QP map limits.
- Main payload structs:
  - session/task/init/layer/RC/quality,
  - per-codec slice/spec/params/deblocking,
  - context buffer + reconstructed picture descriptors,
  - bitstream/feedback/stats/QP map/input-output color format,
  - command ID container `rvcn_enc_cmd_t`.
- API declarations for `ac_vcn_enc_init_cmds` and variable-slice support query.

**Dependencies**
- Uses `amd_family.h` (VCN version enums) and standard integer types.
- Consumed by encode implementation code across AMD backends.

**Integration role**
- Primary encode command ABI contract; callers populate these structs and emit packages using IDs from `rvcn_enc_cmd_t`.

**Risks / fragile areas**
- ABI sensitivity similar to decode: field/order changes can break firmware interoperability.
- Mixed generation semantics inside shared structs (legacy vs vcn5 fields) require careful caller discipline.

**Study notes**
- Group fields mentally by package type rather than file order; easier to map to command stream construction.
- Track comments indicating vcn1-vcn4 vs vcn5-only behavior; many unions/overloaded fields depend on that.

---

## `sources/graphics/mesa/src/amd/common/ac_vcn_vp9_default.h`

**Purpose**
- Static VP9 default probability tables used to initialize decoder probability context/state.

**Important symbols/configuration**
- Large default arrays for coefficient probabilities by transform size:
  - `default_coef_probs_4x4/8x8/16x16/32x32`.
- Additional VP9 defaults:
  - intra/inter mode probs,
  - segmentation/partition/tx probs,
  - motion vector context defaults (`default_nmv_*`).
- Header-only constants; no functions.

**Dependencies**
- Consumed by `ac_vcn_dec.c` (`ac_vcn_vp9_fill_probs_table`).

**Integration role**
- Supplies deterministic initial entropy/probability state expected by firmware decode path for VP9 sessions/frames.

**Risks / fragile areas**
- Table corruption or mismatch with expected layout/size would directly impact VP9 decode correctness.
- Duplication risk if similar tables exist elsewhere; keep single source aligned with firmware/spec expectations.

**Study notes**
- Usually not edited unless syncing with spec/firmware requirements.
- Verify dimension compatibility with `rvcn_dec_vp9_probs_t` before any modification.

