# Research: sources/base-system/glibc/sysdeps/m68k/m680x0/printf_fphex.c

Source group: `group-002777-a7833c8e9938`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/Implies`
- **Purpose:** Declares that this sysdeps layer inherits `ieee754/ldbl-96`.
- **Important symbols/config:** Single dependency selector `ieee754/ldbl-96`.
- **Dependencies:** Glibc sysdeps resolution mechanism.
- **Integration role:** Forces m680x0 to use 96-bit `long double` IEEE754-specific implementations where available.
- **Risks / study notes:** Any mismatch between actual ABI/compiler `long double` format and `ldbl-96` assumptions would cause subtle ABI/math/stdio issues.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/Makefile`
- **Purpose:** Marks that 68k `long double` is a distinct supported type.
- **Important symbols/config:** `long-double-fcts = yes`.
- **Dependencies:** Glibc build logic that conditionally builds long-double variants.
- **Integration role:** Ensures long-double-specific libc/math entry points are compiled for this target.
- **Risks / study notes:** If toggled incorrectly, you can get missing symbols or wrong aliasing between `double` and `long double`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/add_n.S`
- **Purpose:** `__mpn_add_n` for m68020+: add two equal-length limb arrays.
- **Important symbols/config:** `ENTRY(__mpn_add_n)`, carry-chain via `addxl`, loop chunking with `dbf`, CFI unwind directives.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`, GMP-style mpn ABI used inside glibc big-integer internals.
- **Integration role:** Low-level primitive used by multi-precision arithmetic paths (e.g., conversion/printf/strto* internals that use mpn).
- **Risks / study notes:** Carry flag management is delicate across loop restarts; correctness depends on exact limb size/endianness assumptions and register-save ABI.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/lshift.S`
- **Purpose:** `__mpn_lshift` left-shifts an mpn integer by `cnt` bits.
- **Important symbols/config:** Normal path for generic `cnt`; special overlap-safe path optimized for `cnt == 1`; `M68K_SCALE_AVAILABLE` controls indexed addressing form.
- **Dependencies:** `sysdep.h` macro for scale capability, `asm-syntax.h`, mpn calling convention.
- **Integration role:** Core mpn shift primitive used by higher-level numeric parsing/formatting math.
- **Risks / study notes:** Overlap handling is split-path and easy to regress; carry limb return in `d0` must match callers’ expectations; `dbf` 16-bit loop semantics need careful audit for very large sizes.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/printf_fphex.c`
- **Purpose:** m680x0-specific hookup for hexadecimal floating formatting with 96-bit long double.
- **Important symbols/config:** `#define LONG_DOUBLE_DENORM_BIAS IEEE854_LONG_DOUBLE_BIAS` then include shared `ldbl-96` implementation.
- **Dependencies:** `sysdeps/ieee754/ldbl-96/printf_fphex.c`.
- **Integration role:** Specializes shared formatter code with target-specific denormal exponent bias constant.
- **Risks / study notes:** Wrong bias constant would misformat subnormals/edge exponents in `%La`/hex float output.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/rshift.S`
- **Purpose:** `__mpn_rshift` right-shifts an mpn integer by `cnt` bits.
- **Important symbols/config:** Generic path plus overlap-safe `cnt == 1` special path; uses `roxrl` for rotate-through-extend carry propagation.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`, mpn ABI.
- **Integration role:** Companion to `lshift`, used by internal multi-precision transformations.
- **Risks / study notes:** Directional traversal differs by path (MS-to-LS vs reversed for overlap safety); carry extraction/restore logic is easy to break.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/strtold_l.c`
- **Purpose:** m680x0 specialization of locale-aware `strtold`.
- **Important symbols/config:** `#define DENORM_EXP (MIN_EXP - 1)` before including shared `ldbl-96` parser.
- **Dependencies:** `sysdeps/ieee754/ldbl-96/strtold_l.c`.
- **Integration role:** Binds generic 96-bit parser to target’s denormal exponent convention.
- **Risks / study notes:** Denormal exponent definition is critical for underflow/subnormal parsing behavior.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/sub_n.S`
- **Purpose:** `__mpn_sub_n` for m68020+: subtract equal-length limb arrays.
- **Important symbols/config:** `subxl` borrow chain, `dbf` loop structure, return borrow encoded via `d0` normalization at end.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`, mpn internal ABI.
- **Integration role:** Fundamental multi-precision subtraction primitive used by shared big-number routines.
- **Risks / study notes:** Borrow flag lifetime across loop rollover is fragile; any flag-clobber bug yields silent arithmetic corruption.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/sysdep.h`
- **Purpose:** m680x0-specific assembler/C helper macros layered on base m68k sysdep.
- **Important symbols/config:** `PCREL_OP`, `LOAD_GOT`, `M68K_SCALE_AVAILABLE` (1 for 020/030/040/060, else 0).
- **Dependencies:** `sysdeps/m68k/sysdep.h`.
- **Integration role:** Centralizes ISA-feature switches and PIC/addressing helper macros consumed by arch assembly.
- **Risks / study notes:** Misdetecting `M68K_SCALE_AVAILABLE` changes codegen paths and can break addressing on older cores.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/unwind-arch.h`
- **Purpose:** m680x0 unwinder-link customization for dynamic loading of libgcc unwinder.
- **Important symbols/config:** Includes base m68k unwind header, then `#undef`/`#define UNWIND_LINK_FRAME_STATE_FOR 1`.
- **Dependencies:** `sysdeps/m68k/unwind-arch.h`.
- **Integration role:** Overrides baseline unwind linkage behavior for this sub-arch.
- **Risks / study notes:** Unwind ABI mismatches typically surface as exception/backtrace failures and are hard to debug.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/w_ilogb.c`
- **Purpose:** Builds `ilogb` wrapper for `double` using template machinery.
- **Important symbols/config:** Includes `math-type-macros-double.h` + `w_ilogb_template.c`.
- **Dependencies:** Shared math wrapper templates/macros.
- **Integration role:** Instantiates typed wrapper with target-consistent floating behavior/error handling contracts.
- **Risks / study notes:** Behavior is mostly template-driven; verify errno/FP exceptions against glibc policy.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/w_ilogbf.c`
- **Purpose:** Builds `ilogbf` wrapper for `float`.
- **Important symbols/config:** `math-type-macros-float.h` + `w_ilogb_template.c`.
- **Dependencies:** Same wrapper template system as `w_ilogb.c`.
- **Integration role:** Float-typed instantiation of shared `ilogb` wrapper logic.
- **Risks / study notes:** Ensure float-specific constants/limits in macro layer match architecture FP format.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/w_llogb.c`
- **Purpose:** Builds `llogb` wrapper for `double`.
- **Important symbols/config:** `math-type-macros-double.h` + `w_llogb_template.c`.
- **Dependencies:** Shared long-integer-return `logb` wrapper template.
- **Integration role:** Provides `llogb` family binding for this arch without duplicating logic.
- **Risks / study notes:** Range/overflow handling for integral exponent return should be validated through template path.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/w_llogbf.c`
- **Purpose:** Builds `llogbf` wrapper for `float`.
- **Important symbols/config:** `math-type-macros-float.h` + `w_llogb_template.c`.
- **Dependencies:** Shared template + float macro configuration.
- **Integration role:** Float instantiation of `llogb` wrapper APIs on m680x0.
- **Risks / study notes:** Same template-origin risk profile: correctness hinges on macro specialization and shared template semantics.

