# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/mips16/mips16-syscall3.c

Source group: `group-003119-a3df2f0b229e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/mips16/Makefile`
- **Purpose:** Registers MIPS16-specific syscall wrapper objects for glibc build when `subdir == misc`.
- **Important symbols/configuration:**  
  - `sysdep_routines += mips16-syscall0 ... mips16-syscall4`  
  - Per-file `CFLAGS-*.c += -fexceptions`
- **Dependencies:** glibc make rules for `sysdep_routines`; source files `mips16-syscall{0..4}.c`.
- **Integration role:** Ensures these wrappers are compiled and linked into libc internals for MIPS32/MIPS16 Linux builds.
- **Risks:** Build-scope gating (`subdir == misc`) is easy to break during refactors; removing `-fexceptions` could affect unwind/exception metadata behavior for these stubs.
- **Study notes:** Track where `misc` subdir consumes these routines and why only arities 0–4 are emitted here.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/mips16/Versions`
- **Purpose:** Version-script entry exposing wrapper symbols as internal-only ABI.
- **Important symbols/configuration:** `GLIBC_PRIVATE` exports `__mips16_syscall0` … `__mips16_syscall4`.
- **Dependencies:** glibc symbol versioning/linker scripts.
- **Integration role:** Keeps wrappers available to libc internals without making them public API.
- **Risks:** Renaming/removing symbols without matching version-script edits causes link/runtime ABI issues.
- **Study notes:** Confirm all call sites are internal and that no public symbol set depends on these names.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/mips16/mips16-syscall.h`
- **Purpose:** Declares/normalizes MIPS16 syscall wrapper interfaces and dispatch macros by argument count.
- **Important symbols/configuration:**  
  - Prototypes: `__mips16_syscall0..4` marked `__nomips16`, return `long long int`.  
  - Macros cast all args and syscall `number` to `long int`.  
  - `__mips16_syscall5..7` map to regular `__mips_syscall5..7`.
- **Dependencies:** `__nomips16` attribute and `__mips_syscall{5,6,7}` definitions from broader MIPS sysdep headers.
- **Integration role:** Central call-shape adapter used by MIPS16-aware internal syscall paths.
- **Risks:** Type-cast assumptions (`long int` width/sign) are architecture-sensitive; macro/function same-name pattern relies on local `#undef` discipline in C files.
- **Study notes:** Verify why only 0–4 need dedicated MIPS16 implementations and how 5–7 safely reuse non-MIPS16 wrappers.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/mips16/mips16-syscall0.c`
- **Purpose:** Concrete 0-argument MIPS16 syscall wrapper.
- **Important symbols/configuration:**  
  - `#undef __mips16_syscall0` (switch from macro to function symbol).  
  - Uses `union __mips_syscall_return ret;` and `INTERNAL_SYSCALL_MIPS16(number, ret.reg.v1, 0)`.  
  - Returns `ret.val` (`long long int`).
- **Dependencies:** `<sysdep.h>` for syscall macro + return union layout.
- **Integration role:** Provides ABI symbol `__mips16_syscall0` used by internal callers needing MIPS16-safe syscall entry.
- **Risks:** Correctness depends on `ret.reg.v0/v1` packing contract in `union __mips_syscall_return`.
- **Study notes:** Inspect `INTERNAL_SYSCALL_MIPS16` expansion to confirm error/errno signaling path.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/mips16/mips16-syscall1.c`
- **Purpose:** 1-argument variant of MIPS16 syscall wrapper.
- **Important symbols/configuration:** Calls `INTERNAL_SYSCALL_MIPS16(number, ret.reg.v1, 1, a0)`.
- **Dependencies:** Same as syscall0 plus calling convention for `a0`.
- **Integration role:** Internal bridge for syscalls needing one argument under MIPS16 constraints.
- **Risks:** Argument ordering/count must exactly match macro contract; subtle ABI bugs if altered.
- **Study notes:** Compare with non-MIPS16 1-arg wrapper for parity in error/result handling.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/mips16/mips16-syscall2.c`
- **Purpose:** 2-argument MIPS16 syscall wrapper.
- **Important symbols/configuration:** `INTERNAL_SYSCALL_MIPS16(number, ret.reg.v1, 2, a0, a1)`.
- **Dependencies:** `<sysdep.h>` syscall internals and register-return conventions.
- **Integration role:** Extends same wrapper pattern for two syscall arguments.
- **Risks:** Any macro-side change in variadic handling can silently break this family.
- **Study notes:** These files are template-like; consistency checks across arities are high-value.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/mips16/mips16-syscall3.c`
- **Purpose:** 3-argument MIPS16 syscall wrapper.
- **Important symbols/configuration:** `INTERNAL_SYSCALL_MIPS16(number, ret.reg.v1, 3, a0, a1, a2)`.
- **Dependencies:** Same syscall machinery and return union contract.
- **Integration role:** Supports common 3-arg Linux syscalls for MIPS16 internal paths.
- **Risks:** Copy-pattern maintenance risk; small edits can desynchronize arity vs argument list.
- **Study notes:** Good candidate for generated code, but explicit files keep symbol/version control straightforward.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/mips16/mips16-syscall4.c`
- **Purpose:** 4-argument MIPS16 syscall wrapper.
- **Important symbols/configuration:** `INTERNAL_SYSCALL_MIPS16(number, ret.reg.v1, 4, a0, a1, a2, a3)`.
- **Dependencies:** `sysdep.h` MIPS internals; private symbol export in `Versions`.
- **Integration role:** Highest-arity dedicated MIPS16 implementation before fallback to regular wrappers (5–7 in header).
- **Risks:** Boundary split (dedicated up to 4, generic after) is an architectural assumption; if calling convention constraints change, this split may become invalid.
- **Study notes:** Verify historical rationale for arity cutoff and whether tests cover 4-arg + 5-arg transitions.

