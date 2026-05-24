# Research: sources/base-system/glibc/sysdeps/sparc/sparc64/tst-audit.h

Source group: `group-003039-4d2e6c7ec576`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/sub_n.S`
- **Purpose:** SPARC64 assembly implementation of `__mpn_sub_n`, subtracting two same-length limb arrays (`s1 - s2`) with borrow propagation, returning final borrow.
- **Important symbols/config:**
  - `ENTRY(__mpn_sub_n)` / `END(__mpn_sub_n)` from `sysdep.h`.
  - Input ABI in `%o0..%o3` (`res_ptr`, `s1_ptr`, `s2_ptr`, `size`).
  - `%o4` is the running borrow flag (0/1), returned in `%o0`.
- **How it works:** Re-bases all three pointers to the end, uses a negative byte index that walks toward zero, does per-limb `s1 - (s2 + borrow)` via condition codes, and stores each result limb.
- **Dependencies:** SPARC v9 integer/condition-code behavior (`addcc/subcc/movcs/movcc`, `%xcc`), 64-bit loads/stores (`ldx/stx`), glibc/GMP mpn ABI contract.
- **Integration role:** Low-level primitive for multiprecision subtraction in glibc’s imported GMP-style mpn layer; higher mpn routines rely on its borrow-out semantics.
- **Risks/edge cases:**
  - Assumes `size > 0` (per contract); no guard for zero.
  - Correctness is tightly coupled to SPARC carry/borrow flag semantics.
  - Overlap behavior is only safe insofar as callers follow mpn aliasing rules.
- **Study notes:** Useful example of reverse-index loop construction on SPARC and borrow handling with condition-code moves.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/submul_1.S`
- **Purpose:** SPARC64 `__mpn_submul_1`: multiply limb vector `s1` by one limb `s2_limb`, subtract from `res`, return carry/borrow limb.
- **Important symbols/config:**
  - Register-window prologue/epilogue: `save ...` / `restore`.
  - Inputs in `%i0..%i3` after `save` (`res_ptr`, `s1_ptr`, `size`, `s2_limb`).
  - Splits 64-bit limbs into 32-bit halves and builds product from 4 partial products (`lo`, `mid-1`, `mid-2`, `hi`).
  - Uses `0x100000000` constant (`%o2`) as carry unit for 32-bit cross-term accumulation.
- **How it works:** For each limb: load source and destination, compute 128-bit product pieces with `mulx`, merge/carry-adjust middle terms, add incoming `cy_limb`, subtract low 64 bits from destination limb, and compute next `cy_limb` from high product plus add/sub carries.
- **Dependencies:** SPARC64 `mulx`, condition codes, register windows, `sysdep.h` entry macros, mpn calling/return conventions.
- **Integration role:** Core building block for long multiplication/division style mpn routines that need fused multiply-subtract across limb arrays.
- **Risks/edge cases:**
  - Arithmetic is carry-sensitive and nontrivial; small flag-handling mistakes would silently corrupt big-int math.
  - Contract-driven (`size` expected valid); no defensive checks.
  - Architecture-specific tuning is hard to verify without dedicated mpn test vectors.
- **Study notes:** Good reference for hand-rolled 64x64→128 decomposition using 32-bit halves plus explicit carry stitching on SPARC.

### `sources/base-system/glibc/sysdeps/sparc/sparc64/tst-audit.h`
- **Purpose:** SPARC64 test glue for PLT audit tests; maps generic test identifiers to SPARC64-specific audit hook names/types.
- **Important symbols/config:**
  - `pltenter` → `la_sparc64_gnu_pltenter`
  - `pltexit` → `la_sparc64_gnu_pltexit`
  - `La_regs` / `La_retval` type aliases to SPARC64 variants.
  - `int_retval` mapped to `lrv_reg[0]`.
- **Dependencies:** Dynamic linker audit ABI (`la_*` interfaces, SPARC64-specific `La_*` structs, typically from `<link.h>` and test framework includes).
- **Integration role:** Lets common audit test code compile/run on SPARC64 without per-test source duplication.
- **Risks/edge cases:**
  - ABI/name drift in audit interfaces would break tests at compile time or misread return registers.
  - `int_retval` abstraction assumes integer return is in `lrv_reg[0]` for this ABI.
- **Study notes:** This is architecture adaptation only; behavior lives in shared test logic plus runtime linker audit implementation.

