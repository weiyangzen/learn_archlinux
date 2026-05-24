# Research: sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_lower_split_64bit.c

Source group: `group-021724-72ea4a4a51fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/ISA.xml`

- **Purpose:** Canonical Valhall ISA schema: immediates LUT, enums, and instruction/group encodings used to generate assembler/disassembler/compiler tables.
- **Important symbols/config:**  
  - `<lut name="Immediates">` defines inline constants available through FAU/immediate paths.  
  - Core enums (`Flow`, FAU special pages, swizzles/lanes, round/clamp/condition/result types, texture/memory/atomic modes).  
  - `<ins>`/`<group>` define opcode bitfields (`start`, `mask`, secondary opcode slices), operand kinds (`src`, `sr`, `imm`), and modifier fields.
- **Dependencies:** Parsed by `valhall_parse_isa` and consumed by Python generators (`asm.py`, `disasm.py`, codegen scripts in Meson targets).
- **Integration role:** Single source of truth for encoding/decoding and for C-side opcode/enums artifacts used by Valhall backend passes.
- **Risks:** Any schema drift breaks assembler/disassembler parity; “removed on v11” entries require arch-aware handling; many reserved encodings demand strict validation.
- **Study notes:** Track flow semantics (`wait*`, `reconverge`, `discard`, `end`) and FAU page rules first; they drive multiple backend correctness passes.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/asm.py`

- **Purpose:** Text assembler from Valhall assembly syntax to 64-bit encoded instructions.
- **Important symbols/config:**  
  - `parse_asm()` main pipeline: mnemonic resolution, operands/modifiers parsing, source/dest/immediate encoding, opcode emission.  
  - `FAUState` enforces FAU page/slot/word constraints (message vs non-message limits).  
  - `encode_source`, `encode_dest`, `parse_int`, `die/die_if`.
- **Dependencies:** Uses `valhall_parse_isa(ISA.xml)` output (`instructions`, `immediates`, `enums`); CLI packs via `struct.pack('<Q', ...)`.
- **Integration role:** Developer/test tool and oracle for assembly testcases; validates many hardware encoding constraints early.
- **Risks:** Ambiguous mnemonic handling exits directly; some error paths are strict and syntax-sensitive; FAU overflow/page mismatch errors are easy to trigger.
- **Study notes:** Read staging register handling and swizzle/default-identity logic carefully; these are common failure points in authored test asm.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/disasm.py`

- **Purpose:** Code generator that emits C disassembler implementation from ISA XML using Mako templates.
- **Important symbols/config:**  
  - Template emits enum string tables, immediate table, source/dest printers, instruction decode switch tree.  
  - `OpBucket` builds hierarchical opcode decode from subcodes.  
  - `is_branch()` special-cases `BRANCHZ/BRANCHZI` for display spacing.
- **Dependencies:** `valhall_parse_isa`, `mako.template`, `mako.exceptions`.
- **Integration role:** Produces `valhall_disasm.c` used by static lib and tests; keeps disassembly synchronized with XML.
- **Risks:** Template/codegen mismatch can silently format wrong modifiers; opcode tree assumptions rely on non-conflicting ISA subcode structure.
- **Study notes:** `print_instr` template macro is central: it defines rendering order, implicit defaults, staging formatting, and immediate sign extension display.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/disassemble.h`

- **Purpose:** Public header for Valhall disassembly entry points.
- **Important symbols/config:** `va_disasm_instr(FILE*, uint64_t)` and `disassemble_valhall(FILE*, const void*, size_t, bool)`.
- **Dependencies:** Standard C headers only.
- **Integration role:** Interface boundary between generated disassembler C and callers/tests.
- **Risks:** Minimal; ABI changes here require coordinated updates in generator/test callers.
- **Study notes:** Keep this stable; behavior differences should live in generated `.c`, not API.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/meson.build`

- **Purpose:** Build wiring for Valhall generated sources and tests.
- **Important symbols/config:**  
  - `custom_target` for `valhall.c`, `valhall_enums.h`, `valhall_disasm.c` from XML+Python scripts.  
  - `libpanfrost_valhall_disasm` static library.  
  - `with_tests` gates `valhall_disasm` and `valhall_asm` tests.
- **Dependencies:** Meson, Python toolchain, generated-file dependencies on `valhall.py`.
- **Integration role:** Ensures ISA-driven regeneration and test execution in Panfrost pipeline.
- **Risks:** Stale generated outputs if dependency lists are incomplete; test coverage only active when `with_tests=true`.
- **Study notes:** For ISA changes, confirm all dependent generators are in target inputs/depend_files.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test-assembly.py`

- **Purpose:** Positive/negative assembler validation harness.
- **Important symbols/config:**  
  - `positive_test(machine, assembly)` compares `parse_asm` output against expected bytes.  
  - `negative_test` expects exceptions for invalid assembly.  
  - Input format: machine and asm separated by four spaces.
- **Dependencies:** Imports `parse_asm`, `ParseError` from `asm.py`, plus `struct`.
- **Integration role:** Regression safety for assembler behavior and error handling.
- **Risks:** Catches broad `Exception` in negatives (can hide unexpected failure classes); case-file formatting is strict.
- **Study notes:** Useful first stop when touching parser, FAU rules, operand/modifier syntax.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_compiler.h`

