# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/ucontext.h

Source group: `group-003207-1ab6c60d7839`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/debugreg.h`
- **Purpose**: Defines x86 debug-register indices and bit masks (`DR0`-`DR7`-style access via `u_debugreg[]`) for ptrace/debug tooling.
- **Important symbols/config**:
  - Register slots: `DR_FIRSTADDR..DR_LASTADDR`, `DR_STATUS`, `DR_CONTROL`.
  - Status bits: `DR_TRAP0..DR_TRAP3`, `DR_STEP`, `DR_SWITCH`.
  - Control encoding: `DR_CONTROL_SHIFT`, `DR_CONTROL_SIZE`, access modes (`DR_RW_*`), watch lengths (`DR_LEN_*`, with `DR_LEN_8` only on `__x86_64__`).
  - Enable-field helpers: local/global shifts and masks.
  - Reserved mask differs by arch width: `DR_CONTROL_RESERVED` is 64-bit on x86_64, 32-bit on x86.
- **Dependencies**: Pure macro header; depends on `__x86_64__` compile-time branch.
- **Integration role**: Used with `ptrace`/`struct user` debug register arrays to set hardware breakpoints/watchpoints correctly.
- **Risks**: Wrong bit composition can trigger invalid debug control state; reserved-bit handling is arch-sensitive.
- **Study notes**: Pair with `sys/user.h` (`u_debugreg[8]`) and kernel ptrace ABI docs for DR7 layout semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/elf.h`
- **Purpose**: Legacy compatibility shim.
- **Important symbols/config**:
  - Hard error on `__x86_64__` (`unsupported`).
  - Warning on 32-bit that header is obsolete; redirects to `<sys/procfs.h>`.
- **Dependencies**: `<sys/procfs.h>`.
- **Integration role**: Keeps old includes building while steering users to procfs interfaces.
- **Risks**: Any new code using this is already on deprecated path; impossible on x86_64.
- **Study notes**: Treat as deprecation marker, not a real ELF API surface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/io.h`
- **Purpose**: User-space x86 port-I/O API: permission syscalls plus inline asm for in/out instructions.
- **Important symbols/config**:
  - Syscalls: `ioperm(from,num,turn_on)`, `iopl(level)`.
  - Inline ops: scalar (`inb/inw/inl`, `outb/outw/outl`), delayed `_p` variants, string ops (`ins*`/`outs*` with `rep`).
  - GNU C gated: inlines only under `__GNUC__ >= 2`.
- **Dependencies**: `<features.h>`, GCC inline asm, x86 ISA I/O instructions.
- **Integration role**: Low-level hardware access path for drivers/tools running in userspace with elevated privilege.
- **Risks**: Privileged, architecture-specific, and dangerous; misuse can hang hardware or violate isolation. `_p` delay via port `0x80` is legacy and platform-dependent.
- **Study notes**: Check privilege model (`CAP_SYS_RAWIO`/root) and whether modern kernel/hardware even permits intended port access.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/perm.h`
- **Purpose**: Minimal declarations for x86 I/O permission controls.
- **Important symbols/config**: Declares `ioperm` and `iopl` only.
- **Dependencies**: `<features.h>`.
- **Integration role**: Lightweight alternative include for permission APIs without inline port-I/O helpers.
- **Risks**: Same privilege/security implications as `sys/io.h`; API is Linux/x86 specific.
- **Study notes**: Functionality overlaps `sys/io.h`; include choice mostly affects whether inline I/O helpers are visible.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/ptrace.h`
- **Purpose**: x86 Linux `ptrace` request enum and aliases, plus shared ptrace definitions.
- **Important symbols/config**:
  - Core requests: trace, peek/poke, continue/kill/singlestep, attach/detach, syscall-stop controls.
  - Register/TLS ops: `PTRACE_GETREGS/SETREGS`, FP variants, `GET/SET_THREAD_AREA`, `ARCH_PRCTL` (x86_64 only).
  - Modern event/config ops: `PTRACE_SETOPTIONS`, `GETEVENTMSG`, `PEEKSIGINFO`, seccomp/rseq/syscall-user-dispatch configs.
  - Includes self-name `#define` entries for preprocessor visibility of enum constants.
