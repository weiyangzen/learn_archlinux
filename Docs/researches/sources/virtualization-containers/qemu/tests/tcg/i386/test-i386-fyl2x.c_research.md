# Research: sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fyl2x.c

Source group: `group-036923-1dbda47ec6e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/i386/test-i386-fyl2x.c`

**Purpose**
- Validates x87 `fyl2x` behavior (`st(1) * log2(st(0))`, then pop) in QEMU TCG i386 tests.
- Focuses on numeric correctness for `long double` results across edge cases and broad random coverage.

**Important symbols / configuration**
- `struct test { long double arg0, arg1, down, up; }`: input pair plus two acceptable outputs.
- `tests[]`: very large corpus including:
  - deterministic corner cases (`0`, `-0`, finite, `±inf`),
  - extreme exponents/subnormal-like literals,
  - many randomized vectors.
- `check_equal(res, expected)`:
  - requires value equality and sign equality (distinguishes `+0.0` vs `-0.0`).
- Inline asm:
  - `__asm__ volatile ("fyl2x" : "=t"(ld_res) : "0"(arg0), "u"(arg1) : "st(1)")`
  - explicitly drives x87 stack registers and clobbers `st(1)`.
- Main loop accepts either `down` or `up`, allowing two neighboring valid results (rounding tolerance).

**Dependencies**
- C runtime: `stdio.h` for failure reporting.
- Compiler builtins: `__builtin_infl`, `__builtin_copysignl`.
- GNU inline asm + x87 register constraints; effectively tied to x86/x87 `long double` semantics.

**Integration role**
- Acts as an instruction-level conformance test in the i386 TCG test suite.
- Detects regressions in emulator math pipeline, stack behavior, sign-of-zero handling, and edge-case floating semantics.

**Risks / limitations**
- Portability risk outside environments where `long double` and x87 behavior match expectations.
- Verifies final numeric result only; does not check x87 status flags/exceptions.
- NaN-oriented behavior is not a major focus in the shown corpus.
- Exact-equality comparison is strict; tolerance is only via precomputed `down/up` alternatives.

**Study notes**
- The dual expected values strongly suggest acceptance of 1-ULP style rounding variation.
- Sign checking via `copysignl` is crucial because many cases differ only by zero sign.
- This file is mostly data-driven: correctness quality comes from test vector breadth, not complex control logic.

