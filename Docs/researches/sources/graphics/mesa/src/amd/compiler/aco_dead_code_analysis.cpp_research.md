# Research: sources/graphics/mesa/src/amd/compiler/aco_dead_code_analysis.cpp

Source group: `group-020712-3cd0182584dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/amd/compiler/.clang-format](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/.clang-format)
- **Purpose:** Local formatting policy for ACO C++ sources, inheriting parent style but overriding AMD-compiler-specific readability rules.
- **Important configuration:** `ColumnLimit: 100`, `Standard: c++14`, left-aligned pointers, custom brace wrapping, short-form allowances, custom include regrouping priorities, test macro blocks (`BEGIN_TEST`/`END_TEST`), and pragma-like comment preservation.
- **Dependencies:** Depends on clang-format behavior and parent config; include category regexes assume Mesa/ACO include naming conventions.
- **Integration role:** Keeps generated and hand-written compiler code consistent, especially with dense instruction encoding logic.
- **Risks / study notes:** Regex-based include ordering is easy to break with new path patterns; `WhitespaceSensitiveMacros` is narrowly scoped and may need extension for new macro DSLs.

## [sources/graphics/mesa/src/amd/compiler/README-ISA.md](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/README-ISA.md)
- **Purpose:** ACO-maintained errata/hardware-hazard knowledge base for AMD GCN/RDNA ISA docs.
- **Important symbols/configuration:** Documents instruction semantic corrections (`v_sad_u32`, `v_bcnt_u32_b32`, `v_alignbyte_b32`, etc.) and many hazard names used elsewhere (`VcmpxPermlaneHazard`, `LdsDirectVMEMHazard`, `Offset3fBug`, etc.).
- **Dependencies:** Cross-references LLVM source behavior and observed hardware behavior; authoritative for ACO workarounds when ISA manuals are wrong/incomplete.
- **Integration role:** Explains why backend passes insert waits/NOPs/encoding exceptions (notably mirrored in assembler and `aco_insert_NOPs.cpp`).
- **Risks / study notes:** This is empirical and can lag silicon/LLVM changes; treat as “implementation truth” for this backend, but verify against latest LLVM + CTS failures when touching hazard logic.

## [sources/graphics/mesa/src/amd/compiler/README.md](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/README.md)
- **Purpose:** High-level architecture guide for ACO: pipeline stages, CFG model, optimization/scheduling/RA flow, hardware stage mapping, and debugging workflow.
- **Important symbols/configuration:** Distinguishes logical vs linear CFG, explains key passes (`repair_ssa`, `insert exec mask`, schedulers, hazard/wait insertion), and documents `RADV_DEBUG`/`ACO_DEBUG` flags.
- **Dependencies:** Assumes NIR frontend and RADV integration; references Mesa build/debug environment behavior.
- **Integration role:** Serves as canonical orientation for why source files are split into many targeted passes (assembler, hazards, clauses, delay_alu, etc.).
- **Risks / study notes:** Some details are policy-level and may drift from implementation; when behavior differs, trust current pass code and update docs.

## [sources/graphics/mesa/src/amd/compiler/aco_assembler.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_assembler.cpp)
- **Purpose:** Final machine-code emitter for ACO IR, including opcode selection by GFX generation, per-format encoding, branch/constaddr fixups, and code alignment tweaks.
- **Important symbols/configuration:** `asm_context`, `emit_*_instruction` family, `fix_branches`, `chain_branches`, `fix_constaddrs`, `align_block`, `emit_program`.
- **Dependencies:** Relies on `aco_ir` instruction metadata (`instr_info`, formats, cache bits), builder helpers for injected instructions, and program/block metadata (`offset`, loop flags, stage info).
- **Integration role:** Terminal lowering stage before binary upload; also performs late pseudo lowering (`p_constaddr*`, `p_resumeaddr*`, `p_load_symbol`, `p_debug_info`) and generation-specific quirks (e.g., VINTRP/VOP3 encoding differences).
- **Risks / study notes:** High fragility from per-generation bitfield packing and in-place instruction mutation; branch insertion rewrites offsets globally, so any new late insertion must update all location trackers consistently.

## [sources/graphics/mesa/src/amd/compiler/aco_builder_h.py](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_builder_h.py)
- **Purpose:** Code generator for `aco_builder.h`; emits the `Builder` API and many typed helpers for constructing IR instructions.
- **Important symbols/configuration:** Large Mako template, format/shape matrix (`formats` list), generated methods (`sop*`, `vop*`, memory formats), and hand-written helper logic (`v_mul_imm`, `vadd32`, `vsub32`, wave-size opcode mapping).
- **Dependencies:** Uses `aco_opcodes.Format` metadata plus Mako templating; generated header depends on `aco_ir.h`.
- **Integration role:** Central ergonomics layer used by most passes to create legal instructions with correct format flags and metadata fields.
- **Risks / study notes:** Generator and generated output can silently diverge if format tables change; when adding new op formats/fields, update both `Format` descriptors and template assumptions.

## [sources/graphics/mesa/src/amd/compiler/aco_dead_code_analysis.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_dead_code_analysis.cpp)
- **Purpose:** Computes SSA use counts (`std::vector<uint16_t> uses`) for dead-code decisions.
- **Important symbols/configuration:** `process_loop_header_phis`, `process_block`, `dead_code_analysis`.
- **Dependencies:** Uses IR helpers (`is_phi`, `is_dead`, temp IDs) and block kind flags.
- **Integration role:** Lightweight analysis reused by optimization/dead-instruction handling passes.
- **Risks / study notes:** Assumes loop-header phis are not dead; this is an intentional correctness shortcut and should be revisited if loop-phi elimination semantics change.

## [sources/graphics/mesa/src/amd/compiler/aco_dominance.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_dominance.cpp)
- **Purpose:** Builds logical and linear dominator trees and pre/post dominance indices.
- **Important symbols/configuration:** `dominator_tree`, `calc_indices`, `block_dom_info`, fields like `logical_idom`, `linear_idom`, `*_dom_pre_index`, `*_dom_post_index`.
- **Dependencies:** Depends on ordered CFG/block indices where dominators are processed earlier; uses both logical and linear predecessor lists.
- **Integration role:** Foundational analysis for many SSA/optimization passes that need fast dominance checks in both CFG views.
- **Risks / study notes:** Single-pass idom derivation relies on CFG ordering invariants; any future CFG construction changes must preserve or rework this assumption.

## [sources/graphics/mesa/src/amd/compiler/aco_form_hard_clauses.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_form_hard_clauses.cpp)
- **Purpose:** Groups eligible memory instructions into hardware clauses and inserts `s_clause`.
- **Important symbols/configuration:** `clause_type`, `get_type`, `should_form_clause` gate, GFX-level max clause length (32 on GFX11+ despite documented 63).
- **Dependencies:** Uses instruction class/type helpers (`isMIMG`, `isVMEM`, atomics) and hardware feature checks (`has_point_sample_accel`).
- **Integration role:** Performance tuning pass that shapes instruction streams for cache/front-end behavior and stability constraints.
- **Risks / study notes:** Clause eligibility is architecture- and bug-sensitive (e.g., NSA exclusions on GFX10); regressions can be subtle performance or stability failures rather than immediate correctness breaks.

## [sources/graphics/mesa/src/amd/compiler/aco_insert_NOPs.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_insert_NOPs.cpp)
- **Purpose:** Hazard mitigation pass inserting `s_nop`, `s_waitcnt*`, `s_waitcnt_depctr`, and related instructions across GFX6/GFX10/GFX11+.
- **Important symbols/configuration:** Per-arch contexts (`NOP_ctx_gfx6/gfx10/gfx11`), backward hazard search utilities, per-instruction handlers (`handle_instruction_gfx*`), finalizers (`resolve_all_gfx*`), and driver-specific `required_export_priority`.
- **Dependencies:** Deeply tied to ISA/hardware errata and instruction semantics; uses debug flags, wait parsing, register tracking bitsets, CFG traversal with loop-aware context joins.
- **Integration role:** Primary correctness/stability guardrail against documented and undocumented GPU hazards; encodes much of README-ISA’s practical workarounds.
- **Risks / study notes:** Most risk-heavy pass in this set: many empirical hazards, arch-conditional magic immediates, and cross-block state propagation. Any change needs targeted shader tests and generation-specific validation.

## [sources/graphics/mesa/src/amd/compiler/aco_insert_delay_alu.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/compiler/aco_insert_delay_alu.cpp)
- **Purpose:** Inserts and combines `s_delay_alu` hints on GFX11+ to reduce ALU frontend stalls by expressing fine-grained dependency waits.
- **Important symbols/configuration:** `alu_delay_info`, `delay_ctx.gpr_map`, dependency collection (`check_alu`/`kill_alu`/`gen_alu`), emission (`emit_delay_alu`), and compaction (`combine_delay_alu` with skip field).
- **Dependencies:** Uses cycle modeling (`get_cycle_info`), depctr parsing, register-level def/use tracking, and block traversal including loop-latch handling.
- **Integration role:** Performance pass complementary to hazard correctness passes; does not change correctness but can materially improve wave scheduling efficiency.
- **Risks / study notes:** Heuristic and cycle-model dependent; wrong modeling usually hurts performance, but interaction with explicit waits and loop/control-flow reset behavior is important to audit when tuning latency data.

