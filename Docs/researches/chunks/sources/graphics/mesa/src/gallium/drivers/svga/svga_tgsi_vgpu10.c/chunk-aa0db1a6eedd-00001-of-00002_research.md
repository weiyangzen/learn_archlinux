## `sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_vgpu10.c` (chunk `0-262144`)

### Purpose
Implements TGSI-to-VGPU10 shader translation for the SVGA Gallium driver. This chunk covers core emitter infrastructure, declaration/signature generation, register/index mapping, immediate management, and many opcode-lowering helpers across VS/FS/GS/TCS/TES/CS paths.

### Important Symbols and Configuration
- `struct svga_shader_emitter_v10`: central translation state machine (token buffer, shader info/key, stage-specific state, temp mapping, signatures, clip mode, index-range state, reemit flags).
- Clipping:
  - `enum clipping_mode` + `determine_clipping_mode()`
  - `apply_clip_plane_mask()`
  - clip-distance/clip-vertex declaration + emission helpers.
- Token emission core:
  - buffer management: `expand`, `reserve`, `emit_dword(s)`, `begin_emit_instruction`, `end_emit_instruction`.
  - overflow guard: `check_register_index()`.
- TGSI/VGPU10 mapping:
  - `translate_shader_type`, `translate_opcode`, `translate_register_file`,
  - semantic map `tgsi_semantic_to_sgn_name` and signature builders.
- Declarations:
  - input/output/system-value emitters per stage (`emit_*_input_declarations`, `emit_*_output_declarations`),
  - const/sampler/resource/UAV/image/atomic/shared-memory declarations.
- Tessellation/GS phase machinery:
  - control-point vs patch-constant flow for TCS (`emit_hull_shader_control_point_phase`, `emit_hull_shader_patch_constant_phase`),
  - tessfactor declaration/storage helpers,
  - GS primitive/topology/property declaration.
- Immediate subsystem:
  - pre-allocation and lookup (`alloc_common_immediates`, `make_immediate_reg*`, `reemit_immediates_block`).
- Instruction lowering helpers:
  - generic `emit_instruction_op{0,1,2,3,n}`,
  - special lowering for ops like `ARL/UARL`, `CMP`, `DST`, `EXP`, `EX2`, `LG2`, discard, etc. (chunk ends mid-`emit_lit`).

### Dependencies
- TGSI frontend and metadata: `tgsi_parse`, `tgsi_info`, `tgsi_scan`, semantics/util headers.
- Gallium/common util: memory, bit ops, debug, math.
- SVGA driver internals: `svga_context`, `svga_shader`, `svga_link`, compile key/linkage.
- VGPU10 token definitions: `VGPU10ShaderTokens.h`.

### Integration Role
This file is the backend bridge between Gallium TGSI IR and VMware VGPU10 bytecode:
- consumes `tgsi_shader_info`, declarations, properties, instructions;
- applies SVGA compile-key policy (clip planes, sampler remap, tessellation modes, resource layout, broadcast outputs, etc.);
- emits final token stream plus DX-style input/output/patch signatures for pipeline linkage.

### Risks / Fragile Areas
- High state complexity in `svga_shader_emitter_v10` (many stage-specific fields and flags).
- Two-pass/reemit logic (`reemit_instruction`, raw-buffer reemit states) is error-prone.
- TCS dual-phase translation and conditional signature insertion are subtle and easy to regress.
- Immediate block rewriting (`reemit_immediates_block`) relies on careful token offsets/memmove correctness.
- Register limits handled by flag+debug (`register_overflow`) rather than hard failure; downstream behavior must tolerate overflowed cases.
- Heavy use of `assert` means debug/release behavior may diverge in invalid-input paths.

### Study Notes
- Read in this order: token emit core -> register/src/dst translation -> declaration emitters -> stage-specific pre/post helpers -> opcode-specific lowerings.
- Track three cross-cutting mechanisms: temp remap (`temp_map`), signature emission, and index-range declaration coalescing.
- For debugging translation bugs, inspect:
  1. semantic/index remap (`linkage.input_map`, system-value remap),
  2. clip/tess special-case rewrites,
  3. raw buffer and immediate reemit paths.
