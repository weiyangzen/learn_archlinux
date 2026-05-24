# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvod_d.c

Source group: `group-036948-96f1d74726a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvev_b.c`
- **Purpose:** Validates MSA `ILVEV.B` (interleave-even bytes) against a fixed 128-bit oracle table.
- **Important symbols/config:** `TEST_COUNT_TOTAL`; `b128_expect[...][2]`; `do_msa_ILVEV_B(...)`; two nested pattern loops plus two nested random loops; metadata strings (`"MSA"`, `"Interleave"`, `"ILVEV.B"`).
- **Dependencies:** `wrappers_msa.h` (instruction wrapper + register reset), `test_inputs_128.h` (`b128_pattern`, `b128_random`, input counts), `test_utils_128.h` (`check_results_128`), `gettimeofday`.
- **Integration role:** One TCG MIPS MSA conformance unit in the Interleave group; feeds standardized pass/fail + elapsed time into shared checker.
- **Risks:** Hardcoded lane ordering is endian/element-order sensitive; if wrapper semantics change, failures are broad and noisy. Oracle maintenance is manual.
- **Study notes:** Compare rows 0–63 (pattern cross-product) vs 64+ (random cross-product) to understand byte-lane even extraction behavior.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvev_d.c`
- **Purpose:** Tests `ILVEV.D` (interleave-even doublewords) for 128-bit vectors.
- **Important symbols/config:** `do_msa_ILVEV_D(...)`; same harness shape; large `b128_expect` table where D-lane behavior is explicit.
- **Dependencies:** Same shared MSA test headers/utilities.
- **Integration role:** D-width variant ensures interleave logic is correct at the widest lane size.
- **Risks:** For 2x64-bit vectors, semantic overlap with other right/odd selection cases can reduce bug isolation if multiple ops are wrong similarly.
- **Study notes:** This file is useful to verify cross-instruction equivalence edge cases at D granularity.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvev_h.c`
- **Purpose:** Verifies `ILVEV.H` (interleave-even halfwords).
- **Important symbols/config:** `do_msa_ILVEV_H(...)`; 16-bit lane-oriented expected vectors; identical loop/indexing strategy.
- **Dependencies:** Shared wrappers, fixed test input pools, shared result checker.
- **Integration role:** Mid-width coverage catches lane packing bugs not visible in byte or word tests.
- **Risks:** Dense hexadecimal tables are error-prone to review/regenerate; failures may come from oracle typo or wrapper bug.
- **Study notes:** Useful baseline for validating halfword lane index mapping in MSA backend changes.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvev_w.c`
- **Purpose:** Checks `ILVEV.W` (interleave-even words).
- **Important symbols/config:** `do_msa_ILVEV_W(...)`; expected results reflect 32-bit lane interleave.
- **Dependencies:** Same three MSA test headers + time measurement.
- **Integration role:** Word-lane conformance point in the ILVEV family.
- **Risks:** Assumes stable packing of two `uint64_t` chunks per 128-bit result; representation mismatch can produce false negatives.
- **Study notes:** Compare with `ILVR.W`/`ILVOD.W` tests to understand lane-source selection differences.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvl_b.c`
- **Purpose:** Validates `ILVL.B` (interleave-left/lower-half bytes, per MSA definition in wrapper).
- **Important symbols/config:** `do_msa_ILVL_B(...)`; deterministic oracle table; common timing + checker pipeline.
- **Dependencies:** Shared wrapper/input/check infra.
- **Integration role:** Ensures ILVL byte behavior stays correct across TCG and toolchain changes.
- **Risks:** “L” semantics are easy to confuse (left vs lower half wording), so regression triage needs ISA spec cross-check.
- **Study notes:** Contrast expected rows with `ILVR.B` to see complementary half selection.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvl_d.c`
- **Purpose:** Tests `ILVL.D` on 64-bit lanes.
- **Important symbols/config:** `do_msa_ILVL_D(...)`; same matrix-generation and checker invocation.
- **Dependencies:** Same shared MSA test stack.
- **Integration role:** D-size anchor for ILVL operation family.
- **Risks:** At D width, operation outcomes may coincide with other interleave variants, reducing differential diagnostic power.
- **Study notes:** Good candidate for pairwise comparison with `ILVOD.D`/`ILVEV.D` during backend audits.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvl_h.c`
- **Purpose:** Validates `ILVL.H`.
- **Important symbols/config:** `do_msa_ILVL_H(...)`; halfword-focused expected vectors.
- **Dependencies:** `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`.
- **Integration role:** Covers ILVL at 16-bit granularity in the interleave test matrix.
- **Risks:** Expected data is large and mostly hand-maintained; easy to miss a single-lane error in review.
- **Study notes:** Helpful for checking halfword swizzle correctness when refactoring vector helper macros.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvl_w.c`
- **Purpose:** Tests `ILVL.W`.
- **Important symbols/config:** `do_msa_ILVL_W(...)`; standard dual input-space sweep (pattern + random).
- **Dependencies:** Same shared test harness components.
- **Integration role:** 32-bit ILVL conformance test in TCG MIPS MSA suite.
- **Risks:** No property-based generation; coverage quality is bounded by static input sets.
- **Study notes:** Read alongside `ILVEV.W` and `ILVR.W` to map how source-lane selection changes oracle values.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvod_b.c`
- **Purpose:** Verifies `ILVOD.B` (interleave-odd bytes).
- **Important symbols/config:** `do_msa_ILVOD_B(...)`; expected table encodes odd-byte extraction/interleave.
- **Dependencies:** Shared wrappers, inputs, and `check_results_128`.
- **Integration role:** Complements `ILVEV.B` to validate even/odd byte path symmetry.
- **Risks:** If both wrapper and oracle share the same conceptual bug, false confidence is possible.
- **Study notes:** Compare with `ILVEV.B` expected rows to quickly spot odd/even lane inversions.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvod_d.c`
- **Purpose:** Tests `ILVOD.D`.
- **Important symbols/config:** `do_msa_ILVOD_D(...)`; same canonical test harness.
- **Dependencies:** Same MSA test includes.
- **Integration role:** D-width odd-lane interleave checkpoint.
- **Risks:** For two-lane vectors, odd/even/left/right distinctions can collapse for some patterns, masking category-specific bugs.
- **Study notes:** Use this with `ILVL.D`/`ILVR.D` to validate expected equivalences at 64-bit lane count = 2.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvod_h.c`
- **Purpose:** Validates `ILVOD.H`.
- **Important symbols/config:** `do_msa_ILVOD_H(...)`; large 16-bit-lane oracle.
- **Dependencies:** Standard wrapper/input/checker trio.
- **Integration role:** Odd-halfword interleave coverage in MSA interleave regression set.
- **Risks:** Manual expected tables are difficult to regenerate without trusted tooling.
- **Study notes:** Good for debugging halfword odd-lane mux logic in helper implementations.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvod_w.c`
- **Purpose:** Verifies `ILVOD.W`.
- **Important symbols/config:** `do_msa_ILVOD_W(...)`; 32-bit odd-lane interleave oracle.
- **Dependencies:** Same shared MSA test infrastructure.
- **Integration role:** Completes ILVOD coverage across B/H/W/D widths.
- **Risks:** Static vectors may miss corner cases like all-zero/all-one mixed with signed boundary semantics (if helper misuses signed ops internally).
- **Study notes:** Pair with `ILVEV.W` and `ILVR.W` for quick semantic triangulation.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvr_b.c`
- **Purpose:** Tests `ILVR.B` (interleave-right bytes).
- **Important symbols/config:** `do_msa_ILVR_B(...)`; expected table reflects right-half source lane selection then byte interleave.
- **Dependencies:** Same wrappers/input/check utilities.
- **Integration role:** Right-side interleave byte conformance in the interleave subgroup.
- **Risks:** “Right” interpretation is architecture-specific; failures need careful lane-index interpretation before blaming backend.
- **Study notes:** Compare with `ILVL.B` to verify left/right complement behavior.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvr_d.c`
- **Purpose:** Validates `ILVR.D`.
- **Important symbols/config:** `do_msa_ILVR_D(...)`; D-lane expected matrix.
- **Dependencies:** Same shared test harness.
- **Integration role:** Ensures right-half interleave behavior at 64-bit element size.
- **Risks:** Potential semantic overlap with `ILVEV.D` for 2-lane vectors can limit fault localization.
- **Study notes:** Useful as a consistency check for lane 1 extraction logic in 128-bit vectors.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvr_h.c`
- **Purpose:** Verifies `ILVR.H`.
- **Important symbols/config:** `do_msa_ILVR_H(...)`; halfword right-interleave oracle.
- **Dependencies:** Common wrappers, inputs, result checker.
- **Integration role:** Mid-width right-interleave coverage.
- **Risks:** Table-heavy tests are robust for regression detection but weak for explaining root cause without additional traces.
- **Study notes:** Check rows in the randomized block (index ~64 onward) when diagnosing non-trivial lane-permute regressions.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/interleave/test_msa_ilvr_w.c`
- **Purpose:** Tests `ILVR.W`.
- **Important symbols/config:** `do_msa_ILVR_W(...)`; 32-bit right-interleave expected vectors; same timing/check flow.
- **Dependencies:** Shared MSA test framework headers and data arrays.
- **Integration role:** Final W-width member of the ILVR family, rounding out interleave direction/selection coverage.
- **Risks:** Dependence on fixed input corpus means rare permutation bugs could survive if not triggered by current vectors.
- **Study notes:** This file, with `ILVL.W`, gives a practical left/right regression pair for fast sanity checks after MSA helper edits.

