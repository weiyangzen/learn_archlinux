# Research: sources/graphics/mesa/src/freedreno/ir3/ir3_parser_support.c

Source group: `group-020933-27f0ebe38388`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_parser.y`
- **Purpose:** Bison grammar for IR3 assembly text; parses shader headers + instructions into IR3 IR objects used by freedreno tooling/compiler paths.
- **Important symbols/config:** `shader/headers/instrs` start rules; large token surface for cat0–cat7 opcodes and qualifiers; header directives (`@const`, `@buf/@ubo`, `@wgid`, `@localmem`, etc.); section toggles (`@fullnop*`, `@fullsync*`); `%define parse.error verbose`.
- **Dependencies:** Relies on helper actions in `ir3_parser_support.c` (`new_instr`, `new_src/new_dst`, `add_const`, `fixup_cat5_s2en`, `illegal_syntax_from`, etc.) and IR3 enums/structs from `ir3_assembler.h`, `ir3_shader.h`.
- **Integration role:** Front-end parser feeding `ir3_parse()`; constructs instruction stream, kernel metadata, immediate constants, labels/branches, and special meta expansion (`T_OP_PRINT` emits multiple IR ops).
- **Risks:** Heavy action-side statefulness; many `assert()`-based constraints (gen checks, register class assumptions); grammar complexity makes shift/reduce regressions and opcode drift likely when ISA evolves.
- **Study notes:** Track category-specific operand ordering quirks (notably cat5/cat6 bindless and `.s2en` fixups), and compare parser forms against disassembler/printer naming to avoid textual incompatibilities.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_parser_support.c`
- **Purpose:** C runtime for parser actions, included into generated parser; owns mutable parse state and IR construction helpers.
- **Important symbols/config:** Global parse context (`info`, `variant`, `block`, `instr`, `ip`, `labels`), instruction/header accumulators (`iflags`, `rflags`), parser-wide mutex `ir3_parse_mtx`, syntax gate macro `illegal_syntax_from`.
- **Dependencies:** Uses IR3 constructors/mutators (`ir3_instr_create_at_end`, `ir3_src_create`, `ir3_dst_create`, block creation), Mesa hash/ralloc utilities, lexer hooks (`yylex`, `ir3_yyset_input`, line accessors).
- **Integration role:** Implements `ir3_parse()`: initialize lexer/state, invoke `yyparse()`, resolve branch labels, and finalize `variant->ir`; also materializes const/buffer/sysval metadata into variant/kernel info.
- **Risks:** File-scope mutable globals require strict serialization (mutex covers entrypoint); parser actions assume consistent `instr` lifecycle; label resolution failures or malformed relative/register flags can corrupt parse output.
- **Study notes:** `new_instr()` side effects in fullnop/fullsync sections are easy to miss (extra inserted NOPs, IP shifts); `add_const()` indexing math and constlen growth are key for immediate handling correctness.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_postsched.c`
- **Purpose:** Post-register-allocation scheduler that reorders instructions per block to reduce stalls/nops while preserving hazards.
- **Important symbols/config:** `ir3_postsched_ctx`, per-node DAG metadata (`delay`, `max_delay`, `has_sy_src/has_ss_src`), per-block legalize/sync delay state, scheduling heuristic in `choose_instr()`.
- **Dependencies:** Uses util DAG framework, IR3 legalizer APIs (`ir3_required_sync_flags`, `ir3_required_delay`, `ir3_update_legalize_state`), hazard helpers (`needs_ss`, `soft_sy_delay`, `soft_ss_delay`), block CFG utilities.
- **Integration role:** Runs after RA; strips existing NOPs, builds DAG from data/false deps + special ordering constraints (inputs/kills/tex-mem), schedules heads iteratively, then reattaches terminators with required sync flags.
- **Risks:** Heuristic scheduling may trade one hazard class for another; correctness depends on accurate dep construction across merged/non-merged reg files and relative/array semantics; debug-only DAG validation means release catches are weaker.
- **Study notes:** Read `calculate_forward_deps` + `calculate_reverse_deps` together; soft-delay logic (`ss/sy`) and special kill/input prioritization explain many non-obvious orderings in final ISA.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_preamble.c`
- **Purpose:** Moves immediate constant payload into shader preamble when hardware supports constant loading via preamble.
- **Important symbols/config:** `ir3_imm_const_to_preamble()`, gate `load_shader_consts_via_preamble`, uses `so->imm_state` and `ir3_const_state`.
- **Dependencies:** IR3 preamble/block-builder APIs (`ir3_has_preamble`, `ir3_create_empty_preamble`, `ir3_builder_at`, `create_immed_shared`, `ir3_create_collect`, `ir3_store_const`).
- **Integration role:** Early lowering/optimization step that materializes immediate const vectors before main shader body, potentially reducing inline immed pressure in core blocks.
- **Risks:** Assumes specific start/preamble CFG shape (`successors[0]->successors[0]` asserts); incorrect const indexing would silently misload constants.
- **Study notes:** Verify interaction with RA start-point reset logic (main shader allocation intentionally decoupled from preamble in `ir3_ra.c`).

