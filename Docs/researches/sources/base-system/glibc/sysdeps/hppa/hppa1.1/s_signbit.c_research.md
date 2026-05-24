# Research: sources/base-system/glibc/sysdeps/hppa/hppa1.1/s_signbit.c

Source group: `group-002699-471048840aec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/hppa/hppa1.1/Implies`

- **Purpose**: Declares inherited sysdeps traits for this HPPA 1.1 target.
- **Important configuration**:
  - `wordsize-32`: 32-bit machine word ABI assumptions.
  - `ieee754/flt-32`: IEEE-754 single precision layout.
  - `ieee754/dbl-64`: IEEE-754 double precision layout.
- **Dependencies/Integration role**: Drives glibc sysdeps resolution so this directory reuses generic 32-bit + IEEE754 implementations where possible.
- **Risks/Study notes**: Any mismatch between real ABI/FPU behavior and these implied traits would silently mis-route low-level math/bit-manipulation code.

## `sources/base-system/glibc/sysdeps/hppa/hppa1.1/addmul_1.S`

- **Purpose**: HPPA assembly for `__mpn_addmul_1`: multiply limb vector `s1` by one limb `s2_limb`, add into `res`.
- **Important symbols/register contract**:
  - Exported symbol: `__mpn_addmul_1`.
  - Inputs documented in comments: `r26=res_ptr`, `r25=s1_ptr`, `r24=size`, `r23=s2_limb`.
  - Uses `xmpyu` for limb multiply via FP registers (`fr4`/`fr5` etc.), then stores 64-bit product halves to stack scratch (`-16(%r30)` / `-12(%r30)`).
  - Software-pipelined loop (`L$loop`) plus `L$just_one_limb` fast path.
- **Dependencies**: HPPA1.1 ISA, ABI register conventions, GMP mpn calling semantics embedded in glibc tree.
- **Integration role**: Backend primitive for multi-precision arithmetic (used by higher mpn/mpz operations).
- **Risks/Study notes**:
  - Tight instruction scheduling is CPU-specific (PA7000/PA7100 notes); fragile to refactoring.
  - Relies on carry propagation with `addc`; correctness depends on precise condition-code usage.
  - Stack scratch and FP/int pipeline interplay are key to understanding performance.

## `sources/base-system/glibc/sysdeps/hppa/hppa1.1/mul_1.S`

- **Purpose**: HPPA assembly for `__mpn_mul_1`: multiply limb vector by one limb and write result vector.
- **Important symbols/register contract**:
  - Exported symbol: `__mpn_mul_1`.
  - Same input register mapping as above.
  - Main loop stores current low limb to `res`, computes next carry from product high + previous carry.
  - `L$just_one_limb` handles size 1 directly.
- **Dependencies**: Same ISA/ABI constraints, `xmpyu`-based multiply strategy, mpn interface.
- **Integration role**: Fundamental primitive used by higher-level big-integer multiplication paths.
- **Risks/Study notes**:
  - Heavily tuned software pipeline; comments explicitly discuss cache contention and dual-issue limits.
  - Alternate alignment-sensitive optimization (`fldds`) is intentionally avoided; performance/complexity tradeoff is documented in-file.
  - Return-carry path is implicit in register flow; verify ABI expectations when porting.

## `sources/base-system/glibc/sysdeps/hppa/hppa1.1/s_signbit.c`

- **Purpose**: Target-specific `__signbit(double)` implementation.
- **Important symbols/configuration**:
  - Function: `int __signbit(double x)`.
  - Uses `GET_HIGH_WORD(hx, x)` then `hx & 0x80000000`.
  - `#ifdef NO_LONG_DOUBLE` provides `strong_alias(__signbit, __signbitl)`.
- **Dependencies**:
  - `<math.h>`, `<math_private.h>`.
  - IEEE-754 double bit layout (consistent with `Implies`).
- **Integration role**: Low-level signbit helper in libm/glibc math paths, including negative-zero handling via sign bit.
- **Risks/Study notes**:
  - Bit-level method depends on correct macro expansion/endian handling in `math_private.h`.
  - Alias behavior changes with `NO_LONG_DOUBLE`; verify for ABI variants where `long double` differs.

## `sources/base-system/glibc/sysdeps/hppa/hppa1.1/submul_1.S`

- **Purpose**: HPPA assembly for `__mpn_submul_1`: multiply limb vector by one limb, subtract from `res`.
- **Important symbols/register contract**:
  - Exported symbol: `__mpn_submul_1`.
  - Same register inputs as `mul_1/addmul_1`.
  - Uses `xmpyu` multiply pipeline; subtraction uses `sub` + carry/borrow tracking via condition-code tricks (`add %r22,%r20,%r0`, then `addc` chain).
  - Has loop, end cleanup, and one-limb fast path.
- **Dependencies**: HPPA carry/condition semantics, GMP mpn contract, shared structural pattern with `addmul_1`.
- **Integration role**: Core primitive for division/reduction and multi-precision subtraction-based algorithms.
- **Risks/Study notes**:
  - Borrow handling is subtle and performance-tuned; easy place for off-by-one/carry bugs if modified.
  - Comment notes potential faster variant requiring pipeline redesign, indicating current code is correctness/perf-balanced but complex.


