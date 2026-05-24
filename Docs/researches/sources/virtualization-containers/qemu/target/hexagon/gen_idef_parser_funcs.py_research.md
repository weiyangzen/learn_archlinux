# Research: sources/virtualization-containers/qemu/target/hexagon/gen_idef_parser_funcs.py

Source group: `group-036698-d22d43464e26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/README`
- **Purpose**: Architecture and implementation map for QEMU Hexagon (v73 scalar + HVX v73), including generator pipeline, packet semantics, and debugging workflow.
- **Important symbols/config**: `fGEN_TCG_<tag>` override mechanism, generated artifacts (`*_generated*.inc`), packet commit model (`gen_start_packet`/`gen_commit_packet`), and HVX pointer-offset handling.
- **Dependencies**: Hexagon archlib imported defs (`*.idef`, `macros.def`, `encode*.def`, `iclass.def`), QEMU TCG, decodetree tooling, Linux-user Hexagon support.
- **Integration role**: Defines the source-of-truth flow from ISA pseudocode -> generated helpers/TCG/decode -> runtime packet semantics.
- **Risks**: High generator complexity; correctness depends on macro conventions and special-case overrides; helper-vs-inline TCG divergence can cause subtle mismatches.
- **Study notes**: Start with `translate.c`, `gen_tcg.h`, `op_helper.c`, then decode generation steps and packet commit data structures.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/arch.c`
- **Purpose**: Runtime architectural helper implementations and lookup tables (CABAC tables, reciprocal/invsqrt support, float exception/rounding handling, bit interleave/deinterleave).
- **Important symbols/config**: `interleave`, `deinterleave`, `conv_round`, `arch_fpop_start/end`, `arch_sf_recip_common`, `arch_sf_invsqrt_common`, `recip_lookup_table`, `invsqrt_lookup_table`.
- **Dependencies**: `softfloat`, `CPUHexagonState`, macro field accessors from `macros.h`, helpers from `fma_emu.h`.
- **Integration role**: Backend math/FP behavior used by generated helpers and instruction emulation paths.
- **Risks**: FP corner-case handling is dense (NaN/Inf/zero/signaling behavior); small changes can break architectural exception flags or rounding semantics.
- **Study notes**: Validate against hardware traces for FP edge cases; verify `pkt_need_commit` interactions in callers.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/arch.h`
- **Purpose**: Public declarations for `arch.c` symbols and tables.
- **Important symbols/config**: extern CABAC/state tables, reciprocal/invsqrt APIs, `arch_fpop_start/end`.
- **Dependencies**: `qemu/int128.h`, softfloat types via included headers in users.
- **Integration role**: Shared interface consumed by helper generation/runtime code.
- **Risks**: ABI drift if signatures change without regenerating/adjusting call sites.
- **Study notes**: Keep declarations synchronized with `arch.c`.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/attribs.h`
- **Purpose**: Declares instruction attribute enum and attribute bitmap lookup.
- **Important symbols/config**: `A_<NAME>` enum via `attribs_def.h.inc`, `opcode_attribs`, `GET_ATTRIB`.
- **Dependencies**: `opcodes.h`, `qemu/bitmap.h`, generated/include-time macro expansion.
- **Integration role**: Central predicate mechanism used in decode, scheduling, legality checks, semantics behavior.
- **Risks**: Attribute index/order stability is critical across generated data.
- **Study notes**: Treat as core metadata interface; most decode logic branches on these bits.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/attribs_def.h.inc`
- **Purpose**: Canonical attribute catalog (memory, control-flow, HVX, implicit reg access, restrictions, notes).
- **Important symbols/config**: sentinel `AA_DUMMY` first and `ZZ_LASTATTRIB` last; many policy attributes (`A_PRIV`, `A_COF`, `A_MEMLIKE`, etc.).
- **Dependencies**: Included by enum and generation code.
- **Integration role**: Semantic taxonomy used by decoder, translator, and generators.
- **Risks**: Reordering can break bitmap assumptions; typo-level issues in descriptions don’t break runtime but can mislead tooling/docs.
- **Study notes**: Useful for understanding packet rules and implicit side effects.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/cpu-param.h`
- **Purpose**: Target memory model constants.
- **Important symbols/config**: `TARGET_PAGE_BITS=16` (64K pages), `TARGET_VIRT_ADDR_SPACE_BITS=32`.
- **Dependencies**: QEMU target config include graph.
- **Integration role**: Defines fundamental address/page assumptions for Hexagon user-mode.
- **Risks**: Mismatch with guest expectations can break MMU/mapping behavior.
- **Study notes**: Small file, high-impact constants.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/cpu-qom.h`
- **Purpose**: QOM-facing CPU type/version definitions.
- **Important symbols/config**: `HexagonVersion`, per-version type names (`TYPE_HEXAGON_CPU_V73`, etc.), `OBJECT_DECLARE_CPU_TYPE`.
- **Dependencies**: QEMU object model (`hw/core/cpu.h`).
- **Integration role**: Versioned CPU model registration and selection path.
- **Risks**: Decode/version gating depends on consistent enum values.
- **Study notes**: Pair with `opcode_supported` in `decode.c`.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/cpu.c`
- **Purpose**: Hexagon CPU class implementation (realize/reset, TB state, dump/debug, GDB registration, model registration).
- **Important symbols/config**: properties `lldb-compat`, `lldb-stack-adjust`, `short-circuit`; `hexagon_get_tb_cpu_state`; `hexagon_cpu_realize`; `hexagon_tcg_ops`.
- **Dependencies**: `cpu.h`, TCG ops, gdbstub callbacks, QOM/device/reset framework.
- **Integration role**: Runtime entrypoint wiring between QEMU core and Hexagon translator/executor.
- **Risks**: Debug-compat paths can hide behavior differences; alignment exception in TB-state path is correctness-critical.
- **Study notes**: Read with `translate.c` and gdbstub for execution/debug lifecycle.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/cpu.h`
- **Purpose**: Core CPU state and target-level constants/limits.
- **Important symbols/config**: `CPUHexagonState` (GPR/preds/HVX/state logs), packet/store limits (`SLOTS_MAX`, `STORES_MAX`, etc.), status flags/macros, `FIELD(TB_FLAGS, IS_TIGHT_LOOP,...)`.
- **Dependencies**: register defs, HVX vector types, QEMU CPU framework.
- **Integration role**: Shared state contract across decode/translate/helpers/gdb/debug.
- **Risks**: Layout changes affect many generated/manual paths; hard user-mode-only guard (`#error` if system emu).
- **Study notes**: Essential reference for packet commit and HVX temp/future register semantics.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/cpu_bits.h`
- **Purpose**: Low-level encoding/exception constants and packet bit helpers.
- **Important symbols/config**: `PCALIGN`, `hex_event`, `hex_cause`, `parse_bits`, `iclass_bits`, `is_packet_end`.
- **Dependencies**: bitops, CPU version defs.
- **Integration role**: Used by decoder and exception raising logic.
- **Risks**: Bitfield interpretation bugs directly corrupt decode boundaries.
- **Study notes**: `parse_bits`/packet-end logic is foundational for packet assembly.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/decode.c`
- **Purpose**: Full packet decode pipeline: decode tree dispatch, extenders, slot assignment, packet reshuffle, conflict detection, loop-end synthesis, disassembly fallback.
- **Important symbols/config**: `decode_packet`, `decode_set_slot_number`, `decode_fill_newvalue_regno`, `decode_shuffle_for_execution`, `opcode_supported`, duplex decode groups.
- **Dependencies**: generated decoders/trans funcs, attributes/opcodes, mmvec extension checks, per-version rev table.
- **Integration role**: Converts encoded words into execution-ready `Packet`/`Insn` structures for translation.
- **Risks**: Reordering logic is subtle (stores/.new/compares/endloop); write-conflict and extender logic are correctness hotspots.
- **Study notes**: Trace packet through each post-decode phase; distinguish `disas_only` from execution decode path.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/decode.h`
- **Purpose**: Public decode API.
- **Important symbols/config**: `decode_packet`, `decode_send_insn_to`, `opcode_supported`.
- **Dependencies**: CPU/Insn/translate types.
- **Integration role**: Interface consumed by translator/disassembler.
- **Risks**: Signature/contract drift with `decode.c`.
- **Study notes**: Minimal header; behavior details live in `decode.c`.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/fma_emu.c`
- **Purpose**: Custom floating-point math emulation utilities (notably high-half multiply/accumulation and rounding behavior).
- **Important symbols/config**: `Accum` struct and normalize/add/sub pipeline, `accum_round_float64`, `internal_mpyhh`, exponent/mantissa helpers.
- **Dependencies**: `softfloat`, `int128`, macro helpers.
- **Integration role**: Supports instructions requiring behavior beyond direct softfloat primitives.
- **Risks**: Numerics are intricate; guard/round/sticky handling and overflow/underflow signaling are easy to regress.
- **Study notes**: Unit-test-like validation against known vectors/hardware is important here.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/fma_emu.h`
- **Purpose**: Declarations for `fma_emu.c`.
- **Important symbols/config**: `float32_getexp_raw`, `infinite_float32`, `internal_mpyhh`.
- **Dependencies**: softfloat types/macros.
- **Integration role**: Shared FP helper interface.
- **Risks**: Header/implementation mismatch could silently break generated helper callers.
- **Study notes**: Keep inline raw-exp helper consistent with float format assumptions.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gdbstub.c`
- **Purpose**: GDB register read/write for scalar + HVX register files.
- **Important symbols/config**: `hexagon_gdb_read_register`, `hexagon_gdb_write_register`, HVX copro callbacks.
- **Dependencies**: QEMU gdbstub helpers, `CPUHexagonState`.
- **Integration role**: Enables debugger interoperability and external state inspection/modification.
- **Risks**: Register numbering/layout must match XML features and LLDB/GDB expectations.
- **Study notes**: Pay attention to aliased `P3_0` packing and little-endian marshaling.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_analyze_funcs.py`
- **Purpose**: Generates per-op `analyze_<tag>` functions that log register read/write behavior for packet analysis.
- **Important symbols/config**: `gen_analyze_func`, `mark_implicit_reads/writes`, HVX helper detection hooks.
- **Dependencies**: `hex_common` tag/reg metadata.
- **Integration role**: Feeds packet short-circuit and commit-prep analysis in translation.
- **Risks**: If register metadata conventions drift, logged dependencies become wrong and packet semantics can break.
- **Study notes**: Generated analysis is as correct as operand naming and metadata extraction.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_decodetree.py`
- **Purpose**: Emits QEMU decodetree input files from ISA encoding metadata.
- **Important symbols/config**: `encs`, operand regexes, `gen_decodetree_file`, mapped-register decode helpers, handling of unused encoding letters.
- **Dependencies**: generated `iset.py`, `hex_common`, QEMU decodetree format.
- **Integration role**: Primary generator for `decode_*_generated` source consumed by compile-time decodetree.
- **Risks**: Regex/encoding assumptions are strict; malformed split fields or width mismatches throw hard failures.
- **Study notes**: Key bridge between ISA table form and QEMU decoder DSL.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_dectree_import.c`
- **Purpose**: Generates `iset.py` (tag, syntax, encoding, class) from imported defs via C preprocessor.
- **Important symbols/config**: `opcode_names`, `opcode_syntax`, `opcode_encodings`, `get_opcode_enc_class`, `gen_iset_table`.
- **Dependencies**: `opcodes` and imported `allidefs.def`/`encode.def`.
- **Integration role**: Step-1 metadata exporter for downstream Python decode generators.
- **Risks**: Missing encodings default path infers HVX by name prefix (`V6_`), which is heuristic.
- **Study notes**: This file defines the canonical intermediate metadata shape.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_helper_funcs.py`
- **Purpose**: Generates C helper function bodies (`HELPER(tag)`) from instruction semantics.
- **Important symbols/config**: `gen_helper_function`, skip filters (`A_PRIV`, `A_GUEST`, FPOP, diag, idef-parser path), slot/EA handling.
- **Dependencies**: `hex_common`, semantics metadata, `arch_fpop_start` for FPOP elsewhere.
- **Integration role**: Produces runtime helper implementations invoked by TCG-generated calls.
- **Risks**: Filtering rules decide coverage; missing/incorrect skip policy can misroute instructions.
- **Study notes**: Compare with `gen_helper_protos.py` and `gen_tcg_funcs.py` to track full call chain.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_helper_protos.py`
- **Purpose**: Generates `DEF_HELPER*` declarations for instruction helpers.
- **Important symbols/config**: `gen_helper_prototype`, `DEF_HELPER_FLAGS_*` with `TCG_CALL_NO_RWG_SE` optimization.
- **Dependencies**: `hex_common` argument typing and helper policy.
- **Integration role**: Compile-time declaration layer matching generated helper implementations/calls.
- **Risks**: Prototype mismatch causes hard compile/runtime issues; env-side-effect flagging must be correct.
- **Study notes**: Side-effect flags are performance-sensitive and correctness-sensitive.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_idef_parser_funcs.py`
- **Purpose**: Generates idef-parser input describing instruction semantics in parser-specific form.
- **Important symbols/config**: extensive skip list for unsupported/problematic instructions, emitted signatures with `in` qualifiers.
- **Dependencies**: `hex_common`, semantics/macros.
- **Integration role**: Alternate codegen path for parser-driven emitter workflow.
- **Risks**: Large manual exclusion list can stale as ISA evolves; behavior gaps may persist unnoticed.
- **Study notes**: This file encodes practical parser limitations and known incompatibilities.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_op_attribs.py`
- **Purpose**: Emits opcode-to-attribute mappings.
- **Important symbols/config**: `OP_ATTRIB(tag, ATTRIBS(...))`.
- **Dependencies**: `hex_common` attribute calculation.
- **Integration role**: Generated metadata used by attribute bitmaps/queries.
- **Risks**: Wrong attribute derivation propagates broadly into decode/translation policy.
- **Study notes**: Simple generator, high leverage.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_opcodes_def.py`
- **Purpose**: Emits opcode enumeration entries.
- **Important symbols/config**: `OPCODE(tag),`.
- **Dependencies**: `hex_common.tags`.
- **Integration role**: Canonical opcode list source for downstream generated headers.
- **Risks**: Ordering changes can affect many tables indexed by opcode.
- **Study notes**: Keep generation deterministic and consistent across pipeline.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_printinsn.py`
- **Purpose**: Generates disassembly print-format metadata per instruction.
- **Important symbols/config**: `regprinter`, `spacify`, immediate-extension marker logic, `DEF_PRINTINFO` / `DEF_VECX_PRINTINFO`.
- **Dependencies**: `hex_common` syntax/semantics regexes and attributes.
- **Integration role**: Powers instruction string formatting for logs/disassembly.
- **Risks**: Formatting heuristics (spacing, immediate markers) can drift from assembler expectations.
- **Study notes**: Helpful for debug readability; not just cosmetic when matching tools.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_semantics.c`
- **Purpose**: C-preprocessor-based exporter producing normalized semantics/attributes/macro-attrib records.
- **Important symbols/config**: emits `SEMANTICS`, `ATTRIBUTES`, `MACROATTRIB` records from imported defs.
- **Dependencies**: imported archlib defs (`allidefs.def`, `macros.def`, `allext_macros.def`).
- **Integration role**: First-step semantic extraction feeding Python generators.
- **Risks**: Preprocessor/stringization quirks can alter emitted semantics text.
- **Study notes**: Foundational stage; if this output is wrong, all later generated files are wrong.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_tcg.h`
- **Purpose**: Massive hand-tuned override layer (`fGEN_TCG_*`) replacing generic helper calls with direct/specialized TCG.
- **Important symbols/config**: load/store addressing macros, packet-sensitive ops, control-flow generation helpers, FP helper wiring, complex instruction special-cases.
- **Dependencies**: translator helpers/macros, TCG ops, runtime state conventions.
- **Integration role**: Critical performance and correctness customization layer atop auto-generated translators.
- **Risks**: Very high complexity; macro misuse can silently change semantics. File contains heavy special-casing and many instruction-family conventions.
- **Study notes**: Read together with generated `tcg_funcs_generated.c.inc` and `translate.c`; this is where most nontrivial overrides live.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_tcg_funcs.py`
- **Purpose**: Generates per-instruction `generate_<tag>` translator functions.
- **Important symbols/config**: chooses among idef-emitter path, inline `fGEN_TCG_<tag>` path, or `gen_helper_<tag>` call path; emits operand declarations and writeback.
- **Dependencies**: `hex_common`, generated helper prototypes, `gen_tcg.h` override macros.
- **Integration role**: Main glue from decoded instruction to emitted TCG/helper call.
- **Risks**: Decision logic (`skip_qemu_helper`, idef flags, FPOP behavior) must align with helper availability and semantics.
- **Study notes**: Core generation stage for translator bodies.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_tcg_hvx.h`
- **Purpose**: HVX-focused TCG override macros (vector ops, compares, moves, predication, loads/stores, histogram behavior).
- **Important symbols/config**: `fGEN_TCG_V6_*` macros, `assert_vhist_tmp`, extensive gvec-based implementations.
- **Dependencies**: TCG gvec ops, `CPUHexagonState` offsets, packet pre/post-commit context.
- **Integration role**: Specialized fast/accurate HVX translation support complementary to generic generation.
- **Risks**: Macro-heavy and error-prone. Notable study risk: predicated vector load helper macro arguments appear order-sensitive and should be audited carefully; typo-level issues (`SHORTCYDE`) also warrant review.
- **Study notes**: Audit pre-commit vs commit-time behavior and mask handling first; HVX correctness depends on this layer.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/gen_trans_funcs.py`
- **Purpose**: Generates `trans_<tag>` functions mapping decoded fields to `Insn` struct fields.
- **Important symbols/config**: writes `opcode`, `regno[]`, immediate fields (with `shift_left`/extension awareness), `new_read_idx`, destination metadata, predicate-dest flag.
- **Dependencies**: `iset`, `hex_common`, decodetree-generated arg structs.
- **Integration role**: Bridge between decodetree decode results and internal instruction representation.
- **Risks**: Wrong dest/newvalue metadata breaks packet dependency and conflict logic.
- **Study notes**: Critical to `.new` resolution and write-conflict checks in `decode.c`.

