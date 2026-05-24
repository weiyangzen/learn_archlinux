# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/bit-set/test_msa_bset_w.c

Source group: `group-036936-be0146186aa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_msa_bclr_b.c`
- **Purpose:** Golden-output test for MIPS MSA `BCLR.B` (clear selected bit in each 8-bit lane) under QEMU TCG user-mode MIPS tests.
- **Important symbols/config:** `TEST_COUNT_TOTAL` combines pattern×pattern and random×random combinations; `instruction_name = "BCLR.B"`; `b128_expect` is the oracle table; loops fill `b128_result` via `do_msa_BCLR_B`.
- **Dependencies:** `wrappers_msa.h` (instruction wrapper + register reset), `test_inputs_128.h` (`b128_pattern`, `b128_random`, count macros), `test_utils_128.h` (`check_results_128`).
- **Integration role:** One member of the bit-set test family validating byte-lane behavior; reports pass/fail + elapsed time through shared harness.
- **Risks:** Large hand-maintained expected table is error-prone; lane/endianness interpretation mistakes are easy to hide; timing is measured but not stabilized (informational only).
- **Study notes:** Compare with `BCLR.H/W/D` to confirm lane-width-dependent bit-index masking behavior.

### `test_msa_bclr_d.c`
- **Purpose:** Validates `BCLR.D` (64-bit lane variant) semantics with fixed expected vectors.
- **Important symbols/config:** Same harness shape; wrapper call is `do_msa_BCLR_D`; expected table reflects per-64-bit element bit clearing.
- **Dependencies:** Same three shared headers and data sources.
- **Integration role:** Confirms widest-lane `BCLR` path in translator/execution pipeline, complementing byte/half/word variants.
- **Risks:** Copy/paste structure across files can propagate silent mistakes; hard to review correctness of dense hex tables manually.
- **Study notes:** Useful cross-check: rows where source already has cleared target bit should remain unchanged.

### `test_msa_bclr_h.c`
- **Purpose:** Oracle test for `BCLR.H` on 16-bit lanes.
- **Important symbols/config:** `do_msa_BCLR_H`; identical dual-loop generation over pattern and random inputs; `check_results_128` compares 128-bit outputs.
- **Dependencies:** Shared MSA wrapper/input/util headers.
- **Integration role:** Ensures halfword-lane bit-clear logic is correct in MSA emulation.
- **Risks:** No explicit per-case annotation besides index comments; debugging failing rows requires external mapping back to operand pairs.
- **Study notes:** Inspect rows around pattern-only vs random-only blocks to understand deterministic vs fuzz-like coverage.

### `test_msa_bclr_w.c`
- **Purpose:** Tests `BCLR.W` (32-bit lane) against fixed expected outcomes.
- **Important symbols/config:** `instruction_name = "BCLR.W"`; results stored as `[N][2]` 64-bit chunks representing full 128-bit vectors.
- **Dependencies:** Same test harness components.
- **Integration role:** Covers middle-width lane behavior and helps detect width-specific translator bugs.
- **Risks:** Potential false confidence if wrapper macro/function is wrong in the same way as expected data generation source (if shared provenance).
- **Study notes:** Compare with `BSET.W` and `BNEG.W` to verify clear/set/toggle relationships on same operand corpus.

### `test_msa_bneg_b.c`
- **Purpose:** Validates `BNEG.B` (bit toggle in 8-bit lanes).
- **Important symbols/config:** `do_msa_BNEG_B`; expected table includes cases showing toggled bits for zero/nonzero patterns; shared timing and result check flow.
- **Dependencies:** Same headers (`wrappers_msa`, `test_inputs_128`, `test_utils_128`).
- **Integration role:** Exercises MSA bit-manipulation “toggle” operation in byte mode within TCG regression suite.
- **Risks:** Very similar scaffold to `BSET/BCLR` can hide accidental wrong wrapper name during edits; table auditing is difficult.
- **Study notes:** Theoretical identity `BNEG = XOR with single-bit mask` can guide independent oracle re-derivation.