- **Dependencies**: `<features.h>`, `<bits/types.h>`, `<bits/ptrace-shared.h>`.
- **Integration role**: Main libc-exposed request-number contract between debuggers/tracers and kernel ptrace ABI.
- **Risks**: ABI/version drift against kernel capabilities; not every request is supported on all kernels. Arch-conditional requests must be gated carefully.
- **Study notes**: Correlate with `sys/reg.h`, `sys/user.h`, and `ucontext` register layouts when decoding traced state.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/reg.h`
- **Purpose**: Register index constants for ptrace-returned general register arrays.
- **Important symbols/config**:
  - x86_64 indices (`R15..GS`) over 8-byte slots.
  - x86 indices (`EBX..SS`) over 4-byte slots.
- **Dependencies**: `__x86_64__` conditional only.
- **Integration role**: Lets tracers index raw register arrays deterministically.
- **Risks**: Easy to mix with other layouts (`ucontext`, `user_regs_struct`) that have different ordering/naming.
- **Study notes**: Use only with the specific ptrace array format described in comments.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/ucontext.h`
- **Purpose**: Defines user-context/signal-frame machine state types for x86 and x86_64.
- **Important symbols/config**:
  - Visibility macro `__ctx(fld)` changes field names based on `__USE_MISC`.
  - Arch-specific `greg_t`, `__NGREG`, `gregset_t`, and GNU register enums (`REG_*`).
  - FP state structs (`_libc_fpstate` variants), `fpregset_t`, `mcontext_t`, `ucontext_t`.
  - x86_64 keeps richer FXSAVE/XMM state and `__ssp`; i386 keeps historical pointer-based `fpregs` plus `oldmask/cr2`.
- **Dependencies**: `<features.h>`, `<bits/types.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`.
- **Integration role**: Core ABI surface for signal handlers, context switching APIs, and crash/unwind tooling.
- **Risks**: ABI-sensitive memory layouts; mixing kernel/libc structure assumptions can corrupt state interpretation.
- **Study notes**: Distinguish from ptrace/user structs; similar concepts, different contracts and ordering.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/user.h`
- **Purpose**: Exposes Linux `struct user*` register/core-dump-oriented layouts; explicitly warns it is mainly for GDB.
- **Important symbols/config**:
  - Arch-split `user_regs_struct`, FP structs (`user_fpregs_struct`, plus `user_fpxregs_struct` on 32-bit), and top-level `struct user`.
  - Contains debug registers array (`u_debugreg[8]`) and legacy process-size/address metadata.
  - Page macros: `PAGE_SHIFT/SIZE/MASK`, `NBPG`, `UPAGES`, and host address helpers.
- **Dependencies**: `__x86_64__` conditional; standalone otherwise.
- **Integration role**: Debugger/core tooling ABI bridge for low-level process state extraction.
- **Risks**: Header itself cautions against general use; fields are legacy/ABI-bound and easy to misuse in application logic.
- **Study notes**: Cross-reference with `sys/debugreg.h` for debug register bit/slot semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/sys/vm86.h`
- **Purpose**: 32-bit-only virtual-8086 mode interface wrapper.
- **Important symbols/config**:
  - `#error` on x86_64 (unsupported).
  - Includes kernel ABI header `<asm/vm86.h>`.
  - Declares `vm86(subfunction, struct vm86plus_struct *info)`.
- **Dependencies**: `<features.h>`, kernel `asm/vm86.h`.
- **Integration role**: Thin libc declaration layer over obsolete/specialized kernel vm86 mechanism.
- **Risks**: Non-portable, unavailable on x86_64, and tied to legacy execution mode assumptions.
- **Study notes**: Treat as legacy compatibility API; modern code generally avoids vm86 paths.

