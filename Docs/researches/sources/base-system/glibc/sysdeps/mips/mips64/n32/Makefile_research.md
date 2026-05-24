# Research: sources/base-system/glibc/sysdeps/mips/mips64/n32/Makefile

Source group: `group-002831-b691dd4b2055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mips/mips64/n32/Implies`
- **Purpose:** Declares sysdeps inheritance for the MIPS64 n32 ABI variant; this controls which lower-level implementations/config fragments are pulled into the build.
- **Important configuration entries:** `mips/ieee754`, `ieee754/ldbl-128`, `mips/mips64`, `mips`, `wordsize-32`.
- **Dependency implications:** Combines MIPS architecture code, MIPS64-specific code, IEEE754 math behavior, 128-bit `long double`, and a 32-bit “wordsize” model for ABI-facing type/layout decisions.
- **Integration role:** Part of glibc’s sysdeps resolution order; affects which assembly/C sources and ABI constants are selected before compilation.
- **Risks:** Misordered or incorrect implied paths can silently select wrong ABI/math/type behavior (hard-to-debug runtime ABI mismatches).
- **Study notes:** n32 is a hybrid model (64-bit registers with 32-bit ABI model aspects), so `wordsize-32` together with `mips64` is intentional and worth validating against type-size expectations.

### `sources/base-system/glibc/sysdeps/mips/mips64/n32/Makefile`
- **Purpose:** Applies n32-specific build settings for this sysdeps directory.
- **Important symbols/configuration:** `long-double-fcts = yes` (forces support for distinct `long double` function variants); appends `-mabi=n32` to `CC` if not already present.
- **Dependencies:** Assumes a compiler/toolchain that accepts `-mabi=n32`; interacts with math/ABI dispatch driven by sysdeps.
- **Integration role:** Guards ABI correctness during compile/link by ensuring objects in this subtree are built for n32.
- **Risks:** If toolchain lacks n32 support, build failure. If flags are inconsistently applied across objects, ABI incompatibility at link/runtime.
- **Study notes:** The conditional `filter` avoids duplicate flag injection and shows this file is defensive about top-level `CC` settings.

### `sources/base-system/glibc/sysdeps/mips/mips64/n32/_itoa.h`
- **Purpose:** Specializes integer-to-ASCII internals for n32.
- **Important symbols/configuration:** `_ITOA_NEEDED 0`, `_ITOA_WORD_TYPE unsigned long long int`, then `#include_next <_itoa.h>`.
- **Dependencies:** Relies on generic `_itoa.h` machinery and macro overrides; depends on ABI-specific expectation that `_itoa_word` is 64-bit here.
- **Integration role:** Ensures formatting/conversion internals use the correct word type without duplicating full `_itoa` implementation.
- **Risks:** Wrong word-type assumptions would cause conversion bugs, especially for large unsigned values and performance-sensitive formatting paths.
- **Study notes:** `include_next` pattern indicates layered override: this file tweaks knobs, generic header provides algorithms.

### `sources/base-system/glibc/sysdeps/mips/mips64/n32/crti.S`
- **Purpose:** Provides `.init`/`.fini` **prologues** and defines `_init`/`_fini` entry symbols for n32 MIPS startup/teardown.
- **Important symbols/configuration:** `_init`, `_fini`, `PREINIT_FUNCTION` defaulting to `__gmon_start__`, optional weak binding (`PREINIT_FUNCTION_WEAK`), relocation selector `JALR_RELOC` (`R_MIPS_JALR` vs `R_MICROMIPS_JALR`).
- **Dependencies:** Includes `libc-symbols.h`; depends on MIPS GOT/GP conventions, linker handling of magic `_init`/`_fini` symbols (emits `DT_INIT`/`DT_FINI`), and profiling hook availability.
- **Integration role:** Early runtime glue executed before/after normal program flow; sets up `$gp`, saves/restores call-preserved context, and conditionally calls preinit hook.
- **Risks:** Startup assembly is fragile: incorrect GP-relative addressing, relocation choice, or weak-call path can break dynamic linking or crash during process init/fini.
- **Study notes:** The weak-call branch avoids calling null `__gmon_start__`; prologue stack layout (`$28`/`$31` saved at 0/8, 16-byte frame) is matched by `crtn.S`.

### `sources/base-system/glibc/sysdeps/mips/mips64/n32/crtn.S`
- **Purpose:** Supplies matching `.init`/`.fini` **epilogues** for the prologues in `crti.S`.
- **Important symbols/configuration:** Restores `$31` and `$28`, returns via `j $31`, adjusts stack with delayed-slot `addiu $sp,$sp,16`; uses `noreorder/nomacro` around branch sequence.
- **Dependencies:** Must stay ABI- and layout-consistent with `crti.S` prologue contract.
- **Integration role:** Closes the linker-concatenated init/fini functions so constructor/destructor paths return correctly.
- **Risks:** Any mismatch with `crti.S` frame size/register-save order causes corrupted return path or GP state during init/fini.
- **Study notes:** Minimal file but high criticality; correctness depends on exact instruction ordering and delay-slot semantics.

