# Research: sources/base-system/glibc/sysdeps/riscv/rv64/rvf/s_llroundf.c

Source group: `group-002996-f735a390550f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/riscv/rv64/rvf/Implies`

**Purpose**
- Declares sysdeps inheritance: this `rv64/rvf` variant implies `riscv/rvf`.

**Important symbols/configuration**
- Content is a single selector line: `riscv/rvf`.
- In glibc sysdeps resolution, `Implies` adds lower-level dependency directories to the search/override graph.

**Dependencies**
- Depends on glibc’s sysdeps build machinery interpreting `Implies` files.

**Integration role**
- Ensures RV64+RVF code path reuses generic RISC-V RVF implementations/config where not overridden locally.

**Risks**
- Misconfigured or missing `Implies` can silently select wrong fallback implementations for this ISA subset.

**Study notes**
- Read with neighboring `sysdeps/riscv/*/Implies` files to understand override precedence and feature layering.

---

### `sources/base-system/glibc/sysdeps/riscv/rv64/rvf/s_llrintf.c`

**Purpose**
- Provides RISC-V RV64+RVF `llrintf` implementation (`float` → `long long`) honoring current floating-point rounding mode.

**Important symbols/configuration**
- Function: `__llrintf(float x)`.
- Core instruction: inline asm `fcvt.l.s %0, %1` (no explicit rounding operand; uses current FP rounding mode).
- Type bridge: `int64_t res` then returned as `long long int`.
- Alias export: `libm_alias_float(__llrint, llrint)`.

**Dependencies**
- `<stdint.h>` for `int64_t`.
- `<libm-alias-float.h>` for symbol aliasing in libm.
- Hardware/compiler support for RISC-V FP convert instruction and inline asm constraints (`"=r"`, `"f"`).

**Integration role**
- Architecture-specific fast path within glibc libm sysdeps; overrides generic implementation when target matches RV64 RVF.

**Risks**
- Behavior depends on runtime FP environment rounding mode.
- Exceptional cases (NaN/out-of-range/inexact) rely on ISA/libm exception semantics, not explicit C-side checks.

**Study notes**
- Compare with generic `llrintf` for exception/errno policy expectations and test coverage around FE flags.

---

### `sources/base-system/glibc/sysdeps/riscv/rv64/rvf/s_llroundf.c`

**Purpose**
- Implements RISC-V RV64+RVF `llroundf` (`float` → `long long`) using round-to-nearest, ties-to-max-magnitude semantics.

**Important symbols/configuration**
- Function: `__llroundf(float x)`.
- Core instruction: inline asm `fcvt.l.s %0, %1, rmm`.
  - Explicit `rmm` rounding mode in instruction (independent of current FP rounding mode).
- Uses `int64_t` temp and returns `long long int`.
- Alias export: `libm_alias_float(__llround, llround)`.

**Dependencies**
- Same structural deps as `s_llrintf.c`: `<stdint.h>`, `<libm-alias-float.h>`, RISC-V FP conversion support.

**Integration role**
- ISA-tuned libm entry for `llroundf`, paired with symbol aliasing so public `llroundf` resolves to this backend on RV64 RVF.

**Risks**
- Correctness hinges on assembler/compiler accepting `rmm` operand and target ISA supporting it.
- Overflow/invalid conversions depend on hardware exception behavior and glibc’s broader handling strategy.

**Study notes**
- Key contrast vs `llrintf`: explicit `rmm` here vs dynamic rounding mode there; this is the semantic pivot to verify in tests.

