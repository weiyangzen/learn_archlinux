# Research: sources/base-system/glibc/sysdeps/i386/i686/fpu/e_logl.S

Source group: `group-002717-49698a78c226`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/i386/i686/fpu/e_log.S`

- **Purpose**: i686/x87 assembly implementation of natural log for `double`, with internal IEEE entrypoint `__ieee754_log` and finite-only variant `__log_finite`.
- **Core algorithm**: loads `ln(2)` (`fldln2`) and computes `ln(x)` via `fyl2x` using identity `ln(x) = ln(2) * log2(x)`.
- **Important symbols**: `ENTRY/END` macros from `<machine/asm.h>` define callable symbols; `libm_alias_finite (__log_finite, __log)` wires finite aliasing in libm symbol layer.
- **Special-case handling**: `__ieee754_log` does `fucomi` + `jp` to detect unordered input (NaN path). The fallback path avoids `fyl2x` and returns after stack cleanup.
- **Dependencies/config**: x87 FPU instruction set, 32-bit SysV ABI stack argument at `4(%esp)`, glibc asm macro headers.
- **Integration role**: low-level backend math kernel selected for i386/i686 FPU path; upstream wrappers handle `errno`/math exceptions policy.
- **Risks**: behavior is tightly coupled to x87 stack state and status flags; small edits can silently break stack discipline or exception behavior.
- **Study notes**: verify `fyl2x` operand/stack semantics and `fucomi/jp` unordered detection when tracing NaN/Inf behavior.

## FILE: `sources/base-system/glibc/sysdeps/i386/i686/fpu/e_logl.S`

- **Purpose**: i686/x87 implementation of `logl` (80-bit `long double`) with optimized near-1 path and finite alias variant.
- **Core algorithm**: same base identity with `fyl2x`, plus near-1 optimization using `fyl2xp1` on `(x-1)` when `|x-1|` is small.
- **Important constants/symbols**: `one = 1.0`, `limit = 0.29` (explicitly documented as “safe-side” threshold, not precision-critical); functions `__ieee754_logl`, `__logl_finite`, alias `__logl`.
- **Branch logic**:
  - `fucomi ... jp` handles unordered (NaN) early path.
  - `|x-1|` compared against `limit` to choose `fyl2xp1` vs `fyl2x`.
  - explicit `fxam/fnstsw` checks normalize `log(1)` to `+0` in all rounding modes.
  - guard for very negative values (`x <= -2`) avoids overflow risk in computing `x-1` (`-LDBL_MAX - 1` case).
- **PIC/configuration**: `MO(op)` macro and `LOAD_PIC_REG(dx)` support PIC addressing via `@GOTOFF(%edx)`.
- **Dependencies**: x87 instructions (`fldt`, `fyl2x`, `fyl2xp1`, `fxam`, `fnstsw`), i386 ABI stack layout for 80-bit arg, glibc asm/alias macros.
- **Integration role**: architecture-specific long-double log kernel in libm; finite alias participates in symbol selection/wrapping.
- **Risks**: very high maintenance sensitivity from numeric local labels, cross-path stack choreography, status-word bit tests, and PIC/non-PIC dual code paths.
- **Study notes**: good target for step-through with x87 stack diagrams; confirm threshold branch condition (`0.29 < |x-1|` fallback) and why finite path reuses shared label flow (`2b`).

