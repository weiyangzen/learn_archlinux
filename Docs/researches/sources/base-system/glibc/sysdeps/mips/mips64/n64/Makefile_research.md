# Research: sources/base-system/glibc/sysdeps/mips/mips64/n64/Makefile

Source group: `group-002833-7a0495565ef2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips64/n64/Implies`

- **Purpose:** Declares inherited sysdeps layers for the MIPS64 n64 variant so glibc pulls the correct ABI, FP, and word-size implementations.
- **Important configuration:**  
  - `mips/ieee754` and `ieee754/ldbl-128` select IEEE754 behavior and 128-bit `long double` support path.  
  - `mips/mips64`, `mips`, `wordsize-64` ensure 64-bit MIPS and generic 64-bit assumptions are active.
- **Dependencies:** Relies on glibc sysdeps resolution order; these entries are not code, but build-selection inputs.
- **Integration role:** Acts as the inheritance “routing table” for this ABI directory, controlling which lower-level sources are visible to the build.
- **Risks:** Wrong or reordered implies entries can silently select incompatible implementations (ABI/FP mismatches) at build time.
- **Study notes:** Read this first when tracing why a symbol implementation came from a specific sysdeps subtree.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips64/n64/Makefile`

- **Purpose:** Enforces n64 ABI build behavior and enables distinct `long double` function set.
- **Important configuration:**  
  - `long-double-fcts = yes` indicates separate `long double` routines are expected.  
  - Adds `-mabi=64` to `CC` if not already present.
- **Dependencies:** Depends on make variable expansion and compiler flag parsing (`$(filter -mabi=64,$(CC))`).
- **Integration role:** Guards ABI correctness for all objects built in this sysdeps directory.
- **Risks:** If `-mabi=64` is missing, object ABI can diverge; if duplicated/overridden elsewhere, debugging ABI issues becomes harder.
- **Study notes:** Verify final compile command lines when diagnosing MIPS ABI link/runtime failures.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips64/n64/crti.S`

- **Purpose:** Provides `.init`/`.fini` prologues and defines `_init`/`_fini` function entry symbols for linker-emitted `DT_INIT`/`DT_FINI`.
- **Important symbols/configuration:**  
  - Includes `<libc-symbols.h>`.  
  - `JALR_RELOC` chooses `R_MICROMIPS_JALR` vs `R_MIPS_JALR` under `__mips_micromips`.  
  - `PREINIT_FUNCTION` defaults to `__gmon_start__`; weak behavior controlled by `PREINIT_FUNCTION_WEAK` (default `1`).  
  - `_init`/`_fini` are global, hidden, type function.
- **Key mechanics:**  
  - Sets up stack frame and saves `$28` (`gp`) and `$31` (`ra`).  
  - Reconstructs `gp` using `%gp_rel(...)` sequence relative to current function.  
  - In `_init`, conditionally calls preinit target when weak symbol resolves non-null.
- **Dependencies:** MIPS64 n64 calling convention/register usage, assembler relocation expressions, dynamic linker interpretation of `_init/_fini`.
- **Integration role:** Front half of constructor/destructor section framing; paired with `crtn.S` epilogues.
- **Risks:** Highly ABI/relocation-sensitive; changes to register save/restore, gp setup, or relocation type can break startup/teardown in subtle ways.
- **Study notes:** Compare with sibling ABI variants (`n32/o32`) to understand gp and relocation differences.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips64/n64/crtn.S`

- **Purpose:** Supplies `.init`/`.fini` epilogues that close the prologues emitted by `crti.S`.
- **Important symbols/configuration:**  
  - No new global symbols; emits tail code in `.init` and `.fini`.  
  - Restores `$31` and `$28`, returns via `j $31`, adjusts stack with delayed `daddiu $sp,$sp,16`.  
  - Uses `.set noreorder`/`.set nomacro` around branch-delay-sensitive return sequence.
- **Dependencies:** Must match exact frame layout established in `crti.S` (`$28` at `0($sp)`, `$31` at `8($sp)`, frame size 16).
- **Integration role:** Back half of init/fini framing so linker-concatenated section bodies execute with correct prologue/epilogue.
- **Risks:** Any mismatch with `crti.S` stack/register contract causes corrupted return state during process init/fini.
- **Study notes:** Treat `crti.S` + `crtn.S` as a coupled unit; review both together before modifying either.

