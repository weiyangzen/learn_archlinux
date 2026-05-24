# Research: sources/virtualization-containers/qemu/tests/fp/fp-test-log2.c

Source group: `group-036824-2ef14aa6ca31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/fp/fp-bench.c`
- **Purpose**: Microbenchmark harness comparing host FP ops (`float`/`double` via libm/FPU) and QEMU softfloat ops (`float32/64/128`) for throughput in MFlops.
- **Important symbols/config**:
  - Enums: `op`, `precision`, `rounding`, `tester`.
  - Tunables: `OPS_PER_ITER` (50k), `duration` (`-d`, default 1s), op/precision/tester CLI flags.
  - RNG/input shaping: `xorshift64star`, `update_random_ops`, `fill_random`; filters to **normal** values only; `no_neg` for `sqrt`.
  - Benchmark dispatch: macro-generated `bench_*` functions and `bench_funcs[op][prec]`.
  - Softfloat behavior pins in `run_bench()` (NaN propagation/default NaN/FTZ policy) to Arm-like choices.
- **Dependencies**: `qemu/timer.h` (`get_clock`), `fenv.h` (`fesetround` for host), `fpu/softfloat.h` (all soft ops/status), glib/qemu asserts and helpers.
- **Integration role**: Standalone perf test binary (`fp-bench`) built in `meson.build`; complements correctness tests by measuring operation cost under selected rounding/tester mode.
- **Risks/gotchas**:
  - `PREC_QUAD` only valid with soft tester (host path lacks quad case and asserts).
  - Host `ROUND_TIEAWAY` unsupported; exits fatal.
  - Uses repeated same operands per inner loop (good for amortization, not realistic workload mix).
  - Potential typo-like assignments (`res.f = float32_mul...`, `res.f = float64_mul...`) rely on union aliasing intent.
- **Study notes**: Best read as two layers: CLI/state setup (`parse_args`, rounding mapping) then hot loop in `bench()`; macro generation explains function matrix quickly.

---

### `sources/virtualization-containers/qemu/tests/fp/fp-test-log2.c`
- **Purpose**: Focused validation for `float64_log2` in QEMU softfloat against host `log2`.
- **Important symbols/config**:
  - `ufloat64` union for bit-pattern + numeric view.
  - `compare()` computes bit-diff class (sign/exponent/fraction) and ULP distance.
  - Accepts up to 4 ULP for non-exact cases; exact checks for key constants (`0,1,2,4,2^64,+inf`).
  - Initializes `float_status` with specific NaN propagation/default NaN and nearest-even rounding.
- **Dependencies**: `math.h` (`log2`), `drand48`, `fpu/softfloat.h`.
- **Integration role**: Targeted regression test (`fp-test-log2`) separate from full TestFloat matrix.
- **Risks/gotchas**:
  - Randomized coverage is shallow (20k samples total) and non-deterministic (no explicit seed).
  - Host `log2` is treated as reference despite libm implementation variance; tolerance mitigates.
  - Early exit after 20 errors can hide broader failure distribution.
- **Study notes**: Good file for understanding expected accuracy policy and debug print format for FP mismatches.

---

### `sources/virtualization-containers/qemu/tests/fp/fp-test.c`
- **Purpose**: Main conformance driver using Berkeley TestFloat infrastructure to compare QEMU softfloat wrappers vs “slowfloat” reference implementations across many ops/types/modes.
- **Important symbols/config**:
  - CLI controls: max errors (`-e`), initial exception flags (`-f vioux`), thoroughness (`-l`), rounding (`-r`/`all`), verbosity/stop flags.
  - Core orchestration: `parse_args()` builds `test_ops` and `round_modes`; `run_test()` iterates op × rounding × extF80 precision × tininess.
  - `do_testfloat()` massive op dispatcher binding each opcode to matching `test_*` loop and wrapped QEMU function.
  - Policy filters: `is_allowed()` excludes unsupported combinations (notably `round_odd` with extF80 ops).
  - Status plumbing: `qsf` global float status; `slow_clear_flags`/`qemu_clear_flags` unify exception handling semantics.
- **Dependencies**:
  - QEMU softfloat (`fpu/softfloat.h`) and local bridge `wrap.c.inc`.
  - TestFloat headers/modules: `functions.h`, `genCases.h`, `verCases.h`, `testLoops.h`, `slowfloat.h`, `fail.h`, `writeCase.h`.
