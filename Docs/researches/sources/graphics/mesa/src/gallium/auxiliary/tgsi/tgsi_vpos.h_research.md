# Research: sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_vpos.h

Source group: `group-020999-5eaddf9e8b3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_ureg.h`

- **Purpose**: Public builder API for constructing TGSI shaders programmatically (`ureg_program`), including declarations, instructions, token finalization, and shader object creation.
- **Important symbols/configuration**:
  - Core register carriers: `struct ureg_src`, `struct ureg_dst` (bitfields for file, swizzle/writemask, indirection, dimension, array ID, saturate/invariant).
  - Lifecycle: `ureg_create*` → declaration/instruction emission → `ureg_finalize` / `ureg_get_tokens` or `ureg_create_shader` → `ureg_destroy`.
  - Declaration APIs: inputs/outputs/system values/constants/immediates/temporaries/samplers/images/buffers/memory.
  - Instruction APIs: generic (`ureg_insn`, `ureg_tex_insn`, `ureg_memory_insn`) plus macro-generated per-opcode inline wrappers via `tgsi_opcode_tmp.h`.
  - Control-flow patching: `ureg_get_instruction_number`, `ureg_fixup_label`.
  - Precision/config hooks: `ureg_set_precise`, `ureg_property`, `ureg_setup_shader_info`.
- **Dependencies**:
  - TGSI/Gallium types from `pipe/p_shader_tokens.h`, `pipe/p_defines.h`, and format/compiler/debug helpers.
  - External driver interfaces: `pipe_context`, `pipe_screen`, `pipe_stream_output_info`, `shader_info`.
- **Integration role**:
  - Serves as the main “shader assembler” interface for Gallium components still producing TGSI token streams.
  - Bridges high-level codegen to low-level TGSI tokens and optional immediate shader creation on a pipe context.
- **Risks / sharp edges**:
  - Heavy bitfield packing and many manual field copies; easy to mis-set indirection/dimension/array metadata.
  - `ureg_dst_is_empty` silently skips emission in many `OP*` wrappers, which can hide logic mistakes.
  - Correct opcode/source arity and texture/memory metadata are caller responsibilities in generic emit paths.
- **Study notes**:
  - Read in layers: register helpers → declaration APIs → generic emitters → macro-generated per-opcode wrappers.
  - Track how `Saturate` is encoded on destination rather than per-opcode variants.

---

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_util.c`

- **Purpose**: TGSI analysis helpers for operand-channel usage and texture target semantics.
- **Important symbols/configuration**:
  - Swizzle helpers: `tgsi_util_get_src_register_swizzle`, `tgsi_util_get_full_src_register_swizzle`.
  - Core dataflow helper: `tgsi_util_get_src_usage_mask(...)` (large opcode-specific switch deciding effective read channels).
  - Wrapper: `tgsi_util_get_inst_usage_mask(...)` for `tgsi_full_instruction`.
  - Texture semantics: `tgsi_util_get_texture_coord_dim`, `tgsi_util_get_shadow_ref_src_index`, `tgsi_is_shadow_target`.
- **Dependencies**:
  - TGSI parser/info/exec headers (`tgsi_info.h`, `tgsi_parse.h`, `tgsi_exec.h`) and token enums.
  - `u_bit_consecutive` from `util/bitscan.h` for mask construction.
- **Integration role**:
  - Used by optimization/analysis/validation paths that need accurate per-source channel liveness/usage.
  - Centralizes texture target coordinate conventions (arrays, shadow, MSAA) for consistent handling.
- **Risks / sharp edges**:
  - Opcode table is hand-maintained; newly added opcodes can default to generic behavior and produce inaccurate masks.
  - Texture/memory usage logic depends on correct `tex_target`/`mem_target` inputs.
  - Assertions on unknown targets/components fail in debug; release builds may degrade to fallback paths.
- **Study notes**:
  - Focus first on `tgsi_util_get_src_usage_mask`; it encodes many TGSI semantic corner cases.
  - Cross-check texture-dimension helpers with any backend assumptions on coordinate packing.

---

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_util.h`

- **Purpose**: Public declarations for TGSI utility analysis helpers and inline target classifiers.
- **Important symbols/configuration**:
  - Prototypes for usage-mask and texture-semantics helpers from `tgsi_util.c`.
  - Inline classifiers: `tgsi_is_msaa_target`, `tgsi_is_array_sampler`.
- **Dependencies**:
  - `pipe/p_shader_tokens.h` for TGSI enums/types; `stdbool.h`.
- **Integration role**:
  - Shared include for any TGSI consumer needing instruction source-channel analysis or texture-target categorization.
- **Risks / sharp edges**:
  - Inline target lists (`tgsi_is_array_sampler`, `tgsi_is_msaa_target`) require updates when new TGSI texture enums appear.
- **Study notes**:
  - Treat this as the stable interface; behavioral details live in `tgsi_util.c`.

---

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_vpos.c`

- **Purpose**: TGSI transform utility that prepends writes of `IMM(0,0,0,1)` to `POSITION` output (named “write vpos” in this file).
- **Important symbols/configuration**:
  - `struct write_vpos_context` extends `tgsi_transform_context` with `imm_index`.
  - `write_vpos_prolog` emits:
    - immediate declaration `(0,0,0,1)`,
    - output declaration `TGSI_SEMANTIC_POSITION`,
    - `MOV OUTPUT[0], IMM[imm_index]`.
  - Entry point: `tgsi_write_vpos(tokens_in, num_immediates)`.
  - Token growth strategy: `new_len = old_tokens + 1000` (fixed cushion).
- **Dependencies**:
  - TGSI transform framework (`tgsi_transform.h`) and token/introspection helpers (`tgsi_num_tokens`).
  - Gallium state/semantic enums via `pipe/p_state.h`.
- **Integration role**:
  - Utility pass for shader rewriting where forced vertex-position initialization/output is required.
- **Risks / sharp edges**:
  - Fixed `+1000` token headroom is heuristic.
  - Assumes new immediate index equals passed `num_immediates`; caller must provide correct count.
  - Unconditionally writes output slot 0 with POSITION semantic in prolog; behavior depends on surrounding shader expectations.
- **Study notes**:
  - Understand `tgsi_transform_context` callback flow (`prolog` injection) to reason about ordering and side effects.

---

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/tgsi/tgsi_vpos.h`

- **Purpose**: Header exposing `tgsi_write_vpos`.
- **Important symbols/configuration**:
  - `tgsi_write_vpos(const struct tgsi_token *tokens_in, unsigned num_immediates)`.
- **Dependencies**:
  - Forward declaration of `struct tgsi_token`; no heavy includes.
- **Integration role**:
  - Minimal API boundary for consumers invoking the VPOS/position-write transform.
- **Risks / sharp edges**:
  - Header guard comment has a typo (`TGSI_WRIE_VPOS_H`), cosmetic but confusing for grep/review.
  - Naming mismatch risk: file/function concept says “vpos” while implementation writes `POSITION` output.
- **Study notes**:
  - Pair this with `tgsi_vpos.c`; all behavioral details are implementation-side.

