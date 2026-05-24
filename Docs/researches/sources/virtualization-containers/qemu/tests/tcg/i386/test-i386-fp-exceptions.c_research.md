# Research: sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fp-exceptions.c

Source group: `group-036921-fada56220745`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/i386/Makefile.softmmu-target`
- **Purpose:** Build/run i386 **system-mode** TCG tests as tiny freestanding kernels.
- **Important symbols/config:** `CRT_OBJS=boot.o`, `LINK_SCRIPT=.../kernel.ld`, `-melf_i386`, `-nostdlib`, `-static`, `QEMU_OPTS += ... isa-debugcon ... isa-debug-exit ... -kernel`.
- **Dependencies:** boot assembly (`boot.o`), minilib objects/includes (`MINILIB_*`), linker script.
- **Integration role:** Provides the bare-metal build/link/run path used by i386 softmmu tests; extends `TESTS`/`EXTRA_RUNS` via multiarch lists.
- **Risks:** Very brittle to linker-script/ABI drift; freestanding flags mean normal libc assumptions do not apply.
- **Study notes:** Read `kernel.ld` and `boot.S` next to understand entrypoint/memory layout and exit signaling via port `0xf4`.

## `sources/virtualization-containers/qemu/tests/tcg/i386/Makefile.target`
- **Purpose:** Build orchestration for i386 linux-user style test binaries and generated-vector tests.
- **Important symbols/config:** `config-cc.mak` probes `-fno-pie`; `SKIP_I386_TESTS`; per-test `CFLAGS`/`QEMU_OPTS`; `TESTS=$(MULTIARCH_TESTS) $(I386_TESTS)`; generated headers `test-avx.h/test-mmx.h/test-3dnow.h`.
- **Dependencies:** Python generators (`test-avx.py`, `test-mmx.py`), `x86.csv`, cross-compiler capabilities, `QEMU` runtime CPU model (`-cpu max`).
- **Integration role:** Central test list curation, per-test feature gating, and codegen hookup.
- **Risks:** Feature mismatch if compiler supports flags but emulator CPU model does not (or vice versa); conditional skip logic can hide regressions.
- **Study notes:** `test-i386` has special no-PIE + 16-bit/VM86 linkage path; verify generated headers are refreshed when `x86.csv` changes.

## `sources/virtualization-containers/qemu/tests/tcg/i386/README`
- **Purpose:** High-level intent and scope of key i386 guest test programs.
- **Important symbols/config:** Describes `test-i386`, `test-avx`, `linux-test`, and others; notes `modify_ldt()` and `vm86()` usage.
- **Dependencies:** Linux syscall behaviors and host support for legacy x86 modes.
- **Integration role:** Human map for what behavioral domains each test stresses.
- **Risks:** Several sections are minimal/stubby; coverage understanding should come from source + make rules, not README alone.
- **Study notes:** Use this as orientation only; cross-check against `Makefile.target` for actual executed set.

## `sources/virtualization-containers/qemu/tests/tcg/i386/float_convd.conf`
- **Purpose:** Large expected-data matrix for float conversion behavior under multiple rounding modes.
- **Important symbols/config:** Blocks like `### Rounding to nearest/upwards/downwards/to zero`; status tags `OK`, `INEXACT`, `UNDERFLOW`, `OVERFLOW`, `INVALID`.
- **Dependencies:** x87/SSE conversion semantics and exception-flag model.
- **Integration role:** Oracle-style input/output expectations for conversion test tooling.
- **Risks:** Dense hand-maintained data; duplicate-looking rows and subtle bit-pattern labels are easy to mis-edit.
- **Study notes:** Treat as golden spec data; validate generator/parser assumptions before changing format.

## `sources/virtualization-containers/qemu/tests/tcg/i386/float_convs.ref`
- **Purpose:** Reference output for single→double/int/uint conversion tests across rounding modes.
- **Important symbols/config:** Same rounding sections and exception tags; canonicalized textual format (`from single`, `to double`, integer targets).
- **Dependencies:** Test runner diffing expected textual output.
- **Integration role:** Baseline file used for regression comparisons.
- **Risks:** Tiny formatting drift breaks diffs even when numeric semantics are unchanged.
- **Study notes:** Compare with `.conf` when debugging; `.ref` appears to be final expected transcript.

