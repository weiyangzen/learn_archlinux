# Research: sources/base-system/glibc/sysdeps/mips/mips32/sfp-machine.h

Source group: `group-002825-c00403673c19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mips/mips32/Implies`

- **Purpose**: Declares sysdeps layering for MIPS32 in glibc’s build selection logic.
- **Important configuration**
  - `mips/ieee754`: pulls IEEE-754 floating-point behavior/config for MIPS.
  - `mips`: inherits generic MIPS sysdeps.
  - `wordsize-32`: selects 32-bit word-size assumptions/implementations.
- **Dependencies**: glibc sysdeps resolver; downstream files in those implied directories.
- **Integration role**: Defines the inheritance chain that determines which headers/asm/helpers get compiled for the MIPS32 port.
- **Risks**: Wrong ordering or missing imply target can silently select incorrect low-level ABI/FP behavior.
- **Study notes**: Treat this as a dispatch map, not executable logic; verify effective resolution with glibc sysdeps debug/build traces when auditing behavior.

---

### `sources/base-system/glibc/sysdeps/mips/mips32/Makefile`

- **Purpose**: Enforces o32 ABI compile flag for this sysdeps subtree.
- **Important configuration**
  - If `$(CC)` does not already include `-mabi=32`, append it.
- **Dependencies**: make variable expansion; GCC/Clang MIPS backend accepting `-mabi=32`.
- **Integration role**: Prevents accidental ABI mismatch when building MIPS32-specific objects (notably startup asm/object glue).
- **Risks**: If toolchain defaults differ, omission would produce ABI-incompatible objects; duplicated/conflicting ABI flags can also cause hard-to-diagnose link/runtime issues.
- **Study notes**: Check full compiler command lines in build logs to confirm final ABI flag precedence.

---

### `sources/base-system/glibc/sysdeps/mips/mips32/crti.S`

- **Purpose**: Provides `.init`/`.fini` **prologues** and defines magic symbols `_init`/`_fini` for DT_INIT/DT_FINI emission.
- **Important symbols/configuration**
  - `JALR_RELOC` selects `R_MICROMIPS_JALR` vs `R_MIPS_JALR` based on `__mips_micromips`.
  - `PREINIT_FUNCTION` defaults to `__gmon_start__`; weak by default via `PREINIT_FUNCTION_WEAK`.
  - Emits `_init` and `_fini` as global hidden functions.
  - Uses PIC setup (`.cpload`, `.cprestore`), stack frame (`addiu $sp,-32`), and return-address save (`sw $31,28($sp)`).
  - Weak preinit call path checks GOT entry before `jalr`.
- **Dependencies**
  - `<libc-symbols.h>` macros (`weak_extern` etc.).
  - MIPS assembler directives/relocations and ABI conventions for o32.
  - Paired epilogues in `crtn.S`.
- **Integration role**: Front half of constructor/destructor section framing; startup/teardown code from multiple objects is concatenated between these prologues/epilogues.
- **Risks**
  - ABI/register-save mistakes break process init/fini flow catastrophically.
  - Relocation choice must match instruction set mode (MIPS vs microMIPS).
  - Preinit weak-call handling affects profiler hook behavior (`__gmon_start__`).
- **Study notes**: Read together with linker script behavior and `crtn.S`; this file intentionally contains only entry framing and optional preinit hook call.

---

### `sources/base-system/glibc/sysdeps/mips/mips32/crtn.S`

- **Purpose**: Supplies `.init`/`.fini` **epilogues** matching `crti.S` prologues.
- **Important symbols/configuration**
  - Restores `$31` from `28($sp)`, returns via `j $31`, and pops stack (`addiu $sp,$sp,32`) in branch delay slot.
  - Uses `noreorder/nomacro` around return sequence for exact instruction layout.
- **Dependencies**: Assumes exact frame shape established in `crti.S`.
- **Integration role**: Closes init/fini function bodies after all intervening section contributions from linked objects.
- **Risks**: Any mismatch with `crti.S` frame layout corrupts control flow at init/fini time.
- **Study notes**: This file is minimal by design; correctness is in strict symmetry with `crti.S`.

---

### `sources/base-system/glibc/sysdeps/mips/mips32/sfp-machine.h`

- **Purpose**: MIPS32 soft-fp machine tuning: word types/sizes, arithmetic “meat” macro selection, NaN semantics, and exception bit definitions.
- **Important symbols/configuration**
  - Core types: `_FP_W_TYPE_SIZE 32`, `_FP_W_TYPE unsigned long`, signed variants.
  - Multiply/divide backend macros choose 1/2/4-word wide helpers with `umul_ppmm` and udiv paths.
  - NaN payload/sign handling switches on `__mips_nan2008`:
    - `_FP_NANFRAC_*`, `_FP_QNANNEGATEDP`, and `_FP_CHOOSENAN(...)` differ between NAN2008 and legacy semantics.
  - `_FP_KEEPNANFRACP 1` preserves NaN payload paths.
  - Exception bit masks: `FP_EX_INVALID`, `DIVZERO`, `OVERFLOW`, `UNDERFLOW`, `INEXACT`.
  - `_FP_TININESS_AFTER_ROUNDING 1` sets tininess-detection policy.
- **Dependencies**
  - glibc soft-fp framework macros/types (`_FP_*`, `FP_CLS_NAN`, frac helpers).
  - Compiler predefined macro `__mips_nan2008`.
- **Integration role**: Architecture policy layer plugged into generic soft-fp algorithms; governs observable IEEE behavior for software FP operations on MIPS32 targets.
- **Risks**
  - NaN policy differences can change ABI-visible numerical corner-case behavior across toolchain/CPU modes.
  - Type-size assumptions (`unsigned long` as 32-bit here) are critical; mismatch would break arithmetic macros.
  - Exception/tininess policy impacts conformance and test-suite expectations.
- **Study notes**: When investigating FP discrepancies, first confirm whether build/runtime is NAN2008 vs legacy mode; many “unexpected” NaN results trace to this branch.

