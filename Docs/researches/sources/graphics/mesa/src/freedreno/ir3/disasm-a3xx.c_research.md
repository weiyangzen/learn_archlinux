# Research: sources/graphics/mesa/src/freedreno/ir3/disasm-a3xx.c

Source group: `group-020928-21b6da3db12d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [.dir-locals.el](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/ir3/.dir-locals.el)
- Purpose: Emacs-local formatting policy for `prog-mode` in `ir3`.
- Important config: spaces only, `tab-width=3`, `c-basic-offset=3`, `c-file-style="k&r"`, `fill-column=80`, `arglist-cont-nonempty=++`.
- Dependencies: Emacs dir-locals + CC mode.
- Integration role: Keeps contributor formatting consistent with this subtree’s C style.
- Risks: Editor-specific; contributors not using Emacs may miss these defaults.
- Study notes: Compare with `.editorconfig` to confirm cross-editor consistency (both use 3-space indent + 80 columns).

## [.editorconfig](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/ir3/.editorconfig)
- Purpose: Cross-editor formatting contract for C/C++ headers/sources.
- Important config: `indent_style=space`, `indent_size=3`, `tab_width=3`, `max_line_length=80`.
- Dependencies: EditorConfig support in editors/IDEs.
- Integration role: Enforces the same visible style as Emacs locals for most contributors.
- Risks: Scope only matches `*.{c,h,cpp,hpp,cc,hh}`; other file types are not governed here.
- Study notes: Useful baseline when reading patches in this directory; format drift likely means tooling mismatch.

## [disasm-a3xx.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/ir3/disasm-a3xx.c)
- Purpose: A3xx+ shader disassembly/statistics front-end around ISA decoding callbacks.
- Important symbols/configuration:
- `struct disasm_ctx`: rolling decode state (`last`, reg tracking, alias bitsets, stall tracking, descriptor stats context).
- `opcs[]`: opcode-to-name table across categories 0..7.
- `disasm_field_cb()`/`disasm_instr_cb()`: core decode callbacks that accumulate stats and decode-side state.
- `update_descriptor_stats()`: tracks tex/samp/ubo/img descriptor usage masks.
- `disasm_a3xx_stat()` and wrappers (`disasm_a3xx`, `try_disasm_a3xx_stat`): public entry points.
- `TRY` + `ir3_assert_handler`: recoverable disasm path via `setjmp/longjmp`.
- Dependencies: `freedreno/isa/ir3-isa.h` decode engine, `instr-a3xx.h` opcode defs, `ir3.h` stats/types, Mesa util logging/debug/bitset macros.
- Integration role: Used by tooling/debug paths to print disassembly and compute shaderdb-like metrics (instr counts, category counts, register footprint, sync stalls, descriptor usage).
- Risks:
- Heavy string-matching in field callbacks is brittle to ISA field-name schema changes.
- Global state (`debug`, `jmp_env_valid`, `jmp_env`) is not thread-safe.
- Descriptor tracking intentionally over-approximates in `a1`/ray cases (`~0ull` masks), reducing precision.
- Study notes: Follow lifecycle `pre_instr_cb -> field_cb(s) -> disasm_handle_last()`; alias tracking + descriptor tracking are the nontrivial parts.

## [instr-a3xx.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/ir3/instr-a3xx.h)
- Purpose: ISA-facing opcode/type definitions and lightweight instruction classification helpers.
- Important symbols/configuration:
- `opc_t` enum: category/opcode encoding via `_OPC(cat, opc)`; includes meta-opcodes (`OPC_META_*`).
- Type utilities: `type_t`, `type_size`, `type_uint_size`, `type_float_size`.
- Descriptor mode enums: `cat5_desc_mode_t`, `cat6_desc_mode_t`.
- Classification helpers: `is_atomic`, `is_ssbo`, `is_cat2_float`, `is_mad`, `is_sat_compatible`, etc.
- `ir3_assert` wrapper + weak `ir3_assert_handler` hook.
- Dependencies: standard C + assert; shared by encoder/disassembler/IR layers.
- Integration role: Canonical opcode/type vocabulary that other IR3 components depend on for legality, printing, and lowering decisions.
- Risks:
- Numeric opcode mapping must stay synchronized with real hardware encoding and decoder XML.
- Many “logical”/macro opcodes coexist with real encoded opcodes; misuse can break encode/decode assumptions.
- Study notes: Treat this file as the ISA taxonomy; when debugging behavior, first confirm category and helper predicate coverage.

## [ir3.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/ir3/ir3.c)
- Purpose: Core IR3 object lifecycle, IR construction/manipulation utilities, shader info collection, and legality helpers.
- Important symbols/configuration:
- Lifecycle/allocation: `ir3_create`, `ir3_destroy`, `ir3_alloc`.
- Resource/perf analysis: `ir3_collect_info`, `ir3_should_double_threadsize`, max-wave calculators.
- CFG/IR builders: block creation/linking, cursor-based insertion, preamble construction (`ir3_create_empty_preamble`).
- SSA/meta helpers: collect/split (`ir3_create_collect`, `ir3_split_dest`), clone, address users, rpt-group support.
- Validation rules: `ir3_valid_flags`, `ir3_valid_immediate`, `ir3_valid_const`, plus opcode abs/neg capability helpers.
- Dependencies: `ir3.h`, `instr-a3xx.h`, shader variant/compiler structs, Mesa util libs (`ralloc`, bitscan, math, half-float).
- Integration role: Central implementation backing most IR3 compiler passes (selection, scheduling, RA prep, lowering).
- Risks:
- Complex gen-specific constraints and heuristics can regress silently if new opcodes/flags are added without updating validation.
- `ir3_get_reg_independent_max_waves` can `exit(1)` for unsupported compute barrier/wave scenarios (hard failure path).
- Alias/register footprint accounting is subtle; mistakes affect occupancy and correctness.
- Study notes: For behavior debugging, read `ir3_collect_info` end-to-end, then `ir3_valid_flags`; those encode most policy.

## [ir3.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/ir3/ir3.h)
- Purpose: Primary IR3 public/internal header defining IR data model, flags, helpers, and builder API.
- Important symbols/configuration:
- Core structs: `ir3`, `ir3_block`, `ir3_instruction`, `ir3_register`, `ir3_info`, `ir3_array`.
- Bitflag enums: `ir3_register_flags`, `ir3_instruction_flags`.
- Barrier model (`barrier_class`/`barrier_conflict`) and sync delay helpers (`is_ss_producer`, `soft_ss_delay`, `soft_sy_delay`).
- Extensive inline predicates (`is_tex`, `is_load`, `is_meta`, etc.) and cursor/builder helpers.
- Macro-generated instruction constructors (`INSTR0..INSTR6`) for category-specific emit APIs.
- Register-mask abstraction (`regmask_t`) for alias/conflict tracking.
- Dependencies: Mesa util headers (`list`, `set`, `bitset`, macros), shader enums, and `instr-a3xx.h`.
- Integration role: Contract layer across nearly all freedreno IR3 passes and backends; most code paths include this.
- Risks:
- Very macro-heavy API: easy to introduce subtle misuse or side effects.
- Hardware assumptions are encoded in many inline helpers; adding new gens/features requires broad synchronized edits.
- Study notes: Learn three pillars first: instruction/register flags, iterator macros, and builder helpers; most pass code reads naturally after that.

## [ir3_a4xx.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/freedreno/ir3/ir3_a4xx.c)
- Purpose: A4xx/A5xx generation-specific lowering/emission for SSBO/image load-store-atomic intrinsics.
- Important symbols/configuration:
- `#define GPU 500`: enables relevant instruction helper set.
- `A4XX_SSBO_CB_BASE(i)`: constant-buffer layout for SSBO metadata.
- Address translation helpers: `byte_offset_to_address`, `get_image_offset`.
- Intrinsic emitters: `emit_intrinsic_load/store_ssbo`, `emit_intrinsic_atomic_ssbo`, image load/store/atomic emitters.
- Dispatch table: `ir3_a4xx_funcs`.
- Dependencies: `ir3_context.h`, `ir3_image.h`, NIR intrinsic/atomic metadata, IR3 builder helpers/macros.
- Integration role: Backend function table used by the IR3 NIR-to-IR lowering path for gen4/5 memory/image operations.
- Risks:
- Gen-specific behavior branches (`gen==4`, `gen>4`, 32/64-bit address mode) are easy to break during refactors.
- Some paths are intentionally limited/assertive (format handling asserts, global atomics unimplemented).
- Barrier metadata on emitted ops is correctness-critical for scheduling and memory ordering.
- Study notes: Track operand conventions carefully (byte offset vs dword offset vs collected coord vectors); most complexity is source packing and opcode-specific operand order.

