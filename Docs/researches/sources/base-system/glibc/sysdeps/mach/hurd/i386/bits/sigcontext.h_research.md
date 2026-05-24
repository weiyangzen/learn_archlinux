# Research: sources/base-system/glibc/sysdeps/mach/hurd/i386/bits/sigcontext.h

Source group: `group-002797-c7518bd96580`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/hurd/i386/bits/ipc-perm.h`

- **Purpose:** Defines GNU Hurd/i386 `struct ipc_perm`, the SysV IPC permission metadata passed to IPC operations.
- **Important symbols/configuration:**  
  - Include guard contract: errors out unless included via `<sys/ipc.h>` (`_SYS_IPC_H` must be set).  
  - `struct ipc_perm` fields: `__key`, `uid`, `gid`, `cuid`, `cgid`, `mode`, `__seq`.  
  - Uses compact `unsigned short int` IDs/mode fields in this ABI variant.
- **Dependencies:** Relies on libc-internal type `__key_t` from the IPC type layer pulled in by `<sys/ipc.h>`.
- **Integration role:** ABI-facing layout used by SysV IPC APIs (message queues, semaphores, shared memory) on Hurd/i386; field order/size is part of compatibility surface.
- **Risks:**  
  - Any field type/order change is ABI-breaking.  
  - 16-bit uid/gid-related fields imply truncation/compat constraints versus wider-ID environments.  
  - Direct inclusion of `bits/` header bypasses intended API boundary.
- **Study notes:** This file is mostly layout definition; useful to compare against Linux/glibc variants to understand cross-platform IPC ABI differences.

## `sources/base-system/glibc/sysdeps/mach/hurd/i386/bits/sigcontext.h`

- **Purpose:** Declares Hurd/i386 machine-dependent `struct sigcontext` used by signal delivery/restoration, plus legacy signal-code constants.
- **Important symbols/configuration:**  
  - Include contract: must come through `<signal.h>` or `<sys/ucontext.h>` (`_SIGNAL_H` or `_SYS_UCONTEXT_H`).  
  - `struct sigcontext` contains: signal stack/mask state, Mach RPC ports, error code, full i386 register state, FP state, and extended xstate pointer/size.  
  - Layout aliases: `sc_i386_thread_state` and `sc_i386_float_state` mark correspondence with Mach thread/FP state blocks.  
  - BSD compatibility aliases: `sc_sp`, `sc_fp`, `sc_pc`, `sc_ps`.  
  - Deprecated non-POSIX sigcode macros for `SIGFPE`, `SIGILL`, `SIGTRAP`.
- **Dependencies:**  
  - `__sigset_t` from `<bits/types/__sigset_t.h>`.  
  - FP structs from `<mach/machine/fp_reg.h>` (`i386_fp_save`, `i386_fp_regs`, `i386_xfloat_state`).
- **Integration role:** Core contract between kernel/Mach signal trampoline and libc signal handling; comments explicitly state `trampoline.c` depends on exact layout identity.
- **Risks:**  
  - Extremely ABI/layout sensitive; edits require synchronized trampoline and Mach state handling updates.  
  - Mixed “machine-independent first, machine-dependent rest” design can be misread and accidentally reordered.  
  - Legacy sigcode constants are non-portable; modern handlers should use `SA_SIGINFO`/POSIX codes.
- **Study notes:** Treat as low-level ABI documentation. When researching signal bugs, map each `sc_*` register field to i386 trap/return paths and verify xstate handling (`xstate`, `xstate_size`) in restore code.