- **Integration role**: Backbone of FP CI suite; invoked by many Meson tests with operation subsets and round-mode sweeps.
- **Risks/gotchas**:
  - Large switch has many `not_implemented()` branches; coverage gaps are intentional but easy to miss.
  - Global mutable state (`qsf`, testfloat globals) makes parallel/threaded reuse unsafe.
  - Long-runtime combinations (`-l 2 -r all`) can be extremely expensive.
- **Study notes**: Start from `run_test()` loop structure, then inspect `do_testfloat()` only for operations of interest; wrapper behavior is in `wrap.c.inc`.

---

### `sources/virtualization-containers/qemu/tests/fp/meson.build`
- **Purpose**: Build/test wiring for FP validation and benchmarking binaries.
- **Important symbols/config**:
  - Platform guards: skip directory unless `CONFIG_TCG`; skip on Windows due to `FLOAT128` namespace collisions.
  - Subprojects: required `berkeley-softfloat-3` and `berkeley-testfloat-3` with explicit define sets (`sfcflags`, `tfcflags`).
  - Common compile flags (`fpcflags`): `-DHW_POISON_H`, `-DTARGET_ARM`, warning workaround.
  - Test matrices: `softfloat_conv_tests`, `softfloat_tests`; generated Meson `test()` entries with per-test timeouts (`slow_fp_tests`).
  - Binaries: `fp-test`, `fp-bench`, `fp-test-log2`.
- **Dependencies**: QEMU utility dep (`qemuutil`) plus imported softfloat/testfloat libs.
- **Integration role**: Declares how CI exercises broad correctness slices, slow-path tests (`mulAdd`), and targeted log2 test.
- **Risks/gotchas**:
  - Runtime heavily depends on args/timeouts; some exhaustive modes intentionally not default.
  - Missing extF80 `mulAdd` test explicitly documented (`FIXME`).
  - Hard requirement on subprojects can fail build if not available.
- **Study notes**: Use this file to map which operations are actually run in default CI vs manual deep runs.

---

### `sources/virtualization-containers/qemu/tests/fp/platform.h`
- **Purpose**: Minimal compatibility header expected by imported TestFloat-derived code.
- **Important symbols/config**:
  - Defines `LITTLEENDIAN` when `!HOST_BIG_ENDIAN`.
  - Defines `INLINE` as `static inline`.
  - Includes `qemu/compiler.h` for host-endianness/compiler macros.
- **Dependencies**: QEMU compiler/platform macros.
- **Integration role**: Glue layer so upstream-style TestFloat sources compile cleanly in QEMU tree.
- **Risks/gotchas**: Tiny but foundational; wrong endianness macro would corrupt multiword FP layouts/interop.
- **Study notes**: Read alongside wrapper conversions for extF80/f128 where layout matters most.

---

### `sources/virtualization-containers/qemu/tests/fp/wrap.c.inc`
- **Purpose**: Adapter layer making QEMU softfloat APIs/signatures/layouts compatible with TestFloat harness expectations.
- **Important symbols/config**:
  - Semantic mappings: `sf_tininess_to_qemu`, `sf_rounding_to_qemu`, `qemu_flags_to_sf`.
  - Representation converters: `qemu_to_soft80`, `soft_to_qemu80`, `qemu_to_soft128`, `soft_to_qemu128`.
  - Large macro-generated wrapper families for:
    - float↔float conversions, int↔float conversions,
    - round-to-int variants,
    - binary/unary ops (`add/sub/mul/div/rem/sqrt`, `mulAdd`),
    - comparisons (quiet/signaling, relational) across f16/f32/f64/extF80/f128.
  - Uses global `qsf` (defined in `fp-test.c`) for rounding/flags context.
- **Dependencies**: QEMU softfloat entrypoints/types and TestFloat typedef conventions; included directly in `fp-test.c` (not standalone TU).
- **Integration role**: Critical interoperability bridge enabling reuse of TestFloat generators/verifiers without rewriting the framework.
- **Risks/gotchas**:
  - Type-punning via pointer casts is pervasive; relies on compatible layouts/ABI assumptions.
  - Some wrappers ignore `exact` argument by design (documented), so behavior differs from full TestFloat API contract.
  - Macro-heavy style can hide subtle mapping mistakes; conversion correctness is high-impact.
- **Study notes**: Validate in three passes: mode/flag mapping, value-layout conversion, then per-operation wrappers; this catches most integration bugs quickly.

