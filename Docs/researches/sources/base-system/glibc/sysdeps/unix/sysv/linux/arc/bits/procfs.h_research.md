# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/bits/procfs.h

Source group: `group-003076-fadddddc5b2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/arc/bits/procfs.h`

### Purpose
Defines ARC-specific register-set types used by `<sys/procfs.h>` in glibc, mainly for procfs/core-dump and debugger-facing register representations.

### Important symbols / configuration
- `#ifndef _SYS_PROCFS_H ... #error`: hard guard enforcing inclusion via `<sys/procfs.h>` only.
- `#include <sys/ucontext.h>`: pulls in `struct user_regs_struct` (and related arch ABI register definitions).
- `#define ELF_NGREG (...)`: number of general registers, derived from  
  `sizeof(struct user_regs_struct) / sizeof(elf_greg_t)`.
- `typedef unsigned long int elf_greg_t;`: scalar register slot type.
- `typedef unsigned long int elf_gregset_t[ELF_NGREG];`: traditional array-form GPR set.
- `typedef struct { } elf_fpregset_t;`: empty FP register set because ARCv2 has no separate FP register file in this model.

### Dependencies
- Direct: `<sys/ucontext.h>` for `struct user_regs_struct`.
- Indirect/ABI: Linux ARC ucontext/register layout; consumers expecting `sys/procfs.h` register-set types.

### Integration role
Acts as the architecture override in glibc’s `sysdeps/.../arc` tree so generic procfs interfaces map to ARC register ABI. It bridges kernel-visible register layout to user-space tools/libraries through stable typedefs/macros.

### Risks / caveats
- `ELF_NGREG` is tightly coupled to `struct user_regs_struct`; ABI/layout changes there alter register count.
- `elf_greg_t` fixed to `unsigned long` ties semantics to ARC word size and ABI expectations.
- Empty `elf_fpregset_t` may surprise tooling that assumes a non-empty FP set; integration must handle “no separate FP regs” correctly.

### Study notes
- Compare with other arches’ `bits/procfs.h` to see how FP/vector regs are modeled when present.
- Trace where `elf_gregset_t` is consumed in glibc and ptrace/core-dump related paths.
- Verify ARC `struct user_regs_struct` definition in corresponding ucontext headers to understand exact register ordering/count.

