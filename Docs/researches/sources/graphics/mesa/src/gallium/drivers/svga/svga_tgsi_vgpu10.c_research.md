# Research: sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_vgpu10.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_vgpu10.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_vgpu10.c/chunk-aa0db1a6eedd-00001-of-00002_research.md` |
| 2 | 262144-450818 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_vgpu10.c/chunk-aa0db1a6eedd-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-aa0db1a6eedd-00001-of-00002`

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

### Chunk 2: `chunk-aa0db1a6eedd-00002-of-00002`

## Chunk Research Notes: `sources/graphics/mesa/src/gallium/drivers/svga/svga_tgsi_vgpu10.c` (chunk `...00002-of-00002`)

### Purpose in this chunk
This chunk covers the back half of the TGSI→VGPU10 translator, focused on:
- Per-opcode lowering (`emit_*`) for math, texture, double-precision, memory/UAV, atomics, and barriers.
- Shader-stage-specific helper code inserted before/after main instruction emission.
- The main translation pipeline (`emit_vgpu10_instructions`, header/tail emission, and `svga_tgsi_vgpu10_translate` entrypoint).

### Important symbols and configuration
- Core dispatch:
  - `emit_instruction(...)` is the opcode switchboard for TGSI opcodes.
  - `emit_vgpu10_instruction(...)` wraps per-instruction emission and reemit behavior.
- Texture path:
  - `setup_texcoord`, `get_texel_offsets`, `begin_tex_swizzle` / `end_tex_swizzle`.
  - `emit_tex`, `emit_sample`, `emit_tg4`, `emit_txf`, `emit_txl_txb`, `emit_txd`, `emit_txq`, `emit_resq`.
  - Handles shadow compare, rect normalization, swizzle constants, gather variants, and offsets.
- Double-precision path (SM5+):
  - `opcode_has_dbl_dst/src`, `check_double_src`, `check_double_dst_writemask`.
  - Specialized lowering: `emit_dabs`, `emit_dneg`, `emit_dmad`, `emit_dsqrt`, `emit_dtrunc`, `emit_drsq`.
- Memory/UAV/atomic:
  - Register builders: `emit_memory_register`, `emit_uav_register`, `emit_uav_addr_offset`.
  - Ops: `emit_load`, `emit_store`, `emit_atomic` (+ helper per-resource emitters).
  - Indirect resource indexing is expanded via generated `if/else` chains (`loop_instruction`).
- Stage helper insertion:
  - Pre: `emit_pre_helpers` (declarations + stage setup).
  - Post: `emit_post_helpers` (vpos/clipping for VS/TES/TCS, alpha/broadcast logic for FS).
- Entrypoint:
  - `svga_tgsi_vgpu10_translate(...)` initializes emitter state, applies FS token transforms, computes linkage, emits code, creates shader variant, and copies signatures.

### Dependencies and external coupling
- TGSI infrastructure:
  - Parsing/scanning (`tgsi_parse_*`, `tgsi_scan_shader`), opcode metadata (`tgsi_get_opcode_info`, `tgsi_get_opcode_name`), token transforms (`tgsi_add_two_side`, `tgsi_add_aa_point`, `util_pstipple_create_fragment_shader`).
- SVGA/VMware backend:
  - VGPU10 token structures/opcodes, VMware sub-opcodes, shader key/state (`svga_compile_key`, `emit->key.*`), shader linkage (`svga_link_shaders`), variant creation (`svga_new_shader_variant`).
- Capability/version gating:
  - Uses `emit->version` (40/41/50/51) and stage (`emit->unit`) to choose legal opcode forms and helper paths.

### Integration role
This is the core lowering layer between Gallium TGSI IR and SVGA’s virtual DX10/SM4/SM5 instruction stream. It sits between shader token input and finalized `svga_shader_variant` output, while also applying driver-key-dependent behavior (swizzles, shadow compare mode, prescale, alpha test/to-one, resource binding mappings).

### Risks and edge cases visible here
- Semantic mismatches handled in shader code:
  - MSB/BFE/BFI behavior differences between GLSL/TGSI and SM5 are patched with extra control flow.
  - Double ops require strict swizzle/writemask handling; invalid patterns get temp moves.
- Memory hazards:
  - Partial typed UAV stores may do load-modify-store, with explicit comment about cross-thread race risk.
- Code size/perf growth:
  - Indirect UAV/buffer/image indexing expands into branch trees over resource counts.
  - Prescale constant selection for viewport arrays similarly emits recursive if/else chains.
- Stage/version limitations:
  - Some barriers/opcodes are skipped or warned in unsupported contexts.
  - Several TGSI opcodes are expected to be lowered earlier; if not, translation fails.
- Manual temp lifecycle:
  - Heavy `get_temp_index` / `free_temp_indexes` usage means correctness depends on strict pairing.

### Study notes
- To understand this file fully, pair this chunk with the first half (helper emit primitives, declarations, opcode translators).
- High-value read paths:
  1. `emit_instruction` switch for coverage map.
  2. Texture flow (`emit_tex*` + swizzle/shadow helpers).
  3. Memory/UAV flow (`emit_uav_addr_offset`, `emit_load/store/atomic`).
  4. `emit_pre_helpers`/`emit_post_helpers` for stage-specific patching.
  5. `svga_tgsi_vgpu10_translate` for end-to-end control flow and variant assembly.