- **Purpose:** Valhall backend pass API surface and shared helpers.
- **Important symbols/config:**  
  - Pass declarations: validation, constant lowering, isel lowering, slot/flow insertion+merge, mark-last, pack, HSR info gather.  
  - `va_fau_page()` and `va_select_fau_page()` helper logic for FAU encoding.  
  - `struct va_stats` for per-pipe/instruction stats.
- **Dependencies:** `compiler.h`, `valhall.h`, Panfrost IR types (`bi_*`, `pan_shader_info`).
- **Integration role:** Contract tying together Valhall lowering/scheduling/final-pack passes.
- **Risks:** Inline FAU-page mapping must match ISA FAU special page enum layout exactly.
- **Study notes:** This header is the pass ordering map; good anchor for understanding backend pipeline phases.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_gather_hsr_info.c`

- **Purpose:** Collect fragment-shader HSR (hidden surface removal / fragment behavior) metadata from NIR and BIR.
- **Important symbols/config:**  
  - NIR pass checks `nir_intrinsic_load_sample_mask_in` (`rasterizer_coverage_read`).  
  - BIR walk tracks `LD_TILE/ST_TILE/BLEND`, varying loads, `ATEST`, `ZS_EMIT`, and `flow` waits.
  - Sets `info->fs.hsr.*` flags like centroid interpolation and ordering hazards before ATEST/ZS_EMIT.
- **Dependencies:** NIR intrinsic pass APIs, Valhall enums/opcodes, `bi_context`.
- **Integration role:** Feeds shader metadata used downstream by driver/runtime decisions.
- **Risks:** Opcode list must stay updated as IR op variants evolve; logic is fragment-stage specific.
- **Study notes:** Pay attention to pre-ATEST/pre-ZS_EMIT hazard flags; they encode ordering-sensitive behavior.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_insert_flow.c`

- **Purpose:** Compute dependency waits/discard/end/reconverge flow and insert NOPs carrying required flow control.
- **Important symbols/config:**  
  - Scoreboard model (`bi_scoreboard_state`) tracks pending slot writes, varying hidden state, memory hazards.  
  - `bi_set_dependencies` encodes RAW/WAW + serialized memory/varying/barrier behavior.  
  - `va_assign_scoreboard` forward dataflow over CFG; `va_insert_flow_control_nops` inserts waits/discards/end/reconverge markers.
- **Dependencies:** RA/scheduled IR, helper-liveness analysis, opcode/message properties, debug flags.
- **Integration role:** Correctness-critical synchronization pass before flow-merge and final packing.
- **Risks:** Conservative serialization can hurt perf; barrier workaround behavior is hardware/driver-observed and fragile; divergence/reconverge handling is subtle.
- **Study notes:** Understand this with `va_merge_flow.c` together: this pass prioritizes correctness via extra NOPs.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_lower_constants.c`

- **Purpose:** Lower IR constants into encodable forms: LUT immediates, FAU uniforms, or synthesized moves.
- **Important symbols/config:**  
  - Lookup helpers: `va_lut_index_32/16/8`, FP16 demotion, extension checks, swizzle resolution.  
  - `va_move_const_to_fau` manages push-constant/FAU uniform allocation with capacity checks.  
  - `va_lower_constants` rewrites constant sources; `va_count_constants` builds frequency map for FAU promotion thresholds.
- **Dependencies:** `valhall_immediates`, builder ops (`bi_iadd_imm_i32`), hash table utilities, source-info metadata.
- **Integration role:** Makes constants legal and cheaper before final encode, balancing LUT/FAU/register costs.
- **Risks:** Swizzle/lane interpretation errors can mis-materialize values; FAU budget exhaustion falls back to extra MOV-like ops.
- **Study notes:** This is key for code quality/perf on Valhall due to strict immediate availability.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_lower_isel.c`

- **Purpose:** Late Valhall-specific instruction-selection lowering and opcode normalization.
- **Important symbols/config:**  
  - Rewrites compares to `*_OR` forms with zero accumulator.  
  - Converts generic/placeholder ops (`JUMP`, `CSEL_I*`, atomics variants, mux/csel transform opportunities).  
  - Handles special lowers like `FADD_RSCALE_F32 -> FMA_RSCALE_F32`.
