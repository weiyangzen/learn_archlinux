# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_binsl_b.c

Source group: `group-036935-c991a54ab770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [test_msa_binsl_b.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_binsl_b.c)
- Purpose: Validates MIPS MSA `BINSL.B` behavior against a fixed 128-bit golden vector table.
- Important symbols/configuration: `TEST_COUNT_TOTAL = pattern^2 + 3*random^2`; metadata strings (`"MSA"`, `"Bit Move"`, `"BINSL.B"`); `b128_expect` (golden outputs); calls `do_msa_BINSL_B`, `do_msa_BINSL_B__DDT`, `do_msa_BINSL_B__DSD`.
- Dependencies: `wrappers_msa.h` (instruction wrappers), `test_inputs_128.h` (`b128_pattern`, `b128_random`, input counts), `test_utils_128.h` (`reset_msa_registers`, `check_results_128`), plus `gettimeofday`.
- Integration role: One leaf test binary in QEMU TCG MIPS MSA bit-move suite; reports pass/fail through `check_results_128` return code.
- Risks: Heavy hardcoded expectations are brittle and hard to audit; correctness depends on wrapper variants (DDT/DSD semantics not visible here); near-identical file structure invites copy/paste divergence.
- Study notes: Baseline first 64 entries mirror canonical bit patterns; later random-driven blocks exercise nontrivial bit-insert behavior and wrapper operand/destination forms.

## [test_msa_binsl_d.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_binsl_d.c)
- Purpose: Golden-result test for `BINSL.D` (doubleword lane variant).
- Important symbols/configuration: Same harness skeleton as `BINSL.B`, with instruction-specific wrappers `do_msa_BINSL_D*` and distinct `b128_expect`.
- Dependencies: Same shared MSA wrapper/input/util headers.
- Integration role: Confirms lane-width-specific semantics for the `BINSL` family, complementing `.B/.H/.W` coverage.
- Risks: If generator logic changed, this table may become stale without obvious traceability; no inline derivation comments for expected values.
- Study notes: Compare with `.B/.H/.W` siblings to isolate lane-size effects; the repeated tail values indicate stabilization across some random-wrapper combinations.

## [test_msa_binsl_h.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_binsl_h.c)
- Purpose: Verifies `BINSL.H` results for pattern/random cross-products and wrapper variants.
- Important symbols/configuration: `instruction_name = "BINSL.H"`; wrappers `do_msa_BINSL_H`, `__DDT`, `__DSD`; fixed-size `b128_result`/`b128_expect`.
- Dependencies: Same triad of shared test headers.
- Integration role: Middle-lane (`H`) checkpoint within full BINSL width matrix.
- Risks: Duplication with other width files raises maintenance cost; regression localization may require manual diffing of large literal arrays.
- Study notes: Expected array structure is segmented by input regime (pattern×pattern, random×random regular, random×random DDT, random×random DSD).

## [test_msa_binsl_w.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_binsl_w.c)
- Purpose: Tests `BINSL.W` instruction execution and expected output matching.
- Important symbols/configuration: `do_msa_BINSL_W*` wrapper family; same `TEST_COUNT_TOTAL` formula and timing/reporting flow.
- Dependencies: Shared MSA test harness headers and libc timing/types.
- Integration role: Completes `BINSL` width coverage for word lanes.
- Risks: Runtime measurement is collected but not used for correctness; large constants can hide accidental edit errors.
- Study notes: Useful reference when checking whether a bug is width-specific (`W`) or generic across BINSL implementations.

## [test_msa_binsr_b.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_binsr_b.c)
- Purpose: Validates `BINSR.B` (bit insert right, byte lanes) with deterministic expected vectors.
- Important symbols/configuration: Wrapper calls `do_msa_BINSR_B`, `__DDT`, `__DSD`; same loop partitioning and result indexing scheme.
- Dependencies: Same shared headers and utility flow as BINSL tests.
- Integration role: Starts BINSR family coverage analogous to BINSL structure.
- Risks: Semantic confusion between BINSL/BINSR is easy due to near-identical harness code; only data table differs materially.
- Study notes: Compare expected deltas vs `BINSL.B` to understand left-vs-right insertion behavior without reading ISA pseudocode.

## [test_msa_binsr_d.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_binsr_d.c)
- Purpose: Golden test for `BINSR.D`.
- Important symbols/configuration: Instruction tag `"BINSR.D"`; wrappers `do_msa_BINSR_D*`; shared count/index formula.
- Dependencies: Same wrapper/input/util headers.
- Integration role: Doubleword variant in BINSR width matrix.
- Risks: Lack of abstraction means any indexing bug would need patching across many files; table provenance is not embedded.
- Study notes: Tail regions contain many repeated values, likely reflecting destination-form wrapper behavior convergence.

## [test_msa_binsr_h.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_binsr_h.c)
- Purpose: Checks `BINSR.H` correctness across deterministic and random input combinations.
- Important symbols/configuration: Wrapper trio `do_msa_BINSR_H`, `__DDT`, `__DSD`; `check_results_128` as single verdict gate.
- Dependencies: Common MSA test harness components.
- Integration role: Halfword lane coverage for BINSR.
- Risks: Manual expected tables are difficult to review for subtle transposition mistakes; no per-case labeling beyond sparse index comments.
- Study notes: First 64 entries follow shared pattern-pair baseline seen across multiple bit-move tests, aiding sanity checks.

## [test_msa_binsr_w.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_binsr_w.c)
- Purpose: Verifies `BINSR.W` implementation output against golden vectors.
- Important symbols/configuration: `instruction_name = "BINSR.W"`; wrappers `do_msa_BINSR_W*`; identical timing and result-check scaffold.
- Dependencies: Same shared headers.
- Integration role: Final width-specific BINSR conformance test.
- Risks: Cross-file consistency relies on manual synchronization; changes in input-set sizes must match hardcoded expected table length.
- Study notes: Good companion to `BINSR.D` when triaging potential word-vs-doubleword shift/insert mask bugs.

## [test_msa_bmnz_v.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_bmnz_v.c)
- Purpose: Tests vector bit-move-not-zero select behavior for `BMNZ.V`.
- Important symbols/configuration: Wrappers `do_msa_BMNZ_V`, `__DDT`, `__DSD`; same 4-phase execution blocks; instruction metadata `"BMNZ.V"`.
- Dependencies: Same harness includes; wrapper semantics encode the instruction.
- Integration role: One of the mask/select family tests (`BMNZ/BMZ/BSEL`) in bit-move group.
- Risks: Understanding failures requires external knowledge of BMNZ mask semantics because code does not document rule.
- Study notes: Expected values trend toward mask-driven blending; compare against `BMZ.V` and `BSEL.V` to infer complement/selection relationships.

## [test_msa_bmz_v.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_bmz_v.c)
- Purpose: Validates `BMZ.V` (bit move zero-mask behavior) with fixed expected outputs.
- Important symbols/configuration: `do_msa_BMZ_V*` wrapper family; same dataset partition formula and index offsets.
- Dependencies: Shared wrapper/input/util headers.
- Integration role: Counterpart to BMNZ for mask-zero logic in vector bit-move tests.
- Risks: Very large literal table with nuanced bit patterns can conceal single-entry corruption; no generator checksum in-file.
- Study notes: Initial entries differ sharply from BMNZ (e.g., first case zeros), which is useful as a quick semantic smoke check.

## [test_msa_bsel_v.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-move/test_msa_bsel_v.c)
- Purpose: Verifies `BSEL.V` bit-select behavior for multiple input pair sets and wrapper variants.
- Important symbols/configuration: Wrappers `do_msa_BSEL_V`, `__DDT`, `__DSD`; same result indexing math; explicit metadata (`"Bit Move"`, `"BSEL.V"`).
- Dependencies: Same common MSA test harness headers and utility functions.
- Integration role: Third member of vector mask/select subgroup; helps distinguish select semantics from BMZ/BMNZ masking behavior.
- Risks: Because all three vector-select tests share structure, accidental wrapper mix-ups are possible and hard to spot visually.
- Study notes: Pattern block includes many canonical masks and mixed-pattern outputs; useful as a reference when validating BSEL semantics in emulator changes.

