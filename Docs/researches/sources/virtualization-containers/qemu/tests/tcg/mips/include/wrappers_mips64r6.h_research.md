# Research: sources/virtualization-containers/qemu/tests/tcg/mips/include/wrappers_mips64r6.h

Source group: `group-036931-0ac3ca696ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/mips/include/test_inputs_128.h`
- **Purpose:** Defines deterministic 128-bit test vectors for MIPS TCG tests: patterned edge-case inputs and fixed pseudo-random inputs.
- **Important symbols/config:**
  - `PATTERN_INPUTS_COUNT` = 64, `PATTERN_INPUTS_SHORT_COUNT` = 8.
  - `RANDOM_INPUTS_COUNT` = 16, `RANDOM_INPUTS_SHORT_COUNT` = 4.
  - `b128_pattern[64][2]`, `b128_random[16][2]` as two `uint64_t` words per 128-bit value.
- **Dependencies:** `<stdint.h>` only; relies on consumers treating each row as a logical 128-bit lane pair.
- **Integration role:** Shared fixture data for instruction test drivers (full runs vs short/smoke runs).
- **Risks:** Pair ordering (high/low 64-bit word convention) is implicit; any mismatch in consumer interpretation can invert expected results.
- **Study notes:** Pattern set is structured (alternating masks, shifts, boundary masks) to stress bit-manipulation corner cases, not just random coverage.

### `sources/virtualization-containers/qemu/tests/tcg/mips/include/test_inputs_32.h`
- **Purpose:** Provides canonical 32-bit scalar inputs for test loops.
- **Important symbols/config:**
  - `PATTERN_INPUTS_32_COUNT`/`_SHORT_COUNT` = `64`/`8`.
  - `RANDOM_INPUTS_32_COUNT`/`_SHORT_COUNT` = `16`/`4`.
  - Arrays: `b32_pattern[64]`, `b32_random[16]`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Baseline operand corpus for 32-bit instruction wrappers/expectation generators.
- **Risks:** Random set is static, so it may miss regressions outside this distribution; callers must honor count macros.
- **Study notes:** Values mirror the low 32-bit family used in 64/128 headers, helping cross-width consistency checks.

### `sources/virtualization-containers/qemu/tests/tcg/mips/include/test_inputs_64.h`
- **Purpose:** Supplies 64-bit input fixtures plus sign-extended-from-32 variants.
- **Important symbols/config:**
  - Pattern/random counts: 64/8 and 16/4.
  - `b64_pattern`, `b64_random`.
  - `b64_pattern_se`, `b64_random_se` for sign-extended interpretation of 32-bit-origin values.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Enables testing both native 64-bit behavior and paths that should match 32-bit sign-extension semantics on MIPS64.
- **Risks:** Easy to select wrong dataset (`*_se` vs non-`*_se`) and get false failures/passes.
- **Study notes:** `*_se` tables are useful when validating instructions whose architectural behavior depends on sign-extended GPR inputs.

### `sources/virtualization-containers/qemu/tests/tcg/mips/include/test_utils_128.h`
- **Purpose:** Result-check helper for 128-bit outputs (stored as 2×64-bit words) with optional debug dumps.
- **Important symbols/config:**
  - `PRINT_RESULTS` and `PRINT_FAILURES` compile-time toggles.
  - `check_results_128(...)` prints table-style summary and returns `0` or `-1`.
- **Dependencies:** `<stdio.h>`, `<stdint.h>`, `<inttypes.h>`, `<string.h>`.
- **Integration role:** Common pass/fail accounting and timing output across 128-bit test binaries.
- **Risks:** Uses `%llx` formatting for `uint64_t` (usually fine on target toolchains, but less portable than `PRIx64` macros).
- **Study notes:** Comparison logic assumes tightly packed `[hi0, lo0, hi1, lo1, ...]` layout in both `result` and `expect`.

### `sources/virtualization-containers/qemu/tests/tcg/mips/include/test_utils_32.h`
- **Purpose:** Minimal checker for 32-bit test outputs.
- **Important symbols/config:**
  - `PRINT_RESULTS` toggle.
  - `check_results_32(...)` prints per-instruction summary and returns `0`/`-1`.
