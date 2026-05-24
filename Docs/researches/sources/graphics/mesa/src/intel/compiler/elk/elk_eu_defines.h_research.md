# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_eu_defines.h

Source group: `group-021492-65c5dec7ff78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_eu_defines.h`
- **Purpose:** Central ISA/spec constants for Intel EU codegen: register files, strides, predicates, SEND/URB/dataport encodings, logical source slot enums, and newer LSC message model enums.
- **Important symbols/configuration:** `SET_FIELD/GET_FIELD` bit helpers; `enum elk_*` execution/predicate/register model; `enum elk_urb_write_flags`; logical source enums (`tex_logical_srcs`, `surface_logical_srcs`, `a64_logical_srcs`, etc.); message target and message-type constants; LSC enums (`elk_lsc_opcode`, cache policies, data sizes, fence/flush/vect sizes) and `LSC_CACHE(devinfo, ...)`.
- **Dependencies:** `util/macros.h` (`ENUM_PACKED`, helpers), `intel_device_info.h` (generation checks), `elk_eu_opcodes.h`, libc/assert/abort behavior via macros.
- **Integration role:** Shared contract layer between IR/lowering and binary encoding code; every emitter/decoder path relies on these numeric values matching PRM encodings per generation.
- **Risks:** Heavy generation-specific aliasing and reused numeric values can cause subtle mis-encodes; many constraints enforced only with `assert` (debug-only); macro helpers like `ELK_DATAPORT_OWORD_BLOCK_*` call `abort()` on invalid inputs.
- **Study notes:** Best read by domains: core EU fields, control flow/predication, SEND/dataport legacy, then Xe-HPG+ LSC model. Track `devinfo->ver`/`verx10` gates carefully.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_eu_emit.c`
- **Purpose:** Main EU instruction emitter and patcher. Builds instruction stream, sets operand encoding, emits ALU/control-flow/SEND forms, and fixes branch targets after emission.
- **Important symbols/configuration:** `elk_set_dest/src0/src1`, `elk_next_insn`, `elk_append_insns`, ALU helper macros/functions (`ALU1/2/3`, `elk_MOV`, `elk_ADD`, etc.); control flow stack + patching (`elk_IF/ELSE/ENDIF`, `patch_IF_ELSE`, `elk_set_uip_jip`); SEND helpers (`elk_urb_WRITE`, scratch/dataport read-write, sampler, untyped surface/atomic, fences, barrier); relocation helpers (`elk_MOV_reloc_imm`, `elk_update_reloc_imm`).
- **Dependencies:** `elk_eu.h` for register/instruction builders and bitfield setters; `elk_eu_defines.h` constants; `util/ralloc.h` for growable instruction/reloc/stack storage.
- **Integration role:** Bridge from compiler backend ops to hardware-legal binary EU instructions, including generation-specific workarounds and message descriptor construction.
- **Risks:** Very high complexity from per-generation branches (`ver`, `verx10`) and hardware WA logic; correctness often guarded by `assert` only; reallocation of `p->store` means stale pointers are dangerous (explicitly noted); post-pass patching means malformed CFG can break jump fixups.
- **Study notes:** Follow pipeline in order: instruction allocation/state application → operand encoding rules → ALU wrappers → control-flow emit/patch → SEND/message helpers. Validate assumptions against `elk_eu_defines.h` constants while reading.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_eu_opcodes.h`
- **Purpose:** Master opcode enum for both real hardware opcodes and compiler pseudo-opcodes used before final lowering.
- **Important symbols/configuration:** `enum elk_opcode`; `NUM_ELK_OPCODES` split point between hardware and pseudo opcodes; broad pseudo-op families for texture, surface, A64, URB, barriers, scratch, interpolation, GS/TCS/TES/CS, broadcast/shuffle, reloc-immediates.
- **Dependencies:** Minimal (header-only, C/C++ linkage guards), but semantically tied to emitter/lowering/scheduler/disassembler tables elsewhere.
- **Integration role:** Shared ABI-like identifier set across compiler phases; legalization/lowering transforms pseudo-opcodes into concrete EU instructions and SEND forms.
- **Risks:** Enum stability matters if external tables or switch statements assume ordering/ranges; comments define source ordering contracts (logical opcodes) that must stay synchronized with lowering code.
- **Study notes:** Treat as taxonomy + contracts doc: hardware instructions first, then pseudo-op semantics. Cross-check each logical opcode with corresponding source-index enums in `elk_eu_defines.h`.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_eu_util.c`
- **Purpose:** Small convenience helpers for common math/copy emission patterns.
- **Important symbols/configuration:** `elk_math_invert` (legacy gfx4 math SEND wrapper); block copy helpers `elk_copy4`, `elk_copy8`, `elk_copy_indirect_to_indirect`, `elk_copy_from_indirect` using fixed 32-byte stepping and paired `MOV`s.
- **Dependencies:** `elk_eu_defines.h`, `elk_eu.h`, and core emitter primitives (`elk_MOV`, region constructors like `vec4`, `deref_4f`, `byte_offset`).
- **Integration role:** Utility layer used by older/lower-level code paths to emit repetitive move sequences without duplicating regioning boilerplate.
- **Risks:** Hard-coded stride/chunk assumptions (32-byte delta, vec4/vec8 semantics); no explicit bounds/overlap safety; behavior relies on caller-provided regions and counts being valid.
- **Study notes:** Straightforward file; useful mainly to understand historical/legacy helper style and regioning idioms used by the emitter.

