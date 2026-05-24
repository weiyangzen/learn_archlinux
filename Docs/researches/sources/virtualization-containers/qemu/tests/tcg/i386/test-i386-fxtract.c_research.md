# Research: sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fxtract.c

Source group: `group-036922-60253307c6c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fpatan.c`
- **Purpose:** Validates x87 `fpatan` behavior over a very large corpus of edge and random `long double` input pairs.
- **Important symbols/config:**
  - `struct test { arg0, arg1, down, up; }` stores input and an acceptable output interval.
  - `tests[]` includes directed corner cases (zeros, infinities, sign cases) plus many generated vectors.
  - `check_equal()` compares value and sign, so `+0.0` vs `-0.0` is treated correctly.
  - Inline asm: `fpatan` with `"0"`/`"u"` x87 stack constraints and `"st(1)"` clobber.
- **Dependencies:** C runtime (`stdio.h`), compiler support for x87 inline asm, `long double` semantics on i386/x87.
- **Integration role:** This is a strict pass/fail regression test for TCG x86 floating-point emulation; it returns non-zero on mismatch.
- **Risks:**
  - Highly tied to x87 80-bit behavior; non-x87 `long double` environments may not match.
  - Expected results are a 2-value bracket (`down`/`up`) to tolerate rounding edge differences; still sensitive to backend precision bugs.
- **Study notes:** Focus on why two expected results are accepted: many vectors sit on last-bit rounding boundaries.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fprem.c`
- **Purpose:** Characterizes `FPREM` and `FPREM1` behavior (result + status word) and compares QEMU vs real hardware by diffing textual output.
- **Important symbols/config:**
  - `union float80u` exposes 80-bit fields (sign/exponent/integer-bit/mantissa) plus NaN-specific view.
  - Crafted constants: `q_nan`, `s_nan`, `pos_inf`, `pseudo_pos_inf`, denormal/min-normal patterns.
  - `fprem()` / `fprem1()` run instruction then `fnstsw`.
  - `psw()` decodes status bits (`C0..C3`, exception bits, TOP, busy).
  - `test_fprem_pairs()` exhaustively iterates field combinations for both operands using carry-style index macros.
- **Dependencies:** x87 inline asm, little-endian assumptions for bitfields, stable 80-bit layout.
- **Integration role:** Diagnostic oracle generator, not a boolean unit test. The external harness (`run-test-i386-fprem`) is expected to diff outputs.
- **Risks:**
  - Bitfield layout/packing is implementation-defined; portability is intentionally narrow.
  - Very large output volume from pair sweep.
  - `main()` always returns 0; correctness relies on external diffing, not internal assertions.
- **Study notes:** Pair-space is systematic across sign/exponent/integer-bit/quiet-bit/mantissa classes, giving strong coverage of NaN/unsupported/denormal corners.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fscale.c`
- **Purpose:** Verifies x87 `fscale` behavior for NaNs/invalid encodings/infinities and control-word-sensitive rounding behavior.
- **Important symbols/config:**
  - `union u` lets test craft invalid 80-bit encodings (`ld_invalid_*`).
  - `isnan_ld()` and `issignaling_ld()` classify long-double NaN payload/type by raw bits.
  - Tests include:
    - signaling NaN quieting expectations,
    - invalid operand forms yielding quiet NaN,
    - `0 * 2^+inf`, `inf * 2^-inf` invalid-style outcomes,
    - control word changes (`fnstcw`/`fldcw`) for rounding direction/precision checks.
- **Dependencies:** x87 instructions, raw 80-bit layout assumptions, compiler builtins for infinities/NaNs.
- **Integration role:** Pass/fail conformance check for `fscale` edge semantics in TCG i386.
- **Risks:**
  - Mutates x87 control word and does not restore original state (fine for standalone test, risky if embedded).
  - Assumes specific NaN quiet/signaling bit conventions.
- **Study notes:** The single-precision mode check (`PC` bits cleared) is important: it validates that internal precision control impacts result equivalence.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fxam.c`
- **Purpose:** Confirms `fxam` classification flags (`C0/C1/C2/C3`) across normal, zero, inf, NaN, denormal, pseudo-denormal, and invalid encodings.
- **Important symbols/config:**
  - Raw `union u` values construct pseudo-denormals and invalid encodings (positive/negative variants).
  - `FLAGS` mask checks only condition-code bits from `fnstsw`.
  - Inline asm sequence `fxam; fnstsw` with ST(0) input for each case.
- **Dependencies:** x87 status word semantics and 80-bit encoding layout.
- **Integration role:** Pass/fail status-word behavior test for classification logic in emulation.
- **Risks:**
  - Encoded-invalid expectations are architecture-specific and easy to regress in softfloat/x87 translation logic.
  - Uses exact flag patterns; minor status handling differences will fail immediately.
- **Study notes:** `C1` is treated as sign indicator in expected patterns; invalid positives vs negatives are separated explicitly.

## `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fxtract.c`
- **Purpose:** Tests `fxtract` decomposition into significand/exponent and behavior on special/invalid inputs.
- **Important symbols/config:**
  - `fxtract` outputs captured as `=t` (significand) and `=u` (exponent) from ST registers.
  - Reuses raw invalid/pseudo encodings plus NaN classification helpers.
  - Checks include finite value decomposition (`2.5 -> 1.25, 1`), signed zero with `-inf` exponent, infinities, NaN quieting, subnormal/pseudo-denormal handling.
- **Dependencies:** x87 stack semantics, 80-bit layout, NaN bit interpretation.
- **Integration role:** Pass/fail regression for `fxtract` special-case rules in TCG i386.
- **Risks:**
  - Strong dependence on exact x87 canonicalization/quieting behavior for invalid inputs.
  - Uses direct equality for many `long double` results; backend precision/canonicalization differences can surface quickly.
- **Study notes:** The pseudo-denormal case is especially useful to verify emulator handling of non-canonical extended-precision encodings.

