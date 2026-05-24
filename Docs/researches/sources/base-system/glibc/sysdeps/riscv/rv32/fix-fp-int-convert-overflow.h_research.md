# Research: sources/base-system/glibc/sysdeps/riscv/rv32/fix-fp-int-convert-overflow.h

Source group: `group-002990-3ac50db010ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/riscv/rv32/Implies-after`

- **Purpose**
  - Declares `wordsize-32` for this sysdeps layer, indicating 32-bit word-size assumptions for RISC-V `rv32` selection flow.

- **Important symbols/configuration**
  - Single token: `wordsize-32`.

- **Dependencies**
  - Relies on glibc sysdeps resolution machinery that reads `Implies-after` files and applies implied configuration fragments.

- **Integration role**
  - Acts as a tiny architecture-selection hook so `rv32` inherits or activates 32-bit word-size behavior in later sysdeps composition.

- **Risks**
  - If omitted or misplaced, wrong word-size-dependent code paths may be selected.
  - Minimal local logic means correctness depends almost entirely on higher-level sysdeps ordering.

- **Study notes**
  - Trace where `wordsize-32` is consumed in glibc sysdeps to confirm exactly which headers/ABIs it influences on RV32.

---

### FILE: `sources/base-system/glibc/sysdeps/riscv/rv32/fix-fp-int-convert-overflow.h`

- **Purpose**
  - RISC-V RV32 policy header controlling whether glibc applies overflow/exception fixes for float-to-integer conversion helpers, working around known libgcc conversion behavior issues.

- **Important symbols/configuration**
  - Guard: `FIX_FP_INT_CONVERT_OVERFLOW_H`.
  - Macros set to `1` (fix enabled):
    - `FIX_FLT_LLONG_CONVERT_OVERFLOW`
    - `FIX_DBL_LLONG_CONVERT_OVERFLOW`
  - Macros set to `0` (fix disabled):
    - `FIX_FLT_LONG_CONVERT_OVERFLOW`
    - `FIX_DBL_LONG_CONVERT_OVERFLOW`
    - `FIX_LDBL_LONG_CONVERT_OVERFLOW`
    - `FIX_LDBL_LLONG_CONVERT_OVERFLOW`
    - `FIX_FLT128_LONG_CONVERT_OVERFLOW`
    - `FIX_FLT128_LLONG_CONVERT_OVERFLOW`
  - Comment references GCC bug `59412` (spurious/inaccurate FP exceptions in generic conversions).

- **Dependencies**
  - Included by glibc conversion/runtime code that checks these `FIX_*` macros.
  - Behavior tied to libgcc conversion routines and target ABI/type sizes on RV32.

- **Integration role**
  - Provides per-architecture tuning: enable corrective paths where RV32 `float/double -> long long` is problematic, while leaving other type pairs on generic behavior.

- **Risks**
  - Incorrect macro values can change IEEE exception semantics (missed overflow flags or spurious `inexact`).
  - Future compiler/runtime changes may invalidate this static policy if not periodically revalidated.

- **Study notes**
  - Map each macro to call sites in glibc to see exact fallback/fix implementations.
  - Cross-check RV32 type model (`long` vs `long long`) to understand why only selected pairs are enabled.


