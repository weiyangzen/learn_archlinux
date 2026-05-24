# Research: sources/virtualization-containers/qemu/tests/tcg/ppc64le/Makefile.target

Source group: `group-036973-29d3e9f89873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/ppc64le/Makefile.target`
- **Purpose**: Minimal ppc64le-specific test-build glue for TCG tests; it reuses almost all logic from the ppc64 target makefile.
- **Important symbols/config**:
  - `VPATH += $(SRC_PATH)/tests/tcg/ppc64le`: adds ppc64le directory to make’s source search path.
  - `include $(SRC_PATH)/tests/tcg/ppc64/Makefile.target`: inherits shared ppc64 test definitions/rules.
- **Dependencies**: Relies on `SRC_PATH` being defined by upper-level build system and on `tests/tcg/ppc64/Makefile.target` for actual target/test declarations.
- **Integration role**: Ensures ppc64le can override/provide reference artifacts while staying aligned with common ppc64 TCG test setup.
- **Risks**:
  - Silent coupling to upstream `ppc64/Makefile.target`; changes there can alter ppc64le behavior without local edits.
  - `VPATH`-based lookup can mask file-origin ambiguity during debugging.
- **Study notes**: This file is intentionally thin; most behavior must be traced in the included ppc64 makefile.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/ppc64le/float_convs.ref`
- **Purpose**: Golden reference output for single-precision conversion tests (`f32 -> f64/int32/int64/uint32/uint64`) on ppc64le across all rounding modes.
- **Important symbols/config**:
  - Sections: `Rounding to nearest`, `upwards`, `downwards`, `to zero`.
  - Per-case fields: source literal/bit-pattern, converted result, and exception status (`OK`, `INVALID`, `INEXACT`).
  - Boundary values include NaNs (quiet/signaling payloads), infinities, subnormals, signed zero, and near-limit magnitudes.
- **Dependencies**: Consumed by the TCG test harness as expected stdout; depends on deterministic formatting and bit-exact FP behavior in the tested implementation.
- **Integration role**: Validates IEEE-754-ish conversion semantics plus architecture-specific conventions (notably invalid conversion results and flags).
- **Risks**:
  - High sensitivity to NaN payload propagation/canonicalization differences.
  - Integer conversion overflow behavior is encoded as specific sentinel values (`INT_MIN/INT_MAX`, `0`, `-1`) with `INVALID`; any implementation policy drift will fail tests.
  - Rounding-mode dependent behavior can be fragile if FP environment setup is wrong.
- **Study notes**:
  - `f32 -> f64` is consistently `OK`; most variability is in float-to-integer paths.
  - NaN/infinity to integer conversions consistently raise `INVALID` with fixed return patterns.
  - Small-magnitude nonzero values mostly convert to zero with `INEXACT`.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/ppc64le/float_madds.ref`
- **Purpose**: Golden reference for fused multiply-add style single-precision operations (`a*b + c`) under all rounding modes.
- **Important symbols/config**:
  - Same four rounding sections as above.
  - Cases combine NaN/Inf/finite/subnormal inputs and record result + flags (`INVALID`, `OVERFLOW`, `UNDERFLOW`, `INEXACT`, `OK`).
  - Indexed tuples `(n/m)` indicate grouped permutations of operand ordering.
  - Special regression marker `# LP184149` includes edge subnormal/zero behavior checks.
- **Dependencies**: Matched by TCG test output; depends on exact FMA semantics (single rounding), exception flag behavior, and NaN propagation rules.
- **Integration role**: Stress-tests corner-case arithmetic and exception signaling for ppc64le FP pipeline/emulation correctness.
- **Risks**:
  - Rounding-mode deltas are subtle but numerous; tiny LSB differences break comparisons.
  - NaN payload/sign handling is implementation-sensitive and heavily asserted here.
  - Underflow + inexact behavior for subnormal products/addends is a common cross-platform mismatch point.
- **Study notes**:
  - Many mid-range finite cases differ by 1 ulp between rounding modes, confirming this file encodes mode-specific expectations, not just generic arithmetic.
  - Overflow paths saturate differently by mode (e.g., `inf` vs max finite), with flags still required.
  - LP184149 cases specifically guard denormal edge behavior and should be preserved when refactoring FP code.

