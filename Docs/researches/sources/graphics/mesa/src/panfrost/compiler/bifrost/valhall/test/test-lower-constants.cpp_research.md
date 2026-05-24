# Research: sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-lower-constants.cpp

Source group: `group-021726-d51df545249f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/assembler-cases.txt`
- **Purpose:** Golden positive corpus mapping 64-bit Valhall instruction encodings (little-endian hex bytes) to canonical assembly text.
- **Important symbols/config:** Exercises many opcode families and modifiers: ALU (`FADD`, `FMA`, `IADD`), control flow (`BRANCHZ`, `RECONVERGE`, `END`), memory/message ops (`LOAD/STORE`, `LD_VAR`, `TEX_FETCH`, atomics), FAU/uniform forms, waits/flow flags, swizzles/lanes, conversion ops, and arch-sensitive forms.
- **Dependencies:** Consumed by assembler/disassembler validation utilities (notably the disassembler test program in this directory).
- **Integration role:** Acts as regression lock for encoding/decoding correctness and textual syntax stability across compiler/ISA changes.
- **Risks:** Drift when opcode tables or syntax evolve; duplicated/near-duplicate lines can hide coverage gaps; file is large and manually curated, so accidental formatting/spacing issues can break parsers.
- **Study notes:** Treat as “spec by examples”; cluster by opcode family to understand operand encoding patterns (FAU page bits, wait flags, swizzle fields, flow bits).

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/meson.build`
- **Purpose:** Defines the `valhall_tests` gtest executable and registers it in Meson test suite `panfrost`.
- **Important symbols/config:** Sources include transform/pass tests (`test-add-imm`, `test-lower-isel`, `test-lower-constants`, `test-mark-last`, `test-merge-flow`, `test-insert-flow`, `test-packing`, `test-validate-fau`); `protocol: 'gtest'`; hidden symbol visibility.
- **Dependencies:** `idep_gtest`, `idep_nir`, generated opcode/builder/enums deps, and links against `libpanfrost_compiler`.
- **Integration role:** Build-system entry point that turns unit tests into CI-executable binaries.
- **Risks:** Missing new test files here means silent non-execution; dependency changes in compiler internals can break linkage.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/negative-cases.txt`
- **Purpose:** Negative syntax/validation corpus of assembly lines expected to fail parsing/validation.
- **Important symbols/config:** Covers malformed instruction syntax, illegal flow flag combinations, FAU rules (single 64-bit uniform slot, uniform+constant budget), special immediate constraints, and staging register alignment constraints.
- **Dependencies:** Used by assembler-side negative test harness (not shown here) to assert robust rejection behavior.
- **Integration role:** Guards diagnostics and legality checks so invalid programs are rejected consistently.
- **Risks:** Error expectations are implicit (only input listed), so parser behavior may change without fine-grained assertion on reason/location; duplicate lines appear, reducing unique coverage density.
- **Study notes:** Read comments as normative constraints for Valhall FAU and message operand legality.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-add-imm.cpp`
- **Purpose:** Unit-tests `va_fuse_add_imm` transformation that rewrites add-with-immediate patterns to dedicated `*_IMM` instructions when legal.
- **Important symbols/config:** `add_imm()` pass runner over all instructions; `CASE/NEGCASE`; checks commutativity, disallowing unsupported modifiers/swizzles/clamp/rounding, handling multiple integer vector widths (`i32/v2i16/v4i8`) and fp16/fp32.
- **Dependencies:** `bi_builder.h`, `bi_test.h` (`INSTRUCTION_CASE`), `va_compiler.h`, gtest, ralloc context lifecycle.
- **Integration role:** Verifies late lowering/fusion legality and prevents over-aggressive rewrites that would produce illegal encodings.
- **Risks:** Test names include typo (`Commutativty`), but functional risk is mainly missed edge cases for new opcode variants or round-mode rules.
- **Study notes:** Good map of canonical “must fuse” vs “must not fuse” conditions for add-immediate lowering.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-disassembler.c`
- **Purpose:** Standalone harness that reads hex+asm case lines, disassembles binary via `va_disasm_instr`, and compares textual output.
- **Important symbols/config:** `parse_nibble`, `parse_hex` assume fixed `8 bytes * "hh "` format; skips first 27 chars to locate expected asm text; reports pass/fail counts and returns nonzero on failures.
- **Dependencies:** C stdlib I/O/string, `open_memstream`, and `disassemble.h` (`va_disasm_instr`).
- **Integration role:** Golden-output checker for disassembler correctness against case files.
- **Risks:** Fragile fixed-width parsing (format deviations, uppercase hex handling not explicit); minimal input validation beyond line length.
- **Study notes:** If extending case format, update parser constants (`28`, `27`) first.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-insert-flow.cpp`
- **Purpose:** Tests `va_insert_flow_control_nops`, which inserts/normalizes NOP flow markers required by Valhall scheduling/flow constraints.
- **Important symbols/config:** `CASE` builds shader twice (before/after pass) and asserts structural equality; `flow(f)` sets `VA_FLOW_*` on inserted NOPs; covers fragment/vertex/kernel stages, waits (`WAIT0/WAIT2/WAIT0126`), discard/reconverge/end, barriers, texture/ldvar/ldattr/tile ops, CFG diamond case.
- **Dependencies:** Builder/test infra, `va_compiler.h`, `valhall_enums.h`, gtest.
- **Integration role:** Validates pass correctness for hazard and control-flow sequencing in compiled shaders.
- **Risks:** Complex control/data hazard interactions can regress subtly; tests are pattern-based and may miss multi-block corner cases with new message types.
- **Study notes:** The diamond CFG and `BarrierBug` tests are high-value references for non-local flow insertion behavior.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-lower-constants.cpp`
- **Purpose:** Tests `va_lower_constants` conversion of immediates into legal LUT/byte/half or immediate-add forms under Valhall constraints.
- **Important symbols/config:** Local pass runner with `_mesa_hash_table_u64_create/destroy` stats; validates float32/float16 mapping, negation handling, sign/zero extension policy for compare operands, tricky fp16 negatives, mkvec swizzle restrictions.
- **Dependencies:** Builder/test infra, Mesa hash table utilities, `va_compiler.h`, gtest.
- **Integration role:** Protects constant legalization so later packing/validation stages receive encodable operands.
- **Risks:** LUT index assumptions are architecture-specific and brittle if LUT tables change; integer extension semantics are easy regression points.
- **Study notes:** This file effectively documents legality heuristics for converting raw constants to FAU-compatible forms.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-lower-isel.cpp`
- **Purpose:** Tests `va_lower_isel` instruction-selection lowering from higher-level BI ops to Valhall-native forms.
- **Important symbols/config:** Rewrites include jump→branchz/branchzi, integer `csel` typing normalization (`i32/v2i16` to unsigned/signed variants), non-bit mux lowering to `csel`, `fadd_rscale` → `fma_rscale(..., 1.0, ...)`; `NEGCASE` asserts unchanged ops.
- **Dependencies:** Builder/test infra, `va_compiler.h`, gtest.
- **Integration role:** Ensures pre-pack IR is in encodable opcode set and avoids unsupported pseudo-op leakage.
- **Risks:** Lowering correctness depends on preserving semantics across signedness/compare modes; vector/int8 mux exceptions are explicit fragility points.
- **Study notes:** Useful quick reference for which pseudo-ops remain legal vs must be canonicalized.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-mark-last.cpp`
- **Purpose:** Tests `va_mark_last`, which sets source `discard` markers on last uses (liveness/scoreboard hinting).
- **Important symbols/config:** `strip_discard` clears all pre-existing discard bits before pass; macros `R/DR`; cases cover same src/dst reuse, staging registers, async/message interactions, 64-bit paired registers, blend descriptor behavior, and branching CFG.
- **Dependencies:** Builder/test infra, `va_compiler.h`, `valhall_enums.h`, gtest.
- **Integration role:** Validates correctness of last-use annotation consumed by scheduling/packing and hazard handling.
- **Risks:** Cross-block liveness and staging-pair semantics are subtle; incorrect marking can cause hazards or missed optimizations.
- **Study notes:** `ControlFlowAllFeatures` is the densest scenario for understanding interactions between flow, staging, and liveness.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-merge-flow.cpp`
- **Purpose:** Tests `va_merge_flow`, which moves/combines standalone flow NOPs into nearby instructions and removes redundant waits/discards.
- **Important symbols/config:** `CASE/NEGCASE`; stage fixed to fragment; verifies `END`, `RECONVERGE`, wait merging (`WAIT0/WAIT2/WAIT0126`), discard motion, occluded waits, useless wait deletion, message-boundary constraints, and terminal barrier preservation.
- **Dependencies:** Builder/test infra, `va_compiler.h`, `valhall_enums.h`, gtest.
- **Integration role:** Canonicalizes flow annotations for cleaner, legal final instruction streams.
- **Risks:** Over-aggressive movement across message-producing instructions can break correctness; pass must respect synchronization semantics.
- **Study notes:** `CantMoveWaitPastMessage` and `PreserveTerminalBarriers` are key safety invariants.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-packing.cpp`
- **Purpose:** Golden-value tests for `va_pack_instr` bit-level encoding of BI instructions into 64-bit Valhall machine words.
- **Important symbols/config:** `CASE_ARCH` allows per-arch expected encodings (notably differences for arch 10/11/14); broad opcode coverage including moves, ALU, immediates, compares, conversions, branches, blend, texture/var loads, memory store flags, FAU page1, tile ops, rounding variants.
- **Dependencies:** Builder/test infra, `va_compiler.h`, gtest, `PRIx64` formatting.
- **Integration role:** Primary regression net for assembler backend encoding correctness and architecture-version conditionals.
- **Risks:** Highly brittle to intentional encoding-table updates; expected constants must be updated exactly, otherwise high churn in failures.
- **Study notes:** Treat as executable encoding spec; arch-conditional cases pinpoint where ISA revisions changed field layout.

## FILE: `sources/graphics/mesa/src/panfrost/compiler/bifrost/valhall/test/test-validate-fau.cpp`
- **Purpose:** Tests `va_validate_fau` operand legality checks for FAU/uniform/special-immediate usage.
- **Important symbols/config:** Asserts rules for single 64-bit uniform slot, combined uniform+constant 64-bit budget, disallowing uniform+special immediate mixes in non-default mode, one-special-immediate limit, and message-instruction specific FAU constraints.
- **Dependencies:** Builder/test infra, `va_compiler.h`, gtest.
- **Integration role:** Front-line validator preventing illegal operand combinations before packing/emission.
- **Risks:** Validator drift from hardware rules can accept illegal code or reject legal code; crafted regression case documents a historically tricky false-positive.
- **Study notes:** This file is the clearest concentrated statement of Valhall FAU legality policy in test form.