- **Dependencies:** BI builder helpers and opcode mutation utilities.
- **Integration role:** Ensures emitted IR uses encodable Valhall forms expected by packer and later passes.
- **Risks:** Branch lowering split (`branch_target` vs indirect form) is subtle; atomic SR-count semantics depend on special-cased reader logic.
- **Study notes:** Good map of “semantic IR op” to “hardware-shaped op” transitions.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_lower_split_64bit.c`

- **Purpose:** Convert split 64-bit sources into collect/split patterns so Valhall register-pair constraints are satisfiable post-RA.
- **Important symbols/config:**  
  - `lower_split_src` inserts `collect_i32` + `split_i32` around problematic source pairs.  
  - Skips already valid FAU pair patterns and preexisting split/collect-compatible producers.
- **Dependencies:** SSA producer LUT, source-size metadata (`va_src_info`), builder insertion.
- **Integration role:** Structural legalization pass bridging Bifrost-style split addressing and Valhall contiguous pair requirements.
- **Risks:** Extra temporaries/instructions may affect register pressure/perf; correctness depends on detecting safe already-split patterns.
- **Study notes:** Pair with `va_pack.c` pair-validation assertions to see why this pass is mandatory.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_mark_last.c`

- **Purpose:** Mark register sources with discard/last-use flags for Valhall, respecting async staging-read hazards.
- **Important symbols/config:**  
  - Uses post-RA liveness + custom scoreboard-read analysis (`va_analyze_scoreboard_reads`).  
  - `scoreboard_update` clears pending staging reads on waited slots.  
  - Unmarks discards for staging/pending async reads and for partial 64-bit pair cases.
- **Dependencies:** liveness analysis APIs, scoreboard state on blocks, flow semantics.
- **Integration role:** Enables hardware register write elision safely.
- **Risks:** Incorrect discard marking can corrupt values with async/staging timing; pair handling is intentionally conservative.
- **Study notes:** This pass is correctness-critical micro-optimization; read with async slot/wait rules in `va_insert_flow.c`.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_merge_flow.c`

- **Purpose:** Remove flow-control NOPs by merging flow modifiers into nearby instructions within each block.
- **Important symbols/config:**  
  - `merge_end_reconverge`, `merge_waits`, `merge_resource_waits`, `merge_discard`.  
  - Wait union logic handles `wait0126`/`wait` specially versus slot-bit waits.
- **Dependencies:** Prior NOP insertion pass and flow enum semantics.
- **Integration role:** Post-correctness cleanup to reduce instruction count/NOP overhead.
- **Risks:** Movement heuristics trade correctness-safe conservatism vs performance; intentionally local (intra-block) and may miss cross-block opportunities.
- **Study notes:** Design choice is “correct first, then local compaction”; complements `va_insert_flow_control_nops`.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_optimize.c`

- **Purpose:** Valhall-specific peephole/forward optimizations after main lowering.
- **Important symbols/config:**  
  - Immediate fusion (`va_fuse_add_imm`, `va_lower_mov_imm`) into `*_IMM` ops.  
  - Compare/logical fusion (`va_fuse_cmp`) turning shift-based boolean composition into `FCMP/ICMP *_AND/OR` forms.  
  - Replicate-widen propagation from vector constructors/conversions.
- **Dependencies:** Opcode maps, SSA producer/use tracking (`lut`, `uses`, `multiple`), builder transforms.
- **Integration role:** Reduces instruction count and improves encoding quality without major IR reshaping.
- **Risks:** Pattern matching is strict; wrong assumptions on swizzle/result-type/sign can miscompile.
- **Study notes:** Forward pass iterates to fixpoint; inspect this when compare chains look unexpectedly long.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/va_pack.c`

- **Purpose:** Final Valhall machine-code emitter: validates IR invariants, packs bitfields, lowers branches/blend-call glue, appends padded binary.
- **Important symbols/config:**  
  - Core packers: `va_pack_src/dest`, swizzle/widen/format/atomic pack helpers, `va_pack_alu`, `va_pack_instr`.  
  - Strong invariant checks via `invalid_instruction`/`pack_assert`, including 64-bit register-pair rules.  
  - Late lowerings: `va_lower_branch_target`, `va_lower_blend`; final emission padding/alignment.
- **Dependencies:** `valhall_opcodes` metadata, enums, builder helpers, util dynarray, shader stage/input flags, arch version.
- **Integration role:** Terminal backend stage converting scheduled+RA’d IR to wire-format instruction stream.
- **Risks:** Any mismatch with ISA metadata or earlier legalization causes hard assertion/UNREACHABLE; branch-offset and special-case encodings are sensitive.
- **Study notes:** This is the best place to debug “invalid instruction” failures because it encodes all backend assumptions explicitly.

