# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srlr_w.c

Source group: `group-036952-54f4fc723b21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_sll_b.c`
- **Purpose:** Golden-vector test for MSA `SLL.B` (per-byte logical left shift).
- **Important symbols/config:** `instruction_name="SLL.B"`, `TEST_COUNT_TOTAL=(PATTERN^2 + RANDOM^2)`, `b128_expect[TEST_COUNT_TOTAL][2]` contains fixed expected 128-bit outputs.
- **Dependencies:** `do_msa_SLL_B`, `reset_msa_registers` (`wrappers_msa.h`); `b128_pattern/b128_random` and counts (`test_inputs_128.h`); `check_results_128` (`test_utils_128.h`).
- **Integration role:** Executes pattern×pattern and random×random sweeps, times run, and reports pass/fail to the MIPS MSA TCG harness.
- **Risks:** Large hardcoded expectations are hard to audit; any ISA-rule misunderstanding in vectors yields false regressions.
- **Study notes:** Compare with `SLL.H/W/D` to validate lane-width-dependent shift semantics.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_sll_d.c`
- **Purpose:** Verifies `SLL.D` (per-64-bit-lane logical left shift).
- **Important symbols/config:** `instruction_name="SLL.D"`; same two-phase input sweep; lane-level 64-bit expected values emphasize high-bit movement/zero-fill.
- **Dependencies:** `do_msa_SLL_D`, shared input/result utility headers.
- **Integration role:** Width-`D` companion in the Shift group, cross-checking QEMU TCG behavior for largest lane size.
- **Risks:** Subtle count masking/edge-count behavior is encoded only in tables, not documented inline.
- **Study notes:** Contrast row patterns with `SLL.W/H/B` to infer per-element count handling.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_sll_h.c`
- **Purpose:** Tests `SLL.H` (per-16-bit logical left shift).
- **Important symbols/config:** `instruction_name="SLL.H"`; expected outputs show 16-bit lane-local zero-fill behavior.
- **Dependencies:** `do_msa_SLL_H`, common pattern/random vectors, common checker.
- **Integration role:** Mid-width coverage between byte and word/doubleword variants.
- **Risks:** Generated/curated vectors are opaque; difficult manual verification at scale.
- **Study notes:** Use alongside `SRA.H/SRL.H/SRLR.H/SRAR.H` to separate left-vs-right and rounding-vs-non-rounding effects.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_sll_w.c`
- **Purpose:** Validates `SLL.W` (per-32-bit logical left shift).
- **Important symbols/config:** `instruction_name="SLL.W"`; fixed expectations for deterministic regression checks.
- **Dependencies:** `do_msa_SLL_W`, shared MSA wrapper/input/check helpers.
- **Integration role:** Word-lane shift-left coverage within MSA Shift instruction matrix.
- **Risks:** Any mismatch between wrapper semantics and true instruction semantics can systematically skew all results.
- **Study notes:** Compare with `SLL.D` for cross-lane boundary assumptions (none expected; lane-local behavior).

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_sra_b.c`
- **Purpose:** Tests `SRA.B` (per-byte arithmetic right shift with sign extension).
- **Important symbols/config:** `instruction_name="SRA.B"`; expected values include many `0xFF` sign-propagation outcomes.
- **Dependencies:** `do_msa_SRA_B`, shared inputs/checker/reset.
- **Integration role:** Confirms signed right-shift behavior for smallest lane width.
- **Risks:** Sign-extension corner cases dominate correctness; hardcoded tables make intent non-obvious.
- **Study notes:** Directly compare with `SRL.B` to isolate arithmetic vs logical right-shift differences.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_sra_d.c`
- **Purpose:** Verifies `SRA.D` arithmetic right shift on 64-bit lanes.
- **Important symbols/config:** `instruction_name="SRA.D"`; expectations show clear negative-value sign fill (`0xFFFF...`) behavior.
- **Dependencies:** `do_msa_SRA_D`, common MSA test infrastructure.
- **Integration role:** High-width signed shift-right coverage for MSA.
- **Risks:** Shift-count boundary behavior is implicit in data; difficult to reason without ISA spec side-by-side.
- **Study notes:** Pair with `SRL.D` and `SRAR.D` to map non-rounding logical/arithmetic/rounding variants.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_sra_h.c`
- **Purpose:** Golden test for `SRA.H` arithmetic right shift on 16-bit lanes.
- **Important symbols/config:** `instruction_name="SRA.H"`; expected halfword patterns exhibit sign propagation.
- **Dependencies:** `do_msa_SRA_H`, shared inputs and checker.
- **Integration role:** Signed right-shift validation for halfword lane width.
- **Risks:** Dense vector tables hinder pinpointing which specific shift-count case failed.
- **Study notes:** Use failing index comments (`/* n */`) as anchors for triage across sibling files.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_sra_w.c`
- **Purpose:** Validates `SRA.W` arithmetic right shift on 32-bit lanes.
- **Important symbols/config:** `instruction_name="SRA.W"`; same loop/indexing strategy as all files.
- **Dependencies:** `do_msa_SRA_W`, common headers and checker path.
- **Integration role:** Word-lane signed right-shift regression test in TCG.
- **Risks:** Copy-pattern structure may hide accidental wrapper misbinding if not reviewed carefully.
- **Study notes:** Check consistency of row blocks 64+ (random inputs) against other widths for generator sanity.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srar_b.c`
- **Purpose:** Tests `SRAR.B` (arithmetic right shift with rounding) on byte lanes.
- **Important symbols/config:** `instruction_name="SRAR.B"`; expectations differ from `SRA.B` in round-up cases.
- **Dependencies:** `do_msa_SRAR_B`, standard input/reset/check framework.
- **Integration role:** Ensures rounded arithmetic shift variant is implemented distinctly from plain `SRA`.
- **Risks:** Rounding behavior is subtle; off-by-one errors are easy and may appear only on specific bit patterns.
- **Study notes:** Diff this table against `SRA.B` at same indices to identify rounding-triggering cases.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srar_d.c`
- **Purpose:** Verifies `SRAR.D` rounded arithmetic right shift for 64-bit lanes.
- **Important symbols/config:** `instruction_name="SRAR.D"`; many outputs are `SRA.D`-like with targeted +1 deltas.
- **Dependencies:** `do_msa_SRAR_D`, shared 128-bit test utility stack.
- **Integration role:** High-width rounded signed shift coverage.
- **Risks:** Small numeric deltas are hard to inspect manually; regression diagnosis can be time-consuming.
- **Study notes:** Compare with `SRA.D` row-by-row; differences reveal exact rounding rule manifestations.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srar_h.c`
- **Purpose:** Tests `SRAR.H` rounded arithmetic right shift on halfwords.
- **Important symbols/config:** `instruction_name="SRAR.H"`; expected values show rounding increments over `SRA.H` in selected lanes.
- **Dependencies:** `do_msa_SRAR_H`, shared input and result checker APIs.
- **Integration role:** Mid-width coverage for rounded signed right shifts.
- **Risks:** Without inline derivation comments, expected constants are “oracle only.”
- **Study notes:** Good candidate for script-based differential analysis vs `SRA.H`.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srar_w.c`
- **Purpose:** Validates `SRAR.W` rounded arithmetic right shift on word lanes.
- **Important symbols/config:** `instruction_name="SRAR.W"`; standard timing + compare harness.
- **Dependencies:** `do_msa_SRAR_W`, shared headers for vectors/checks.
- **Integration role:** Completes `SRAR` width set (`B/H/W/D`) in shift test matrix.
- **Risks:** Potential silent drift if wrappers or input generators change without regenerating expected outputs.
- **Study notes:** Keep `SRAR.W` and `SRLR.W` distinctions clear (arithmetic vs logical + rounding).

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srl_b.c`
- **Purpose:** Tests `SRL.B` (logical right shift) on bytes.
- **Important symbols/config:** `instruction_name="SRL.B"`; expected outputs show zero-fill right shifts (no sign extension).
- **Dependencies:** `do_msa_SRL_B`, common vector and checker modules.
- **Integration role:** Baseline logical right-shift behavior for smallest lane width.
- **Risks:** Easy to confuse with `SRA.B` during maintenance because file skeleton is identical.
- **Study notes:** Use this as reference baseline before examining rounded logical variant `SRLR.B`.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srl_d.c`
- **Purpose:** Verifies `SRL.D` logical right shift on 64-bit lanes.
- **Important symbols/config:** `instruction_name="SRL.D"`; expected table demonstrates zero-fill of high bits.
- **Dependencies:** `do_msa_SRL_D`, shared infrastructure.
- **Integration role:** Large-lane logical shift-right coverage in MSA TCG suite.
- **Risks:** Cross-lane interpretation errors can be misdiagnosed without understanding 2×64-bit packing in `[2]`.
- **Study notes:** Inspect output halves separately during debugging to avoid endian/packing confusion.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srl_h.c`
- **Purpose:** Golden test for `SRL.H` logical right shift on halfwords.
- **Important symbols/config:** `instruction_name="SRL.H"`; fixed expectations include pattern and pseudo-random stress rows.
- **Dependencies:** `do_msa_SRL_H`, shared inputs/reset/checker.
- **Integration role:** Halfword logical right-shift regression guard.
- **Risks:** Debug visibility is limited to final compare; no per-case logging in file.
- **Study notes:** If a mismatch appears, map failing flat index back to `(i,j)` from the two nested loops.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srl_w.c`
- **Purpose:** Tests `SRL.W` logical right shift on 32-bit lanes.
- **Important symbols/config:** `instruction_name="SRL.W"`; identical harness structure ensures comparability across instructions.
- **Dependencies:** `do_msa_SRL_W`, shared utility headers.
- **Integration role:** Word-lane logical shift-right coverage in shift-group completeness.
- **Risks:** Copy/paste uniformity can hide instruction-name/wrapper mismatches (needs vigilant review).
- **Study notes:** Validate with `SRL.D` when investigating shift-count edge semantics across widths.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srlr_b.c`
- **Purpose:** Verifies `SRLR.B` (logical right shift with rounding) on byte lanes.
- **Important symbols/config:** `instruction_name="SRLR.B"`; expected values show rounded logical results vs `SRL.B`.
- **Dependencies:** `do_msa_SRLR_B`, shared MSA test stack.
- **Integration role:** Rounded logical-right variant coverage for byte lanes.
- **Risks:** Rounding-related one-bit deltas are easy to miss in manual checks.
- **Study notes:** Diff against `SRL.B` to identify precise round-up trigger cases.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srlr_d.c`
- **Purpose:** Tests `SRLR.D` rounded logical right shift on 64-bit lanes.
- **Important symbols/config:** `instruction_name="SRLR.D"`; expected constants include `+1`-style rounding differences from `SRL.D`.
- **Dependencies:** `do_msa_SRLR_D`, common inputs/checker/reset.
- **Integration role:** High-width coverage for rounded logical shift-right semantics.
- **Risks:** Failures may look similar to `SRL.D` except sparse entries; triage requires side-by-side comparison.
- **Study notes:** Check rows around mixed/random inputs first; rounding effects often surface there.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srlr_h.c`
- **Purpose:** Validates `SRLR.H` rounded logical right shift on halfword lanes.
- **Important symbols/config:** `instruction_name="SRLR.H"`; two nested sweeps over pattern/random operand sets.
- **Dependencies:** `do_msa_SRLR_H`, shared headers and checker.
- **Integration role:** Mid-width rounded logical-right regression test.
- **Risks:** No metadata linking expected rows to source operand values beyond index math.
- **Study notes:** Keep an index-to-input decoding helper when doing root-cause analysis.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/shift/test_msa_srlr_w.c`
- **Purpose:** Tests `SRLR.W` rounded logical right shift on 32-bit lanes.
- **Important symbols/config:** `instruction_name="SRLR.W"`; same harness pattern, width-specific expected table.
- **Dependencies:** `do_msa_SRLR_W`, shared vector/check infrastructure.
- **Integration role:** Completes `SRLR` width family and overall Shift-group coverage matrix.
- **Risks:** Golden-table maintenance burden across many near-duplicate files.
- **Study notes:** This file is best read as part of the family (`SRL.W`, `SRA.W`, `SRAR.W`) rather than in isolation; behavior differences are primarily in expected tables.

