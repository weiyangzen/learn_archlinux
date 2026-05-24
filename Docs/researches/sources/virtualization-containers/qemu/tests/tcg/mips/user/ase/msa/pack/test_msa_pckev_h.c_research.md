# Research: sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_pckev_h.c

Source group: `group-036951-cd277196e016`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_pckev_b.c`
- **Purpose:** Validates MSA `PCKEV.B` (pack even **bytes**) in QEMU TCG MIPS user-mode tests.
- **Key symbols/config:** `TEST_COUNT_TOTAL = pattern^2 + 3*random^2`; `instruction_name = "PCKEV.B"`; result/expect buffers are `[TEST_COUNT_TOTAL][2]` 128-bit vectors.
- **Dependencies:** `wrappers_msa.h` (`do_msa_PCKEV_B`, `__DDT`, `__DSD`, `reset_msa_registers`), `test_inputs_128.h` (`b128_pattern`, `b128_random`, counts), `test_utils_128.h` (`check_results_128`), `gettimeofday`.
- **Integration role:** Standardized harness for one opcode variant in the `Pack` group; contributes pass/fail + timing to suite output.
- **Risks:** Large hardcoded oracle table is brittle; mismatch debugging is manual. Coverage is deterministic fixtures, not fuzzing.
- **Study notes:** `__DDT`/`__DSD` blocks (last 2 random quadrants) appear to target register-alias/destination-source edge cases; confirm exact wrapper semantics in `wrappers_msa.h`.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_pckev_d.c`
- **Purpose:** Tests `PCKEV.D` (pack even **doublewords**).
- **Key symbols/config:** Same harness structure; `instruction_name = "PCKEV.D"`.
- **Dependencies:** Same three MSA test headers and libc time/stdint.
- **Integration role:** Width-`D` companion to other `PCKEV.*` tests, ensuring element-size-specific decode/execute correctness.
- **Risks:** Because `D` lanes are coarse (2 lanes per vector), table patterns can hide intra-lane byte-order bugs unless wrapper/input design is correct.
- **Study notes:** Rows around 80+ show strong repetition consistent with limited lane choices; useful for confirming even-lane selection behavior.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_pckev_h.c`
- **Purpose:** Tests `PCKEV.H` (pack even **halfwords**).
- **Key symbols/config:** Same loop partitioning into pattern, random, random-`DDT`, random-`DSD`.
- **Dependencies:** Same shared harness headers and `check_results_128`.
- **Integration role:** Mid-width coverage between byte and word/dword pack-even variants.
- **Risks:** Very similar code to sibling files increases copy/paste maintenance risk if harness behavior changes.
- **Study notes:** Expected values in later blocks show halfword-granularity interleaving; compare against `.B`/`.W` to verify lane-width interpretation.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_pckev_w.c`
- **Purpose:** Tests `PCKEV.W` (pack even **words**).
- **Key symbols/config:** `instruction_name = "PCKEV.W"` with identical `TEST_COUNT_TOTAL` and result checking workflow.
- **Dependencies:** Same wrapper/input/util headers.
- **Integration role:** Completes `PCKEV` width matrix (`B/H/W/D`) for pack-even behavior.
- **Risks:** Hardcoded expected constants depend on exact lane ordering convention; any endian/representation misunderstanding would invalidate many rows.
- **Study notes:** Blocks 80+ are valuable for checking lane-boundary behavior when source data is non-patterned random vectors.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_pckod_b.c`
- **Purpose:** Validates `PCKOD.B` (pack odd **bytes**), complementing `PCKEV.B`.
- **Key symbols/config:** Same test-count macro and 4 execution phases; `instruction_name = "PCKOD.B"`.
- **Dependencies:** Shared MSA wrappers, input vectors, and result checker.
- **Integration role:** Ensures odd-lane packing path is correct, not just even-lane path.
- **Risks:** Even/odd variant tables are easy to desynchronize during manual updates; subtle regressions could pass if both implementation and oracle are wrong similarly.
- **Study notes:** Compare this file’s expected table with `pckev_b` to verify odd-byte extraction symmetry.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_pckod_d.c`
- **Purpose:** Tests `PCKOD.D` (pack odd **doublewords**).
- **Key symbols/config:** `instruction_name = "PCKOD.D"`; same standardized harness.
- **Dependencies:** Same includes/wrapper APIs as other pack tests.
- **Integration role:** `D`-width odd-lane counterpart; catches width-specific backend mistakes.
- **Risks:** Low lane count in `D` format can reduce observability of certain shuffle bugs without carefully chosen fixtures.
- **Study notes:** Repeating sequences in high indices suggest alias-case stress in `__DDT`/`__DSD` sections.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_pckod_h.c`
- **Purpose:** Tests `PCKOD.H` (pack odd **halfwords**).
- **Key symbols/config:** Same shape; `instruction_name = "PCKOD.H"`.
- **Dependencies:** Same MSA test harness headers and timing utilities.
- **Integration role:** Halfword odd-pack coverage for the pack group.
- **Risks:** No per-case diagnostic context beyond mismatch index from `check_results_128`; triage may require manual lane decoding.
- **Study notes:** High-index expected values show progressive substitution patterns, useful for validating odd-halfword lane placement.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_pckod_w.c`
- **Purpose:** Tests `PCKOD.W` (pack odd **words**).
- **Key symbols/config:** Standard `main` harness; `instruction_name = "PCKOD.W"`.
- **Dependencies:** Shared wrapper/input/check infrastructure.
- **Integration role:** Final odd-pack width variant; paired with `PCKEV.W` for full odd/even coverage.
- **Risks:** Boilerplate duplication across many files can hide accidental divergence in loop indexing or buffer offsets.
- **Study notes:** Offsets used for result placement are identical across files; good candidate for future refactor into parameterized generator/tests.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_vshf_b.c`
- **Purpose:** Validates `VSHF.B` behavior (byte-level vector shuffle in Pack group).
- **Key symbols/config:** Same `TEST_COUNT_TOTAL`; `instruction_name = "VSHF.B"`; uses `do_msa_VSHF_B`, `__DDT`, `__DSD`.
- **Dependencies:** Same three shared test headers and libc timing.
- **Integration role:** Exercises shuffle semantics distinct from `PCK*` pack instructions; broadens pack-group opcode coverage.
- **Risks:** Many expected outputs are zero-heavy in later blocks; could mask partial computation errors if selectors frequently map to zero behavior.
- **Study notes:** Pattern block alternates stable nonzero patterns and zeros, indicating selector-driven behavior; inspect wrapper implementation to map operand roles precisely.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_vshf_d.c`
- **Purpose:** Tests `VSHF.D` (doubleword shuffle granularity).
- **Key symbols/config:** `instruction_name = "VSHF.D"`; same four execution quadrants.
- **Dependencies:** `wrappers_msa.h`, `test_inputs_128.h`, `test_utils_128.h`.
- **Integration role:** Width-`D` shuffle verification, complementing `VSHF.B/H/W`.
- **Risks:** Expected table contains many zeros/repetitions, so differential sensitivity is lower than dense-mix shuffle tests.
- **Study notes:** Nonzero rows in random sections identify which selector patterns are meaningful at `D` granularity.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_vshf_h.c`
- **Purpose:** Tests `VSHF.H` (halfword shuffle behavior).
- **Key symbols/config:** Same harness skeleton; `instruction_name = "VSHF.H"`.
- **Dependencies:** Common wrapper/input/check modules.
- **Integration role:** Mid-width shuffle coverage within MSA pack test cluster.
- **Risks:** As with other generated-style files, manual oracle edits are error-prone and hard to review.
- **Study notes:** Expected constants such as repeated `0x5540`/`0x8b80` in random blocks show selector collapsing to repeated halfword sources.

### `sources/virtualization-containers/qemu/tests/tcg/mips/user/ase/msa/pack/test_msa_vshf_w.c`
- **Purpose:** Tests `VSHF.W` (word shuffle behavior).
- **Key symbols/config:** `instruction_name = "VSHF.W"`; standard timing + result validation path.
- **Dependencies:** Same shared MSA test harness headers and wrapper entry points (`do_msa_VSHF_W*`).
- **Integration role:** Completes `VSHF` width matrix (`B/H/W/D`) for TCG regression coverage.
- **Risks:** No randomized-at-runtime input generation; regressions outside fixed fixture space may escape.
- **Study notes:** High-index sections again emphasize repeated/zero results, suggesting this file is most useful when combined with sibling width variants for cross-checking semantics.

