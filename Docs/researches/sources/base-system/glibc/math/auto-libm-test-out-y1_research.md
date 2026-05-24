# Research: sources/base-system/glibc/math/auto-libm-test-out-y1

Source group: `group-002454-94e9da93ea14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/math/auto-libm-test-out-y0`

- **Purpose**
  - Auto-generated oracle data for glibc `libm` tests of `y0` (Bessel Y, order 0), listing expected outputs by input, rounding mode, and floating format.
- **Important symbols/configuration in this file**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Result qualifiers: `inexact-ok`, `overflow`, `errno-erange`, `errno-erange-ok`.
  - Expected-failure annotations: `xfail:*`, `xfail-rounding:*` (notably `ibm128-libgcc`, and some `binary64/intel96` cases).
  - Boundary-style inputs: decimal values, hex floats, `min`, `min_subnorm`, and very large/small exponents.
- **Dependencies**
  - Consumed by glibc libm test harness/parser for auto test outputs.
  - Depends on FP environment behavior (rounding mode + exception/errno signaling) and target ABI long-double format.
- **Integration role**
  - Acts as a cross-architecture conformance baseline for `y0`; checks value bits and floating-status behavior, with tolerated known failures encoded inline.
- **Risks**
  - `xfail` entries can hide genuine regressions if not periodically reviewed.
  - Platform/libgcc-specific rounding quirks (especially `ibm128`) make results fragile across toolchain upgrades.
  - Large generated file is hard to manually audit; accidental edits can silently desync expectations.
- **Study notes**
  - Behavior matches expected `y0` traits: near-zero negative growth (log-like), oscillatory sign changes for larger arguments, and tiny outputs for huge arguments.
  - Unlike `y1`, extreme-small inputs here stay finite in many cases (large-magnitude negative but no widespread `minus_infty` in this excerpt).

### FILE: `sources/base-system/glibc/math/auto-libm-test-out-y1`

- **Purpose**
  - Auto-generated oracle data for glibc `libm` tests of `y1` (Bessel Y, order 1), same matrix of rounding modes and floating formats.
- **Important symbols/configuration in this file**
  - Same rounding modes and FP formats as `y0`.
  - Frequent overflow signaling at tiny inputs: `minus_infty`, `overflow`, `errno-erange`/`errno-erange-ok`.
  - Expected-failure tags include `xfail-rounding:binary64`, `xfail-rounding:intel96`, `xfail-rounding:ibm128-libgcc`, plus per-line `xfail:*`.
- **Dependencies**
  - Same test harness and FP-environment dependencies as `y0`.
  - Strong dependence on per-format range limits due to `y1` singular behavior near zero.
- **Integration role**
  - Verifies both numeric results and standards-facing behavior (overflow direction by rounding mode, errno handling) for `y1` across supported FP ABIs.
- **Risks**
  - Overflow/errno expectations are easy to break with implementation or toolchain changes.
  - Known-failure annotations can become stale and normalize incorrect behavior if not revalidated.
  - Cross-format divergence (especially `ibm128-libgcc`) raises maintenance burden.
- **Study notes**
  - Data shows classic `y1(x) ~ -2/(πx)` near zero: magnitude explodes and overflows earlier than `y0`.
  - Rounding-mode effects are visible at the least significant bits and at overflow boundaries (e.g., `towardzero` saturating to max finite where `downward/tonearest` reach `minus_infty`).


