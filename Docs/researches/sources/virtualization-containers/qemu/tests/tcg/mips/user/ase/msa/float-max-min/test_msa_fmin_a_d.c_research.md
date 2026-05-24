# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/float-max-min/test_msa_fmin_a_d.c

Source group: `group-036938-36f3a00dfead`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/float-max-min/test_msa_fmax_a_d.c`
- **Purpose:** Validates MIPS MSA `FMAX_A.D` (absolute-value max on 64-bit FP lanes) against a fixed oracle table.
- **Important symbols/config:** `TEST_COUNT_TOTAL` combines pattern×pattern and random×random Cartesian products; `instruction_name = "FMAX_A.D"`; execution via `do_msa_FMAX_A_D`; expected outputs in `b128_expect[...][2]`.
- **Dependencies:** `wrappers_msa.h` (instruction wrapper/reset), `test_inputs_128.h` (input vectors/count macros), `test_utils_128.h` (`check_results_128`), plus `gettimeofday`.
- **Integration role:** One leaf test in QEMU TCG MIPS user-mode MSA suite; emits pass/fail through shared `check_results_128` harness with timing.
- **Risks:** Hardcoded bit-pattern oracle is brittle to spec/rounding-interpretation changes; absolute-compare semantics and NaN/signed-zero corner behavior are implicit, not documented inline.
- **Study notes:** `.D` variant preserves 64-bit lane granularity in expected entries (no sub-lane mixing), useful as baseline versus `.W` files.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/float-max-min/test_msa_fmax_a_w.c`
- **Purpose:** Tests `FMAX_A.W` (absolute-value max on 32-bit FP lanes).
- **Important symbols/config:** Same harness shape as above; key op wrapper is `do_msa_FMAX_A_W`; oracle table contains mixed-halfword-looking 64-bit values (e.g., lane-wise recombination within each 64-bit chunk), indicating 32-bit-lane behavior.
- **Dependencies:** Same shared MSA wrapper/input/utils headers and libc timing.
- **Integration role:** Width-specific complement to `FMAX_A.D`, ensuring decoder/executor correctness for `.W`.
- **Risks:** Lane packing/endian interpretation mistakes are easy here because expected values combine 32-bit lane results into 64-bit storage cells.
- **Study notes:** Compare against `FMAX_A.D` to isolate width effects; random block (tail of table) is the best place to spot lane-level divergences.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/float-max-min/test_msa_fmax_d.c`
- **Purpose:** Verifies non-absolute `FMAX.D` semantics on 64-bit FP lanes.
- **Important symbols/config:** `instruction_name = "FMAX.D"`; wrapper `do_msa_FMAX_D`; common two-phase input sweep (pattern then random).
- **Dependencies:** Shared MSA test infrastructure (`wrappers_msa`, `test_inputs_128`, `test_utils_128`).
- **Integration role:** Distinguishes regular max behavior from `_A` absolute-max behavior in the same Float Max/Min group.
- **Risks:** Many expected zeros and special patterns imply sensitivity to exceptional FP cases; without comments, intent for each edge case is hard to audit/regenerate.
- **Study notes:** Best read side-by-side with `test_msa_fmax_a_d.c` to infer exact effect of `_A` modifier.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/float-max-min/test_msa_fmax_w.c`
- **Purpose:** Validates `FMAX.W` (non-absolute max on 32-bit FP lanes).
- **Important symbols/config:** Uses `do_msa_FMAX_W`; table includes clearly lane-sliced outputs (32-bit subresults packed into 64-bit words).
- **Dependencies:** Same shared headers/harness; timing + unified result checker.
- **Integration role:** Width-specific companion to `FMAX.D`; helps catch `.W` datapath/packing bugs.
- **Risks:** High risk of false negatives/positives if host/toolchain formatting or endian assumptions differ from expected bit packing.
- **Study notes:** Compare with `FMAX.D` and `FMAX_A.W` to separate two axes: width (`.W` vs `.D`) and absolute modifier (`_A` vs none).

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/float-max-min/test_msa_fmin_a_d.c`
- **Purpose:** Tests `FMIN_A.D` (absolute-value min on 64-bit FP lanes).
- **Important symbols/config:** `instruction_name = "FMIN_A.D"`; wrapper `do_msa_FMIN_A_D`; same deterministic oracle strategy.
- **Dependencies:** Same MSA wrapper/input/check infrastructure.
- **Integration role:** Provides min-side coverage for absolute-value float comparisons in `.D` width.
- **Risks:** Edge-case meaning (NaN, signed zero, ties by magnitude) is encoded only in hex tables; maintenance requires external spec knowledge.
- **Study notes:** Contrasting this file with `FMAX_A.D` quickly reveals whether min/max polarity is implemented correctly without width confounders.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/float-max-min/test_msa_fmin_a_w.c`
- **Purpose:** Verifies `FMIN_A.W` (absolute-value min, 32-bit FP lanes).
- **Important symbols/config:** Core op `do_msa_FMIN_A_W`; expected values show per-32-bit lane minima packed in 64-bit containers.
- **Dependencies:** Identical shared headers and checker path.
- **Integration role:** Completes absolute-min coverage for `.W`, complementing `.D` and max variants.
- **Risks:** Most error-prone dimension is lane-wise packing/ordering; table readability is low for reviewers.
- **Study notes:** Good candidate for future generated-oracle tooling because manual table inspection is difficult at `.W` granularity.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/float-max-min/test_msa_fmin_d.c`
- **Purpose:** Tests regular `FMIN.D` semantics on 64-bit FP lanes.
- **Important symbols/config:** Wrapper `do_msa_FMIN_D`; shared loop structure and `check_results_128` call contract.
- **Dependencies:** Same `wrappers_msa` + common 128-bit test input/output helpers.
- **Integration role:** Non-absolute min counterpart to `FMAX.D`; part of the core Float Max/Min instruction matrix.
- **Risks:** Sparse inline documentation for why specific expected rows differ; regressions may be hard to diagnose from hex alone.
- **Study notes:** Compare row-level behavior against `FMAX.D` to verify polarity inversion and against `FMIN_A.D` to verify absolute modifier impact.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/float-max-min/test_msa_fmin_w.c`
- **Purpose:** Validates `FMIN.W` (non-absolute min on 32-bit FP lanes).
- **Important symbols/config:** Uses `do_msa_FMIN_W`; oracle table includes mixed 32-bit lane outcomes per 64-bit word.
- **Dependencies:** Same shared test headers and timing/check harness.
- **Integration role:** Final `.W` min variant in this group; closes coverage across `{FMAX,FMIN} × {_A,plain} × {W,D}`.
- **Risks:** Packed-lane expectations are difficult to maintain manually; subtle ABI/endian misunderstandings can mask true instruction bugs.
- **Study notes:** This file is useful as the `.W` non-absolute baseline when triaging failures in other `.W` max/min tests.