### `test_msa_bneg_d.c`
- **Purpose:** Oracle test for `BNEG.D` across 64-bit lanes.
- **Important symbols/config:** Uses `do_msa_BNEG_D`; expected rows demonstrate bit flips in each 64-bit lane based on corresponding selector operand.
- **Dependencies:** Shared MSA test infrastructure.
- **Integration role:** Ensures 64-bit-lane toggle semantics are correct, including lane-local bit index handling.
- **Risks:** Endianness/lane-order confusion is highest in `.D` due to large element width and packed 128-bit representation.
- **Study notes:** Good file for validating lane independence: each 64-bit half should behave independently under selector vector.

### `test_msa_bneg_h.c`
- **Purpose:** Tests `BNEG.H` on 16-bit elements with precomputed expected vectors.
- **Important symbols/config:** `instruction_name = "BNEG.H"`, wrapper `do_msa_BNEG_H`, shared double-nested generation loops.
- **Dependencies:** Same input/wrapper/check utility headers.
- **Integration role:** Halfword-width toggle coverage in bit-set group.
- **Risks:** Lacks property-based assertions (e.g., applying `BNEG` twice returns original), relying only on static table.
- **Study notes:** Add-on investigation opportunity: derive invariants (`x` -> `bneg` -> `bneg` == `x`) for stronger diagnostics.

### `test_msa_bneg_w.c`
- **Purpose:** Validates `BNEG.W` (32-bit lanes) via golden expected data.
- **Important symbols/config:** `do_msa_BNEG_W`; expected array structure mirrors other files, enabling consistent harness behavior.
- **Dependencies:** Shared MSA wrappers, inputs, and result checker.
- **Integration role:** Word-lane toggle validation; catches width-specific issues between `.H` and `.D`.
- **Risks:** Manual expected hex can drift from spec without immediate detectability unless cross-generated.
- **Study notes:** Compare failing indices with corresponding `BCLR.W`/`BSET.W` indices for faster root-cause triage.

### `test_msa_bset_b.c`
- **Purpose:** Tests `BSET.B` (set selected bit in each 8-bit lane).
- **Important symbols/config:** `do_msa_BSET_B`; top expected rows become all-ones for certain operand pairs, matching set-bit semantics.
- **Dependencies:** Same common headers and shared dataset arrays.
- **Integration role:** Byte-lane set-bit operation coverage in the MSA bit-set suite.
- **Risks:** Static oracles can hide missing corner classes (e.g., selector values beyond nominal bit width) if not represented in inputs.
- **Study notes:** Useful sanity relation: for same operands, `BSET` should never clear a previously set target bit.

### `test_msa_bset_d.c`
- **Purpose:** Golden test for `BSET.D` across 64-bit lanes.
- **Important symbols/config:** Wrapper `do_msa_BSET_D`; expected table reflects per-lane bit set behavior with selector-driven bit position.
- **Dependencies:** Shared MSA test headers and helper APIs.
- **Integration role:** Validates `.D` execution path for set-bit instruction in QEMU TCG MIPS.
- **Risks:** Most rows are dense hex constants with limited human readability; difficult to diagnose semantic intent per row.
- **Study notes:** Cross-reference with `BCLR.D` and `BNEG.D`: same operands should show predictable clear/set/toggle contrasts.

### `test_msa_bset_h.c`
- **Purpose:** Verifies `BSET.H` on halfword lanes using precomputed 128-bit expected vectors.
- **Important symbols/config:** `instruction_name = "BSET.H"`; generation via `do_msa_BSET_H`; standardized result verification call.
- **Dependencies:** `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`.
- **Integration role:** Provides 16-bit-lane set-bit coverage in the bit-set instruction family.
- **Risks:** No metadata tying each expected row to specific input indices beyond positional arithmetic.
- **Study notes:** If extending tests, auto-generating row annotations (input pair dump on failure) would improve maintainability.

### `test_msa_bset_w.c`
- **Purpose:** Validates `BSET.W` (32-bit lane variant) under the shared MSA test harness.
- **Important symbols/config:** `do_msa_BSET_W`; `TEST_COUNT_TOTAL`-sized result/expect arrays; elapsed time measured via `gettimeofday`.
- **Dependencies:** Same shared wrappers, input vectors, and checker utility.
- **Integration role:** Word-lane set-bit correctness check, completing BSET width matrix (`B/H/W/D`).
- **Risks:** Performance timing in functional tests can be noisy and may distract from correctness signals; no randomized-on-the-fly generation.
- **Study notes:** Pattern suggests this file is mostly template-generated; future refactor could parameterize opcode/width to reduce duplication and oracle drift.

