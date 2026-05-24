# Research: sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-pseudo-denormal.c

Source group: `group-036924-305601238675`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fyl2xp1.c`
- **Purpose:** Validates x87 `fyl2xp1` behavior (`st(1) * log2(st(0)+1)`) across many edge and randomized long-double inputs.
- **Important symbols/config:**  
  - `struct test { arg0, arg1, down, up }` with expected interval endpoints.  
  - `check_equal()` compares value and sign (distinguishes `+0.0` vs `-0.0`).  
  - Inline asm: `"fyl2xp1" : "=t"(ld_res) : "0"(arg0), "u"(arg1) : "st(1)"`.
- **Dependencies:** x87 extended precision (`long double` as 80-bit), GCC-style inline asm, libc `printf`.
- **Integration role:** Standalone correctness oracle for a difficult transcendental instruction in TCG i386/x87 emulation.
- **Risks:** Heavy dependence on exact x87 semantics and host toolchain ABI for `long double`; failures can be host/ABI-related, not only emulator bugs.
- **Study notes:** The `down/up` dual-expected results model 1-ULP boundary tolerance while still enforcing sign and special-value correctness.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-muldiv.h`
- **Purpose:** Macro-generated helpers for `mul/imul/div/idiv` family tests over byte/word/dword/(qword) widths.
- **Important symbols/config:**  
  - Requires `OP` macro predefinition.  
  - Uses `glue()` naming (`test_<op>{b,w,l,q}`).  
  - Captures flags via `pushf/popf`, outputs with `CC_MASK`.
- **Dependencies:** Included from `test-i386.c`; relies on macros there (`FMTLX`, `CC_MASK`, `glue`, `stringify`).
- **Integration role:** Reusable template layer to avoid duplicated inline asm per arithmetic opcode/width.
- **Risks:** Flag behavior for mul/div is subtle; inline-asm constraints or operand-size mismatches can silently skew results.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-pcmpistri.c`
- **Purpose:** Minimal correctness checks for SSE4.2 `pcmpistri` via intrinsic `_mm_cmpistri`.
- **Important symbols/config:**  
  - `union u` for byte and `__m128i` views.  
  - Uses immediate mode `0x4c` and checks returned index values `15/16`.
- **Dependencies:** `<nmmintrin.h>` (SSE4.2 intrinsics), compiler support for target instruction.
- **Integration role:** Fast smoke test for string-compare instruction decode/semantics in TCG i386.
- **Risks:** Very narrow case coverage; good for regression detection, not exhaustive semantics.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-pseudo-denormal.c`
- **Purpose:** Verifies x87 handling of pseudo-denormals and rounding interactions.
- **Important symbols/config:**  
  - Bit-level `union u` exposing `sig` + `sign_exp` of 80-bit value.  
  - `ld_pseudo_m16382` crafted with explicit fields.  
  - Changes x87 control word to round-up (`cw` bits `0x800`), tests `frndint`.
- **Dependencies:** x87 control-word instructions (`fnstcw`, `fldcw`, `frndint`), 80-bit `long double`.
- **Integration role:** Targets legacy/extreme floating-point formats where emulator bugs are common.
- **Risks:** Assumes specific x87 extended format layout; non-x87-compatible hosts/toolchains may behave differently.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-shift.h`
- **Purpose:** Macro-generated test harness for shifts/rotates (and double-shifts / bit-test family).
- **Important symbols/config:**  
  - Key toggles: `OP_SHIFTD`, `OP_NOBYTE`, `OP_CC`.  
  - `EXECSHIFT` macro emits asm for one-operand and two-operand variants.  
  - Masks `OF` when count != 1 because overflow is architecturally undefined.
- **Dependencies:** Included from `test-i386.c`, uses shared macros (`CC_*`, `FMTLX`, `i2l`, `glue`).
- **Integration role:** Core reusable machinery for broad flag/result validation across operand sizes and carry-in states.
- **Risks:** Shift-count masking/width semantics differ by instruction class; easy to misread output without tracking per-op rules.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-snan-convert.c`
- **Purpose:** Checks that signaling NaNs are quieted during float/double/long-double conversions.
- **Important symbols/config:**  
  - `__builtin_nans*` inputs.  
  - Bit-pattern classifiers: `issignaling_f/d/ld`.  
  - Conversion paths both to and from `long double`.
- **Dependencies:** IEEE bit-layout assumptions, 80-bit long-double field layout.
- **Integration role:** Ensures exception/NaN propagation rules in conversion ops align with x86 expectations.
- **Risks:** Potential typo-level issue: `f_res = ld_snan; if (issignaling_d(f_res))` calls double checker on float storage.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-sse-exceptions.c`
- **Purpose:** Large matrix test for MXCSR exception flags across SSE scalar arithmetic, compare, rounding, conversion, reciprocal/sqrt estimate ops.
- **Important symbols/config:**  
  - Exception bits `IE/ZE/OE/UE/PE`, `EXC` mask.  
  - MXCSR presets: `mxcsr_default = 0x1f80`, `mxcsr_ftz = 0x9f80` (FTZ enabled).  
  - Uses `ldmxcsr/stmxcsr` around each operation and exact flag checks.
- **Dependencies:** SSE/SSE2/SSE4.1 instructions (`roundss/roundsd`), host/compiler asm support.
- **Integration role:** High-value behavioral conformance suite for floating-point exception side effects in TCG.
- **Risks:** Host FPU environment assumptions can leak in; very strict per-op flag expectations may expose host differences as false positives.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-ssse3.c`
- **Purpose:** Basic demonstration/regression checks for SSSE3 (and one SSE4 `popcnt`) instructions with printed expected-style outputs.
- **Important symbols/config:**  
  - Exercises `pshufb`, `phsubsw`, `palignr`, `popcnt`.  
  - Uses inline asm with MMX/XMM registers and immediate constants.