## `sources/virtualization-containers/qemu/tests/tcg/i386/hello-i386.c`
- **Purpose:** Minimal freestanding i386 userspace syscall smoke test.
- **Important symbols/config:** Inline `int 0x80` wrappers for `write` and `exit`; custom `_start`.
- **Dependencies:** Linux i386 syscall ABI (`__NR_write`, `__NR_exit`), no libc startup.
- **Integration role:** Sanity check for basic execution/syscall plumbing in test environment.
- **Risks:** Inline asm register choreography is ABI-sensitive; no runtime safety net.
- **Study notes:** Pairs with Makefile’s `-ffreestanding -nostdlib` path.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-3dnow.c`
- **Purpose:** Reuse MMX test harness for 3DNow instruction set.
- **Important symbols/config:** `#define EMMS "femms"`, `#define TEST_FILE "test-3dnow.h"`, include `test-mmx.c`.
- **Dependencies:** Generated header `test-3dnow.h`.
- **Integration role:** Thin specialization layer selecting opcode set + end-of-MMX instruction.
- **Risks:** Highly coupled to `test-mmx.c` preprocessor contract.
- **Study notes:** Most behavior lives in shared MMX harness and generated header.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-aes.c`
- **Purpose:** AES-NI instruction validation via intrinsic-based micro-tests.
- **Important symbols/config:** Implements callbacks (`test_SB_SR`, `test_SB_SR_MC_AK`, `test_ISB_ISR`, `test_IMC`, `test_ISB_ISR_IMC_AK`); includes `test-aes-main.c.inc`.
- **Dependencies:** `<immintrin.h>`, build flags `-msse2 -maes`.
- **Integration role:** Supplies instruction-specific primitives to shared multiarch AES test harness.
- **Risks:** `test_MC` and `test_ISB_ISR_AK_IMC` return `false` (intentionally unimplemented paths) and rely on harness behavior.
- **Study notes:** Confirm how `false` is interpreted in `test-aes-main.c.inc` before extending.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-avx.c`
- **Purpose:** Core AVX/SSE instruction-state differential harness.
- **Important symbols/config:** `reg_state` snapshot, inline asm loader/storer macros (`MMREG`, `YMMREG`, `REG`), generated `TEST(...)` expansion from `test-avx.h`, `run_test`/`compare_state`.
- **Dependencies:** Generated instruction list, 64-bit inline asm support, aligned vector structs.
- **Integration role:** Executes thousands of generated instruction forms and prints only state deltas.
- **Risks:** Hard-coded struct offset assumptions in asm are brittle; any `reg_state` layout change can silently corrupt comparisons.
- **Study notes:** If touching struct fields, re-derive every offset constant in the asm templates.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-avx.py`
- **Purpose:** Generate `test-avx.h` from opcode metadata (`x86.csv`).
- **Important symbols/config:** `archs` allowlist, `ignore` set, immediate-mask map `imask`, argument model classes (`XMMArg`, `ArgRM`, `ArgVSIB`, etc.), `InsnGenerator`.
- **Dependencies:** Python3, CSV schema of `x86.csv`, glob-style opcode matching.
- **Integration role:** Converts declarative opcode rows into concrete instruction permutations used by `test-avx.c`.
- **Risks:** Schema/format drift in CSV or opcode naming can silently drop coverage via `SkipInstruction`.
- **Study notes:** Generation strategy intentionally samples aliasing/memory/immediate combinations rather than exhaustive Cartesian expansion.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-flags.c`
- **Purpose:** Validate EFLAGS behavior across faulting memory ops and signal delivery.
- **Important symbols/config:** SIGSEGV handler reads `REG_EFL` from `ucontext`, page-protection choreography with `mmap`/`mprotect`, inline asm with `sahf`, `sub`, `pushf`.
- **Dependencies:** Linux signal/ucontext ABI on x86_64 host build.
- **Integration role:** Checks that fault path and resumed execution preserve expected flag semantics.
- **Risks:** Architecture/ucontext field assumptions are platform-specific.
- **Study notes:** Assertion masks only selected bits (OF before `sub` treated as don’t-care).

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-adcox.c`
- **Purpose:** Test `ADCX`/`ADOX` dual-carry semantics and independence of CF/OF chains.
- **Important symbols/config:** `CC_C`, `CC_O`; two orderings (`test_adcx_adox`, `test_adox_adcx`); exhaustive 16-case input matrix.
- **Dependencies:** BMI2-capable target CPU model (`-cpu max` in make rules).
- **Integration role:** Verifies tricky flag interactions critical for big-integer carry chains.
- **Risks:** Inline asm constraints are subtle; compiler/register allocation changes can invalidate assumptions if modified carelessly.
- **Study notes:** Keep both instruction orders; they catch asymmetric flag propagation bugs.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-bmi2.c`
- **Purpose:** Functional checks for BMI2 bit-manipulation instructions (32/64-bit forms).
- **Important symbols/config:** Macro-generated wrappers (`insn1*`, `insn2*`), many assertions for `pext/pdep/andn/bextr/bzhi/rorx/sarx/shlx/shrx/blsi/blsmsk/blsr`.
- **Dependencies:** Assembler support for BMI2 mnemonics; target CPU feature exposure.
- **Integration role:** Compact oracle for arithmetic/bitfield semantics including edge-case shift widths and masks.
- **Risks:** Portability sensitivity around predefined architecture macros and instruction availability.
- **Study notes:** 32-bit and 64-bit expected values are both present; good reference when debugging translator width bugs.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-code16.S`
- **Purpose:** 16-bit code blob used by `test-i386` to validate mode switches/calls/jumps/stack ops.
- **Important symbols/config:** `.code16`, exported offsets (`code16_func1/2/3`), far `lcall/ljmp`, `data32 lret`, CS-relative indirect far targets.
- **Dependencies:** Consumer C harness that calls entry offsets relative to `code16_start`.
- **Integration role:** Exercises translator/emulator correctness for legacy 16-bit control flow semantics.
- **Risks:** Offset math and segment assumptions are fragile; tiny edits can break call tables.
- **Study notes:** Symbols are offsets, not normal function addresses.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-f2xm1.c`
- **Purpose:** Numerical conformance test for x87 `f2xm1`.
- **Important symbols/config:** Large vector of `{arg, down, up}`; accepts either bound to tolerate last-bit rounding variance; `check_equal` preserves signed-zero distinction.
- **Dependencies:** Long-double/x87 execution path.
- **Integration role:** Detects precision/rounding regressions in transcendental microcode emulation.
- **Risks:** Huge static dataset is hard to audit manually; failures need tooling to localize patterns.
- **Study notes:** “down/up” pattern indicates expected result may differ by 1 ulp depending on rounding details.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fbstp.c`
- **Purpose:** Validate x87 `fbstp` packed-BCD conversion, edge handling, and invalid-result encoding.
- **Important symbols/config:** Tests `-0`, fractional, large finite, infinities/nans/invalid encodings; expects sentinel bytes `... c0 ff ff` for invalid/out-of-range.
- **Dependencies:** x87 BCD store semantics and long-double bit layout.
- **Integration role:** Guards rarely used but architecturally specified conversion path.
- **Risks:** Depends on specific indefinite-result encoding and crafted invalid long-double bit patterns.
- **Study notes:** Sign-bit masking before compare is deliberate for `-0` cases.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fisttp.c`
- **Purpose:** Validate truncating integer stores `fisttpl`/`fisttpll` on exceptional inputs.
- **Important symbols/config:** Checks that overflow/inf/nan/invalid produce `INT32_MIN`/`INT64_MIN`.
- **Dependencies:** SSE3-era `fisttp` behavior implemented via x87 path.
- **Integration role:** Small focused regression test for trapless “indefinite integer” results.
- **Risks:** Heavily tied to architectural convention for invalid conversion outputs.
- **Study notes:** Complements broader exception matrix in `test-i386-fp-exceptions.c`.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fldcst.c`
- **Purpose:** Verify x87 constant-load instructions under all rounding modes.
- **Important symbols/config:** Repeated `fnstcw/fldcw` for nearest/down/up/zero, then `fldl2t/fldl2e/fldpi/fldlg2/fldln2` exact hex checks.
- **Dependencies:** x87 control-word handling and constant ROM values.
- **Integration role:** Ensures both constants and rounding-mode application are faithfully emulated.
- **Risks:** Extremely precise expected literals; any control-word mishandling fails many cases.
- **Study notes:** Good diagnostic for bugs in rounding control bits (`0xc00`) and constant decode.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fp-exceptions.c`
- **Purpose:** Broad x87 floating-point exception compliance suite.
- **Important symbols/config:** Exception masks `IE/ZE/OE/UE/PE`; exhaustive operations (`add/sub/mul/div/fsqrt/frndint/f{,u}com/fxtract/fscale/fistp/fisttp/fbstp`), `fnclex`/`fnstsw` checks.
- **Dependencies:** Accurate status-word flag behavior and nuanced NaN/inf/invalid long-double handling.
- **Integration role:** High-value semantic guardrail for TCG x87 correctness across arithmetic, conversion, and special-case instructions.
- **Risks:** Dense and repetitive; easy to break via minor semantic drift in one helper path.
- **Study notes:** Use failing label strings as precise breadcrumbs; this file is the best map of expected x87 exception contracts in the suite.

