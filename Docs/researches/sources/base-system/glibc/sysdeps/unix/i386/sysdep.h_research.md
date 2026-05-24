# Research: sources/base-system/glibc/sysdeps/unix/i386/sysdep.h

Source group: `group-003050-5fefd80ba9f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/i386/sysdep.h`

### Purpose
Architecture/OS-specific syscall support header for glibc on Unix-like `i386`, primarily for assembly sources. It layers generic Unix syscall machinery with i386 register/call conventions and defines the low-level syscall invocation macro used by asm stubs.

### Important Symbols / Configuration
- `#include <sysdeps/unix/sysdep.h>`: pulls generic Unix syscall abstractions/macros.
- `#include <sysdeps/i386/sysdep.h>`: pulls i386-specific low-level definitions.
- `#ifdef __ASSEMBLER__`: this file’s core macros are only active in assembler context.
- `DO_CALL(syscall_name, args)`:
  - Loads syscall number into `%eax` via `lea SYS_ify(syscall_name), %eax`.
  - Executes `lcall $7, $0` (legacy Linux/i386 syscall gateway convention).
  - Comment indicates intentional separability so other `sysdep.h` layers can redefine `DO_CALL`.
- Register aliases:
  - `r0` → `%eax` (primary return register)
  - `r1` → `%edx` (secondary return register)
  - `scratch` → `%ecx` (caller-clobbered temp)
- `MOVE(x,y)` → `movl x, y` helper macro.

### Dependencies
- Relies on `SYS_ify(...)` and other conventions from included sysdep headers.
- Depends on GNU assembler preprocessing path (`__ASSEMBLER__`) and i386 ABI/register semantics.
- Implicit dependency on kernel/userspace syscall ABI matching `lcall` interface on this target path.

### Integration Role
- Serves as a glue layer between generic glibc syscall wrapper templates and concrete i386 Unix assembly call sequence.
- Provides reusable register naming and move abstraction so syscall wrapper asm can stay structurally consistent across architectures.
- Supports override patterns where higher/lower sysdep layers replace `DO_CALL` while keeping surrounding conventions.

### Risks / Maintenance Concerns
- Uses legacy syscall entry (`lcall`) that is highly ABI/port specific; misuse outside intended platform/configuration would break.
- Subtle correctness depends on exact register/clobber expectations and macro expansion order from included headers.
- Any divergence between kernel syscall ABI and this call sequence could cause hard-to-debug runtime failures.

### Study Notes
- Read alongside:
  - `sysdeps/unix/sysdep.h` (generic syscall wrapper framework)
  - `sysdeps/i386/sysdep.h` (i386 shared conventions)
- Track where `DO_CALL` is redefined in neighboring sysdep layers to understand variant entry paths.
- For behavior validation, inspect actual generated asm syscall stubs that consume `r0/r1/scratch` and `MOVE`.