## `sources/graphics/mesa/src/freedreno/ir3/ir3_print.c`
- **Purpose:** Human-readable IR3 printer for debugging, including instruction flags, operands, SSA metadata, CFG blocks, and pseudo/meta ops.
- **Important symbols/config:** `print_instr_name`, `print_reg_name`, `print_instr`, `print_block`, ANSI color macros, category-specific suffix printing (conditions, shuffle modes, alias qualifiers, tex qualifiers).
- **Dependencies:** Uses `disasm_a3xx_instr_name`, IR3 opcode/category helpers, `util/log` stream APIs, CFG iterators.
- **Integration role:** Diagnostic surface used by debug logs in RA/scheduler and developer workflows to inspect transformations and hazards.
- **Risks:** Formatting logic is coupled to opcode/flag semantics; new opcodes or flag bits need printer updates or output becomes misleading.
- **Study notes:** Distinguishes meta ops, false deps, rpt chains, alias groups, and array/relative forms; useful reference when validating parser text vs internal IR encoding.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_ra.c`
- **Purpose:** Main SSA-based register allocator for IR3 (full/half/shared), with interval forests, coalescing-aware placement, eviction/compression fallback, live-in/out fixups, and optional spilling.
- **Important symbols/config:** Core structs (`ra_ctx`, `ra_file`, `ra_interval`, `ra_block_state`), interval tree ops (`ir3_reg_interval_*` integration), allocation engines (`get_reg`, `try_evict_regs`, `compress_regs_left`), block pipeline (`handle_block`), pressure limits (`ir3_ra_get_reg_file_limits`, `calc_target_full_pressure`).
- **Dependencies:** `ir3_ra.h` APIs/macros, liveness/merge/coalesce/spill/shared-RA/lower-copy passes, compiler properties (merged regs, pvtmem availability, threadsize/wave limits), CFG/dominance/SSA use infrastructure.
- **Integration role:** Central backend pass sequence: predicate RA, parallel-copy creation, liveness+merge, optional shared RA/spill, per-block allocation and repair copies, SSA flag stripping, spill lowering, copy lowering.
- **Risks:** Very high complexity and many invariants (killed sources, tied regs, merge-set affinity, precolored operands, loop/backedge fixups); no global backtracking means heuristic local decisions can increase copies/spills.
- **Study notes:** Key mental model is “top-level intervals in trees + movable roots”; study `handle_collect`, `insert_live_in/out_moves`, and `parallel_copies` behavior to understand correctness across CFG merges and live-range splitting.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_ra.h`
- **Purpose:** RA public/internal interface and shared inline helpers for physreg mapping, liveness filters, pressure structs, and interval-forest abstraction.
- **Important symbols/config:** `physreg_t`, mapping helpers (`ra_physreg_to_num`, `ra_num_to_physreg`), RA size constants (`RA_FULL_SIZE`, `RA_HALF_SIZE`, shared sizes), iterator macros (`ra_foreach_src/dst`), `ir3_reg_ctx` callbacks.
- **Dependencies:** `ir3.h`, compiler/log/rbtree utilities; consumed by RA, predicate RA, spilling/shared RA/validation code.
- **Integration role:** Contract layer unifying pass-to-pass assumptions (what counts as RA-relevant src/dst, register-file geometry, interval lifecycle callbacks).
- **Risks:** Macro-based iteration/filtering is powerful but fragile if SSA/flag conventions change; size constants encode hardware assumptions that must track generation behavior.
- **Study notes:** Understand `ir3_reg_ctx` callback semantics before editing interval logic; many correctness properties in `ir3_ra.c` depend on these callbacks firing only for top-level interval transitions.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_ra_predicates.c`
- **Purpose:** Specialized RA for predicate registers (`p0.*` class), using liveness-driven local allocation with rematerialization-based reload/spill strategy.
- **Important symbols/config:** `live_def`, `block_liveness`, `ra_predicates_ctx`, precolor handling (`precolor_defs`), spill/reload (`spill`, `reload_into`, `reload`) and per-block allocator `ra_block`.
- **Dependencies:** Predicate-filtered liveness (`ir3_calc_liveness_for`), SSA use tracking (`ir3_find_ssa_uses_for`), dominance checks, instruction cloning/motion helpers.
- **Integration role:** Runs before main RA (`ir3_ra()`), assigning predicate physregs and rewriting uses/defs (including cloned reload defs), then removes dead original defs.
- **Risks:** Correctness depends on rematerializability assumptions for predicate defs and careful handling of precolored uses; loop backedge reconciliation is subtle and could mis-handle complex CFGs.
- **Study notes:** This pass intentionally differs from full GPR RA (minimal state, targeted spill model); follow live-in intersection logic plus backedge repair to understand why it avoids full parallel-copy machinery.

