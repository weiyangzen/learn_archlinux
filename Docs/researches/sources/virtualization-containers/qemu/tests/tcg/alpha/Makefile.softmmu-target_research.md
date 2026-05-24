# Research: sources/virtualization-containers/qemu/tests/tcg/alpha/Makefile.softmmu-target

Source group: `group-036913-6fe61e4b69b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/alpha/Makefile.softmmu-target`
- Purpose: Builds and runs Alpha **system-mode** TCG tests from `tests/tcg/alpha/system`, with custom CRT/linker setup for bare-metal style test binaries.
- Important symbols/config:
- `ALPHA_SYSTEM_SRC`, `VPATH`: locate system test sources.
- `CRT_OBJS=boot.o`: shared boot/helper object for all tests.
- `LINK_SCRIPT=.../kernel.ld`, `LDFLAGS=-Wl,-T...`: force linker script layout.
- `CFLAGS+=-nostdlib -g -O1 -mcpu=ev6 $(MINILIB_INC)`: no host libc, target-specific CPU tuning.
- `LDFLAGS+=-static -nostdlib $(CRT_OBJS) $(MINILIB_OBJS) -lgcc`: static, custom runtime + compiler helper lib.
- `memory: CFLAGS+=-DCHECK_UNALIGNED=0 -mbwx`: special-case flags for one test.
- `QEMU_OPTS+=-serial chardev:output -kernel`: run tests as kernels, serial output capture.
- Dependencies: GCC cross-toolchain for Alpha, `MINILIB_OBJS`, linker script, boot assembly, QEMU test harness variables (`SRC_PATH`, `TESTS`, `MULTIARCH_TESTS`).
- Integration role: Plugs Alpha system tests into generic TCG build/run flow while overriding link/runtime model.
- Risks:
- `-nostdlib`/custom CRT can hide ABI/runtime assumptions; failures may be link/runtime subtle.
- Heavy reliance on GNU make variable layering; upstream changes to shared test infra can break this fragment.
- Study notes: Compare with other arch `Makefile.softmmu-target` files to understand shared conventions (`CRT_OBJS`, `QEMU_OPTS`, minilib usage).

### `sources/virtualization-containers/qemu/tests/tcg/alpha/Makefile.target`
- Purpose: Defines Alpha **user-mode/target** TCG tests and per-test compile tweaks.
- Important symbols/config:
- `ALPHA_TESTS=hello-alpha test-cond test-cmov test-ovf test-cvttq`.
- `test-cmov` reuses `test-cond.c` with `EXTRA_CFLAGS=-DTEST_CMOV` to switch instruction family.
- `test-plugin-mem-access: CFLAGS+=-mbwx` forces byte load/store generation.
- `run-test-cmov: test-cmov` ensures explicit run dependency.
- Dependencies: shared TCG make variables (`SRC_PATH`, `TESTS`, `CFLAGS`, `LDFLAGS`), C toolchain supporting Alpha ISA options.
- Integration role: Registers Alpha test executables into the global test list and maps source-to-variant build logic.
- Risks:
- Variant behavior depends on preprocessor macro (`TEST_CMOV`); easy to misread coverage if only one binary is run.
- ISA flag differences (`-mbwx`) can alter generated code paths materially.
- Study notes: `test-cond` and `test-cmov` are the same source with different asm templates; keep that mental model when debugging failures.

### `sources/virtualization-containers/qemu/tests/tcg/alpha/hello-alpha.c`
- Purpose: Minimal smoke test that verifies Alpha binary execution and syscall path by writing `"hello\n"` to stdout.
- Important symbols/config:
- `write(1, "hello\n", 6)` from `<unistd.h>`.
- Dependencies: POSIX `write` syscall ABI through emulation/runtime.
- Integration role: Baseline sanity check; likely catches gross execution/startup issues before ISA-semantic tests.
- Risks: Very low coverage; passing does not validate arithmetic/FP/branch correctness.
- Study notes: Useful first triage signal in test runs; if this fails, investigate loader/syscall/emulation basics before instruction-level tests.

### `sources/virtualization-containers/qemu/tests/tcg/alpha/test-cond.c`
- Purpose: Validates Alpha conditional branch or conditional move semantics across multiple predicates.
- Important symbols/config:
- Macro-generated test funcs via `TEST_COND(N)` for `eq ne ge gt lbc lbs le lt`.
- Two compile-time modes:
- Default: inline asm branch form `b<N> ...`.
- `TEST_CMOV`: inline asm conditional move form `cmov<N> ...`.
- `vectors[]`: table-driven expected results for input values (`0`, `1`, `-1`).
- `main`: executes vectors, prints `"Failed\n"` on first mismatch else `"OK\n"`.
- Dependencies: Alpha inline asm mnemonics (`b*`, `cmov*`, `unop`), macro flag supplied by `Makefile.target`.
- Integration role: Core ISA semantic check for condition evaluation in both control-flow and data-flow forms.
- Risks:
- Inline asm constraints are minimal; compiler/optimizer interactions could affect fragile tests.
- `unop` and register assumptions are architecture-specific and non-portable by design.
- Study notes: Read alongside `test-cmov` build rule; same logic validates two instruction classes with one expectation table.

### `sources/virtualization-containers/qemu/tests/tcg/alpha/test-cvttq.c`
- Purpose: Tests `cvttq/svic` (floating-point to quadword integer conversion) plus FP exception/status flag behavior in FPCR.
- Important symbols/config:
- FPCR bitmask definitions (`FPCR_IOV`, `FPCR_INE`, `FPCR_INV`, etc.) and `FPCR_STATUS_MASK`.
- `test_cvttq`: resets FPCR state (`mt_fpcr`), executes conversion, reads FPCR (`mf_fpcr`), returns value + masked exception bits.
- Uses `excb` barriers around FPCR operations/conversion.
- Test matrix `T[]` includes normal, fractional, boundary, overflow, infinity, NaN cases with expected result/flags.
- Dependencies: Alpha FP instructions/register model via inline asm; `printf` for detailed failure diagnostics.
- Integration role: High-value correctness test for nuanced FP conversion and exception signaling in TCG.
- Risks:
- FP environment/exception semantics are subtle; mismatches may come from emulation bugs or host/toolchain codegen effects.
- Assumes specific FPCR reset/status behavior; architecture revisions or model differences could affect expectations.
- Study notes: This file is stronger oracle-style testing than simple pass/fail, since it validates both numeric output and status flags.

### `sources/virtualization-containers/qemu/tests/tcg/alpha/test-ovf.c`
- Purpose: Checks overflow-trapping arithmetic instruction form `subq/v` produces expected result for a chosen operand pair.
- Important symbols/config:
- `test_subqv(long a, long b)` executes inline asm `subq/v`.
- Single-entry `vectors[]` with expected signed 64-bit result.
- `main` iterates vectors, emits `"Failed\n"` on mismatch, then always emits `"OK\n"` and returns `0`.
- Dependencies: Alpha arithmetic overflow instruction semantics, `<unistd.h>` `write`.
- Integration role: Targeted arithmetic/overflow-path regression guard.
- Risks:
- Test harness behavior is weak: it does not return nonzero on failure and still prints `"OK\n"` after failure, which can mask issues in log-only workflows.
- Single test vector offers narrow coverage.
- Study notes: If expanding this test, first fix pass/fail signaling to avoid false positives in automated pipelines.

