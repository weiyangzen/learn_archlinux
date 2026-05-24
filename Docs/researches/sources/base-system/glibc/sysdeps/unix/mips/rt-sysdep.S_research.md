# Research: sources/base-system/glibc/sysdeps/unix/mips/rt-sysdep.S

Source group: `group-003052-b0b6b4743527`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/mips/entry.h`
- **Purpose:** Defines the MIPS startup entry symbol used by libc startup logic.
- **Important symbols/config:**
  - `extern void __start(void);` exposed only for non-assembly consumers.
  - `#define ENTRY_POINT __start` sets canonical entry-point alias.
- **Dependencies:** Relies on C/asm split via `__ASSEMBLY__`.
- **Integration role:** Lets generic startup code refer to `ENTRY_POINT` while MIPS binds it to `__start`.
- **Risks:** Very small file, but wrong symbol naming here would break process startup/linking on MIPS.
- **Study notes:** Track where `ENTRY_POINT` is consumed in generic startup to understand cross-arch bootstrapping.

### `sources/base-system/glibc/sysdeps/unix/mips/rt-sysdep.S`
- **Purpose:** MIPS runtime sysdep assembly shim.
- **Important symbols/config:**
  - Only `#include <sysdep.S>`, so this file is a thin architecture hook.
- **Dependencies:** Fully depends on included `sysdep.S` content.
- **Integration role:** Provides expected filename/location for rt-specific build paths while reusing common MIPS syscall-error assembly.
- **Risks:** Build/include path sensitivity; accidental divergence if `rt-sysdep.S` later gains custom logic.
- **Study notes:** Treat as indirection point; real behavior is in `sysdep.S`.

### `sources/base-system/glibc/sysdeps/unix/mips/sysdep.S`
- **Purpose:** Implements MIPS `__syscall_error`, the common syscall failure path that sets `errno` and returns `-1`.
- **Important symbols/config:**
  - `ENTRY(__syscall_error)` / `END(__syscall_error)` define callable asm function.
  - Split logic on `_LIBC_REENTRANT`:
    - Reentrant path saves frame/RA/GP, calls `__errno_location`, stores error to thread-local errno.
    - Non-reentrant path writes directly to global `errno`.
  - Optional error remap: `EWOULDBLOCK_sys -> EAGAIN` when constants differ.
  - PIC/GP handling via `SETUP_GPX`, `SETUP_GPX64`, `SAVE_GP`, `RESTORE_GP64`.
- **Dependencies:**
  - Includes `<sysdep.h>`, `<errno.h>`, `<sys/asm.h>`.
  - Uses macros/types from MIPS asm ABI support (`PTR_SUBU`, `REG_S`, `REG_L`, frame constants).
  - Depends on `__errno_location` symbol in reentrant builds.
- **Integration role:** Centralizes syscall wrapper error semantics for MIPS glibc stubs so all wrappers get consistent errno behavior.
- **Risks:**
  - ABI/frame-size mistakes can corrupt stack/RA on some MIPS ABIs.
  - PIC GP setup/restore bugs are subtle and can cause runtime crashes.
  - Incorrect reentrant/non-reentrant selection breaks thread safety of `errno`.
- **Study notes:** Compare with other arch `sysdep.S` implementations to understand common contract (`v0` carries errno on entry; return `-1`).

### `sources/base-system/glibc/sysdeps/unix/mips/sysdep.h`
- **Purpose:** MIPS assembler-side syscall/pseudo-wrapper macro layer for glibc.
- **Important symbols/config:**
  - Function scaffolding macros: `ENTRY`, `END`, `PSEUDO_END*`.
  - Syscall wrapper starters: `PSEUDO_NOERRNO`, `PSEUDO_ERRVAL` (load syscall number in `v0`, issue `syscall`).
  - Return helpers: `ret`, `ret_NOERRNO`, `ret_ERRVAL`.
  - Register aliases: `r0`, `r1`, `MOVE`.
  - Label macro `L(label)` varies by ABI (`_ABIO32` vs others).
- **Dependencies:**
  - Includes `<isarev.h>`, `<sgidefs.h>`, `<sysdeps/unix/sysdep.h>`, and assembler-only `<regdef.h>`.
  - Requires external definitions such as `SYS_ify(...)` and syscall numbers.
- **Integration role:** Shared macro contract used by MIPS assembly syscall stubs across libc, ensuring consistent prologue/epilogue and symbol metadata (`.ent`, `.size`, CFI).
- **Risks:**
  - Macro misuse can silently generate malformed unwind/debug metadata.
  - ABI-dependent label behavior (`$L` vs `.L`) can affect assembler/linker compatibility.
  - `.set noreorder` + delay-slot behavior requires careful instruction sequencing.
- **Study notes:** Read alongside generated syscall stub assembly to see full expansion; verify how generic `sysdeps/unix/sysdep.h` plugs into MIPS-specific wrappers.