- **Dependencies:** `<stdio.h>`, `<stdint.h>`, `<inttypes.h>`, `<string.h>`.
- **Integration role:** Lightweight assertion/reporting utility for scalar 32-bit tests.
- **Risks:** Debug-print block (disabled by default) copies 8 bytes from a `uint32_t*` element, which would be unsafe/incorrect if enabled.
- **Study notes:** Normal validation path is simple equality over `test_count`; no per-case diagnostics unless code is extended.

### `sources/virtualization-containers/qemu/tests/tcg/mips/include/test_utils_64.h`
- **Purpose:** 64-bit counterpart of the test result checker with ISA/group/instruction labeling.
- **Important symbols/config:**
  - `PRINT_RESULTS` toggle.
  - `check_results_64(...)` with formatted table output and `0`/`-1` status.
- **Dependencies:** `<stdio.h>`, `<stdint.h>`, `<inttypes.h>`, `<string.h>`.
- **Integration role:** Standardized reporting for 64-bit instruction suites, aligned with 128-bit utility output style.
- **Risks:** Same `%llx` portability caveat as 128-bit helper.
- **Study notes:** Function is intentionally side-effect-light (count + print), making it easy to reuse in many test executables.

### `sources/virtualization-containers/qemu/tests/tcg/mips/include/wrappers_mips64r6.h`
- **Purpose:** Macro-generated inline-asm wrappers to execute specific MIPS64R6 instructions on memory-backed operands.
- **Important symbols/config:**
  - Generator macros:
    - `DO_MIPS64R6__RD__RS` for unary ops.
    - `DO_MIPS64R6__RD__RS_RT` for binary ops writing `rd`.
    - `DO_MIPS64R6__RT__RS_RT` for ops writing back to `rt` (CRC family included).
  - Exposes wrappers like `do_mips64r6_CLZ`, `..._DMUL`, `..._CRC32W`, etc.
- **Dependencies:** GCC-style inline asm, MIPS64R6 assembler support, `<string.h>` (`strncmp` for CRC path).
- **Integration role:** Bridge between C test harnesses and exact instruction encodings/semantics under QEMU TCG.
- **Risks:**
  - `DO_MIPS64R6__RD__RS_RT` uses `$t2` but does not list it in clobbers.
  - CRC handling emits `.set crc` via separate asm statement and does not restore assembler state (`.set pop` pattern absent).
- **Study notes:** Wrappers load/store via `ld`/`sd`, so caller-provided buffers must be properly aligned and sized.

### `sources/virtualization-containers/qemu/tests/tcg/mips/include/wrappers_msa.h`
- **Purpose:** Large macro suite generating inline wrappers for MIPS MSA vector instructions across many functional groups.
- **Important symbols/config:**
  - `reset_msa_registers()` zeroes `w0..w31` via `xor.v`.
  - Core wrapper templates model operand forms:
    - `DO_MSA__WD__WS`, `DO_MSA__WD__WD`, `DO_MSA__WD__WS_WT`, `DO_MSA__WD__WD_WT`, `DO_MSA__WD__WS_WD`.
  - Hundreds of concrete wrappers grouped by operation class (bit count/move/set, arithmetic, compare, dot product, pack/interleave, shift, logic, etc.).
- **Dependencies:** MSA-enabled toolchain/assembler and runtime CPU support; GCC-style inline asm.
- **Integration role:** Central execution layer for MSA TCG tests, letting C harnesses invoke exact vector mnemonics with controlled memory IO.
- **Risks:**
  - `DO_MSA__WD__WD` loads input into `$w11` but executes on `$w10`; input appears unused, so result may depend on prior `$w10` state.
  - Wrappers rely on fixed temp/vector registers; omission of explicit vector-register clobbers may depend on compiler/ABI assumptions.
- **Study notes:** The `__DDT` / `__DSD` suffix variants intentionally exercise aliasing/destructive operand forms, which is important for ISA-correctness testing.

