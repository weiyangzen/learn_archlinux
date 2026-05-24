# Research: sources/base-system/glibc/sysdeps/unix/mips/mips64/sysdep.h

Source group: `group-003054-2bdcb6266ebe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/mips/mips64/sysdep.h`

### Purpose
Architecture-specific syscall wrapper macro definitions for glibc on Unix/MIPS64 assembly paths.  
This file overrides/extends generic MIPS `sysdep.h` behavior for assembler code, especially how `PSEUDO(...)` syscall stubs route errors to `__syscall_error`.

### Important symbols and configuration
- `#include <sysdeps/unix/mips/sysdep.h>`: pulls common MIPS syscall support first.
- `#ifdef __ASSEMBLER__`: content is only for assembly sources.
- `#include <sys/asm.h>`: assembler helper macros (`ENTRY`, register helpers, etc.).
- `#ifdef __PIC__` branch:
  - Defines `PSEUDO(name, syscall_name, args)` using PIC-safe sequence:
    - `.cpsetup` / `.cpreturn` and `cfi_*` directives for GP and unwind state.
    - Loads `t9` with `__syscall_error` via `PTR_LA`, then `jr t9`.
    - Stub body sets `v0 = SYS_ify(syscall_name)`, executes `syscall`, and branches on `a3 != 0` to error path (`99b`).
- non-PIC branch:
  - Simpler jump to `__syscall_error` label `99: j __syscall_error; nop`.
  - Also emits syscall body and same `a3` error check.
- `L(syse1)` marks post-syscall success continuation label.

### Dependencies
- Internal glibc headers/macros: `SYS_ify`, `ENTRY`, `PTR_LA`, `L(...)`, CFI macros.
- MIPS ABI conventions:
  - `v0` carries syscall number / return.
  - `a3` indicates syscall error flag on return.
  - `t9`/`gp` handling required under PIC.

### Integration role
Used by glibc assembly syscall implementation files on MIPS64 to generate consistent syscall entry stubs with standardized error handling and unwind metadata. It is a low-level portability layer between libc syscall glue and MIPS calling/relocation conventions.

### Risks / sharp edges
- Control flow intentionally “jumps backward” to label `99`/`__syscall_error`, which can confuse debugging/backtraces.
- PIC/non-PIC divergence: subtle ABI bugs can appear if GP/T9 setup is altered incorrectly.
- Reorder/noreorder assembler mode transitions are sensitive; wrong placement can affect instruction scheduling/hazards.
- Error detection relies on `a3`; any ABI mismatch would break errno handling.

### Study notes
- Compare with sibling MIPS32 or generic MIPS `sysdep.h` to see why MIPS64 needs this exact `PSEUDO` shape.
- Trace one real syscall stub that includes this header to understand macro expansion end-to-end.
- Inspect `__syscall_error` implementation to complete the error path model (errno set + return convention).

