# Research: sources/base-system/glibc/math/README.libm-test

Source group: `group-002430-4780e3001928`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/math/Makefile`

- **Purpose**: Central build/test orchestration for glibc `math/` (`libm`, math headers, generated wrappers, and a very large multi-type test matrix).
- **Important symbols/configuration**:
  - Type system and expansion: `types`, `test-types`, `type-foreach`, `type-basic-foreach`.
  - Function sets: `libm-support`, `libm-calls`, `libm-compat-calls`, `libm-narrow-fns`.
  - Generated artifacts: `gen-libm-templates.stmp`, `libm-test-*.c`, `libm-test-ulps.h`, tgmath3 test sources.
  - Conditional feature flags: `build-mathvec`, `long-double-fcts`, `float128-fcts`, `float128-alias-fcts`, `build-math-static-tests`, `have-test-clang`.
  - Extensive per-file `CFLAGS-* += -fno-builtin-*` to prevent compiler builtin folding and preserve intended libm behavior/testing.
- **Dependencies**:
  - Included make infra: `../Makeconfig`, `../Rules`, `$(o-iterator)`.
  - Generators/tools: `gen-libm-test.py`, `gen-tgmath-tests.py`, shell tools (`sed`, `grep`), Python.
  - Libraries/components: `libm`, optional `libmvec`, `shared-thread-library`.
- **Integration role**:
  - Produces both runtime artifacts (libm/libm linker scripts when mathvec is enabled) and exhaustive test binaries across scalar/vector, dynamic/static, and multiple floating types.
  - Bridges shared `libc`/`libm` math objects via `m_` wrappers and symbol-placement rules.
- **Risks / maintenance hot spots**:
  - Very high complexity from recursive variable expansion and conditional type inclusion; easy to break cross-arch behavior.
  - Huge hand-maintained `CFLAGS-*` lists risk drift/omissions when adding new functions or type variants.
  - Duplicate entries appear in generation lists (e.g., repeated `k_casinhF`, `s_csinhF`), worth auditing for intent vs accidental duplication.
  - Subtle correctness coupling between generated tests, ULP tables, and compiler flags.
- **Study notes**:
  - Read in passes: type expansion model -> generation rules -> test matrix construction -> special-case flags.
  - Verify behavior by tracing one function family (e.g., `exp*`) through `libm-calls`, generation, symbol placement, and test source generation.

---

### `sources/base-system/glibc/math/README.libm-test`

- **Purpose**: Conceptual guide to the libm test framework, especially generated testcases and ULP-tolerance handling.
- **Important symbols/configuration**:
  - Core inputs: `libm-test-<func>.inc`, `auto-libm-test-out-<func>`, `libm-test-ulps`.
  - Generators: `gen-libm-test.py`, `gen-auto-libm-tests`.
  - Tolerance policy: up to 9 ULP (13 for IBM long double) not considered regression by default.
  - Macro schema for testcase signatures (`TEST_f_f`, type-code legend including pointer/aux-output forms).
- **Dependencies**:
  - Python generation scripts and sysdeps-provided `libm-test-ulps` fragments.
  - Runtime test drivers per type (`test-double-*`, `test-float-*`, `test-ldouble-*`).
- **Integration role**:
  - Documents how architecture-independent templates become target-specific tests and tolerance tables used by the Makefile-driven suite.
- **Risks / maintenance hot spots**:
  - ULP thresholds can mask regressions if too loose.
  - Multiple merged ULP files can introduce hard-to-track overrides.
  - Function names in output may differ from concrete typed function called, which can confuse debugging.
- **Study notes**:
  - Keep this doc aligned with `gen-libm-test.py` behavior and macro/type code conventions in `.inc` files.
  - Use `-u` output flow + pretty-print tooling when updating tolerance baselines.

---

### `sources/base-system/glibc/math/Versions`

- **Purpose**: Symbol version script defining exported `libc`/`libm` ABI surface across GLIBC version nodes.
- **Important symbols/configuration**:
  - Separate blocks for `libc` and `libm`.
  - Historical version nodes (`GLIBC_2.0` through newer nodes like `GLIBC_2.44`).
  - Conditional inclusion: `%include <float128-abi.h>`, `%ifdef FLOAT128_VERSION`.
  - Explicit ABI transition notes (e.g., delayed `exp2l`, SVID-compat behavior removals, `totalorder` signature change, `fromfp` return-type/version changes).
- **Dependencies**:
  - Build-time preprocessing/macros controlling float128-related exports.
  - Sysdeps overrides (noted for some symbols like `exp2l`).
- **Integration role**:
  - ABI contract authority for dynamic linking compatibility and symbol evolution of math APIs.
- **Risks / maintenance hot spots**:
  - Any symbol movement between version nodes is ABI-sensitive and high risk.
  - Conditional float-type exports vary by configuration, increasing matrix complexity.
  - Backward-compatibility exceptions (legacy behavior/versioned symbols) require careful regression testing.
- **Study notes**:
  - When adding/changing math APIs, update this file with explicit versioning strategy first.
  - Cross-check against Makefile-generated objects and test coverage for new exported families.

---

### `sources/base-system/glibc/math/atest-exp.c`

- **Purpose**: Static math accuracy test for `exp`, comparing libm results against a local multiprecision reference implementation.
- **Important symbols/configuration**:
  - Precision/control: `FRAC=128`, `TOL=80`, `N2=17`, `SZ` from GMP limb size.
  - Reference path: `exp_mpn` computes series `sum(x^n/n!)` using GMP low-level `mpn_*`.
  - Pass/fail heuristic: compares effective matching bits (`e2s - e3s`), counts `<53` as failure, `==53` as error.
  - Extra anchor check: compares computed `exp(1)` against hardcoded 101-hex-digit constant `exp1`.
- **Dependencies**:
  - `libm` (`exp`, `pow`), GMP (`mpn_mul_n`, `mpn_divmod_1`, etc.), glibc `test-skeleton.c`.
- **Integration role**:
  - Included in static tests to validate numerical quality and detect precision regressions in exp implementation.
- **Risks / maintenance hot spots**:
  - Hardcoded thresholds/constants and fixed-point assumptions are brittle if precision model changes.
  - Uses `double` conversion path to build comparison value, so interpretation is tied to host `double` semantics.
- **Study notes**:
  - Good reference for how glibc builds independent high-precision oracles without MPFR.
  - Review together with Makefile comments about static linking and internal GMP access.

---

### `sources/base-system/glibc/math/atest-exp2.c`

- **Purpose**: Static accuracy test for `exp2`, using GMP-based reference (`2^x = exp(x * ln2)`).
- **Important symbols/configuration**:
  - Similar framework to `atest-exp.c` with denser sweep (`N2=18`) and longer timeout.
  - Constants stored as limb arrays (`mp_exp1`, `mp_log2`) via `LIMB64`/`CONSTSZ` macros, portable across 32/64-bit GMP limbs.
  - `exp2_mpn` multiplies argument by `mp_log2` then reuses `exp_mpn`.
- **Dependencies**:
  - `libm` (`exp2`, `pow`), GMP low-level limb ops, `test-skeleton.c`.
- **Integration role**:
  - Accuracy/regression guard for `exp2` behavior against independent multiprecision computation.
- **Risks / maintenance hot spots**:
  - Limb-format macro assumptions (`BITS_PER_MP_LIMB`) must stay consistent with GMP build config.
  - Precision/error criteria mirror `atest-exp`; any policy change should stay synchronized.
- **Study notes**:
  - Demonstrates reusable oracle style: convert target function into composition over one trusted high-precision primitive.

---

### `sources/base-system/glibc/math/atest-sincos.c`

- **Purpose**: Static combined accuracy test for `sin`/`cos` across a dense interval, using a multiprecision iterative method.
- **Important symbols/configuration**:
  - Sweep density: `N2=20`; fixed-point precision `FRAC=128`.
  - Reference kernel: `sincosx_mpn` iterative update (Runge-Kutta-style comment) over small step deltas.
  - Error accounting split by function: separate sin/cos `errors`, `failures`, and max error tracking.
  - Anchor check against hardcoded 100-hex-digit constants for `sin(1)` and `cos(1)`.
- **Dependencies**:
  - `libm` (`sin`, `cos`, `pow`), GMP `mpn_*`, `test-skeleton.c`.
- **Integration role**:
  - High-volume numerical regression detector for paired trig behavior and accumulated error characteristics.
- **Risks / maintenance hot spots**:
  - Complex macro-heavy inner iteration (`add_shift_mulh`, `summ`) is hard to audit and easy to break.
  - Incremental path depends on previous `x` (`ox`) state; subtle bugs can cascade through sweep.
- **Study notes**:
  - Useful for understanding glibc’s historical in-tree numerical test oracles that avoid external high-precision runtime deps.
  - If refactoring, preserve the exact fixed-point scaling and bit-size error metric semantics.