- **Dependencies:** SSSE3/SSE4 availability; MMX state usage without explicit `emms` in this file.
- **Integration role:** Lightweight functional sanity test for selected SIMD instructions and operand forms.
- **Risks:** Output-oriented (not strict assert-driven except implicit value formatting); narrower than the more systematic suites.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-vm86.S`
- **Purpose:** 16-bit VM86 payload used by C harness to test DOS-int style behavior and IF handling.
- **Important symbols/config:**  
  - `vm86_code_start/end` exported bounds.  
  - `GET_OFFSET()` computes COM-style offsets from code base (`+0x100`).  
  - Installs custom int `0x90` vector and emits diagnostic output through DOS `int 0x21`.
- **Dependencies:** Consumed by vm86 test path in `test-i386.c`; expects Linux vm86 syscall environment when enabled.
- **Integration role:** Guest-side program image for vm86 integration tests (interrupt flow, IF/flags behavior).
- **Risks:** Highly kernel/version/environment-sensitive; currently disabled by default in main C file.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386.c`
- **Purpose:** Main comprehensive x86 instruction/flags/FPU/exception test driver for TCG i386.
- **Important symbols/config:**  
  - Macro framework: `glue`, `__init_call`, `CC_*`, `CC_MASK`, `i2l`.  
  - Includes template headers multiple times with different `OP` defines (`test-i386.h`, `test-i386-shift.h`, `test-i386-muldiv.h`).  
  - Feature toggles: `TEST_CMOV`, `TEST_FCOMI`, optional `TEST_SEGS`, `TEST_VM86`.  
  - Runs auto-registered initcall tests via `__start_initcall`/`__stop_initcall`.
- **Dependencies:** Linux-specific headers/syscalls for some paths (`ucontext`, `modify_ldt`, `vm86`), heavy inline asm, x87/SSE support.
- **Integration role:** Central umbrella test binary coordinating many subtests and templated opcode sweeps.
- **Risks:** Very architecture/ABI-specific; some branches only valid on i386 vs x86_64; signal-based exception tests are environment-fragile.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386.h`
- **Purpose:** Template for unary/binary ALU opcode tests (add/sub/xor/and/or/cmp/adc/sbb/inc/dec/neg/not).
- **Important symbols/config:**  
  - `EXECOP1`/`EXECOP2` macros issue asm, capture flags, print standardized traces.  
  - Conditional paths via `OP1` (unary) and `OP_CC` (carry-in test cases).  
  - Registers function pointer via `void *glue(_test_, OP) __init_call`.
- **Dependencies:** Must be included with `OP` (and optional flags) from `test-i386.c`.
- **Integration role:** Reusable generator for large ALU surface with minimal code duplication.
- **Risks:** Macro-heavy style can hide operand-constraint mistakes; correctness depends on include-time macro hygiene.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-mmx.c`
- **Purpose:** Executes generated MMX/SSE instruction snippets, compares before/after machine state, and reports diffs.
- **Important symbols/config:**  
  - `reg_state` captures MMX/XMM/GPR/flags/memory snapshots.  
  - `TestDef` table generated via included `TEST_FILE` (default `test-mmx.h`).  
  - `run_test()` loads full state into registers, calls naked test stub, stores state back, compares.
- **Dependencies:** x86_64-style register naming in inline asm, generated instruction list header, optional `EMMS` macro.
- **Integration role:** Generic execution harness for broad SIMD instruction corpus validation.
- **Risks:** Highly sensitive to calling convention/register clobber discipline; partial compare logic (`memcmp(..., 8)` on XMM) may miss half-register differences.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-mmx.py`
- **Purpose:** Code generator that reads `x86.csv` and emits `TEST(...)` entries for `test-mmx.h`.
- **Important symbols/config:**  
  - Filters by CPUID set from CLI args.  
  - Ignores selected ops (`EMMS`, `LDMXCSR`, etc.).  
  - Immediate-mask table (`imask`) controls generated imm8 variants for shuffle/insert/extract/align ops.  
  - Operand model classes (`MMArg`, `ArgRM`, `ArgMem`, `ArgImm8u`) + `InsnGenerator`.
- **Dependencies:** Python 3 stdlib (`csv`, `fnmatch`, `sys`), external `x86.csv` schema assumptions.
- **Integration role:** Maintains scalable, data-driven SIMD test expansion without manual asm curation.
- **Risks:** Generator correctness depends on CSV format/operand grammar; unsupported forms are silently skipped via `SkipInstruction`, potentially reducing coverage.

