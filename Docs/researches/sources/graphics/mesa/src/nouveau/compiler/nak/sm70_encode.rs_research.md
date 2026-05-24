# Research: sources/graphics/mesa/src/nouveau/compiler/nak/sm70_encode.rs

Source group: `group-021661-d875dd4a8a4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/sm50.rs`
- **Purpose:** Maxwell/Pascal (`SM50..SM69`) backend implementing `ShaderModel` behavior, per-op legalization, and binary encoding for NAK IR ops.
- **Important symbols/config:** `ShaderModel50`, `instr_latency`, `SM50Encoder`, `SM50Op`, `sm50_op_match!`, `encode_sm50_shader`, `encode_instr`, plus many `set_*` bitfield helpers.
- **Scheduling/latency model:** Uses coarse hardcoded latencies (noted in-code as approximate), with special cases for FP64/FP16 and fixed bounds (`max_instr_delay=15`, `latency_upper_bound=14`).
- **Register model:** No uniform register support (`UGPR/UPred` unsupported), `GPR=255`, `Pred=7`, `Carry=1`; barriers are treated as scoreboarded HW resources.
- **Encoding architecture:** Encodes 64-bit instructions (`inst: [u32;2]`) plus separate 64-bit schedule words carrying three 21-bit dependency entries per 3-instruction group.
- **Legalization role:** Enforces source forms before encode (register placement, immediate constraints, swizzles/modifiers lowering, texture/load-store SSA expectations).
- **Integration role:** This is the SM50-era codegen leaf used via `ShaderModel::legalize_op` and `ShaderModel::encode_shader`; it is the main bridge from normalized IR ops to machine words.
- **Key behavior details:** Control-flow offsets are label-relative; blocks are padded to multiples of 3 instructions; a schedule instruction is inserted before each 3-op packet.
- **Risks:** Many `panic!` paths for unsupported forms, architecture restrictions encoded as asserts, and TODO/guessed behavior (latencies, some predicate/control bits) can cause fragility on new IR patterns.
- **Study notes:** Follow flow in this order: `sm50_op_match!` dispatch -> per-op `legalize` -> per-op `encode` -> `encode_instr` deps packing -> `encode_sm50_shader` block packetization.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/sm70.rs`
- **Purpose:** Volta+ (`SM70+`) shader-model policy layer for register counts, uniform-ALU capability, scoreboard decisions, and latency APIs.
- **Important symbols/config:** `ShaderModel70`, `has_uniform_alu`, `instr_latency`, `op_can_be_uniform`, `op_needs_scoreboard`, and latency-table integration (`SM75Latency`, `SM80Latency`, `SM120Latency`).
- **Architecture gating:** Uniform ALU is enabled only for `sm >= 73`; UGPR/UPred counts vary by generation (`63` or `80` logical regs depending on SM).
- **Latency strategy:** Uses table-driven RAW/WAR/WAW/PAW on Turing/Ampere/Ada/Blackwell; falls back to simpler heuristic latencies on Volta.
- **Scoreboarding strategy:** Defers to per-generation latency modules where available; otherwise uses `!op.has_fixed_latency(sm)`.
- **Integration role:** Delegates actual per-op legalization/encoding to `legalize_sm70_op` and `encode_sm70_shader` in `sm70_encode.rs`.
- **Notable hardware assumptions:** Reserves 2 GPRs on Volta+ for PC handling; disables carry register file (`Carry=0`) and enables barrier register file (`Bar=16`).
- **Risks:** Uniform-op whitelist (`op_can_be_uniform`) must stay in sync with legalization/encoding support; fallback Volta heuristics are acknowledged as approximate.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/sm70_encode.rs`
- **Purpose:** Main Volta+ opcode legalization and encoder implementation, including ALU form selection, memory/texture/surface ops, control flow, and tensor/matrix instructions.
- **Important symbols/config:** `SM70Op` trait, `SM70Encoder`, `ALUSrc`/`ALURegRef`/`ALUCBufRef`, `legalize_load_store_address`, `legalize_tex_instr`, `sm70_op_match!`, `legalize_sm70_op`, `encode_sm70_shader`.
- **Encoding architecture:** Emits 128-bit instruction words (`inst: [u32;4]`), embedding predicate/dependency fields directly (`set_instr_deps` writes delay/barriers/reuse bits in high ranges).
- **ALU form machinery:** `ALUSrc::from_src` plus `encode_alu_base`/`encode_ualu_base` chooses register/UGPR/immediate/CBuf forms and corresponding opcode form bits.
- **Uniform vs non-uniform path:** Many ops support both warp and uniform forms; source legalization and predicate file handling (`Pred` vs `UPred`) diverge accordingly.
- **Memory/address integration:** `legalize_load_store_address` merges GPR/UGPR address pieces, handles stride normalization, and rewrites address arithmetic for mixed uniform/non-uniform addressing.
- **Texture/surface integration:** Explicit SM-version branching for bindless/CBuf texture encoding, lod/derivative mode differences, fault predicates, and eviction/memory-order bits.
- **Control-flow integration:** Relative branch encoding via label map and `ip` math; helper supports split-field offsets on newer SM variants.
- **Coverage scope:** Implements broad op set (FP/INT ALU, preds, loads/stores/atomics, barriers/flow, interpolation, texture, tensor ops like `HMMA/IMMA/LDSM`), with explicit `panic!` for unsupported forms.
- **Risks:** Heavy generation-specific bitfield branching (`sm` thresholds) and many asserts/panics mean regressions can come from small IR shape changes or new opcode variants.
- **Study notes:** Best reading order is helpers first (`set_*`, `ALUSrc`, memory/tex helpers), then representative op families (ALU, LD/ST, TEX, ATOM, flow), then `sm70_op_match!` and `encode_sm70_shader` to see end-to-end dispatch.

