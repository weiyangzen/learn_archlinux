# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/or1k/bits/procfs.h

Source group: `group-003138-e5c1e90e4011`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/or1k/bits/procfs.h`

### Purpose
Architecture-specific `procfs` register type definitions for Linux/OpenRISC (`or1k`) in glibc.  
It provides the register-set typedefs used by `<sys/procfs.h>` consumers (debugging/tracing/core-dump related interfaces).

### Important symbols / configuration
- `_SYS_PROCFS_H` gate:
  - Hard error if included directly; must come through `<sys/procfs.h>`.
- `#include <sys/ucontext.h>`:
  - Pulls in architecture register count definitions (`__NGREG`).
- `#define ELF_NGREG __NGREG`:
  - Exposes ELF general-register count alias expected by procfs/ELF tooling.
- `typedef unsigned long int elf_greg_t;`
  - Base scalar type for register slots.
- `typedef elf_greg_t elf_gregset_t[34];`
  - OpenRISC GPR regset shape (comment documents: 32 GPRs + PC + SR).
- `typedef elf_greg_t elf_fpregset_t[32];`
  - Floating-point register set shape.

### Dependencies
- Direct: `<sys/ucontext.h>` for `__NGREG`.
- Indirect ABI dependency: Linux/OpenRISC kernel ptrace/regset layout (the array sizes must match kernel-visible ABI expectations).

### Integration role
This file is the OpenRISC backend fragment plugged into glibc’s `sys/procfs.h` machinery.  
Tools/layers expecting ELF/procfs register arrays (e.g., debuggers via regset-style interfaces) rely on these exact typedefs and sizes.

### Risks
- ABI fragility: changing `elf_greg_t` width or array lengths breaks compatibility with ptrace/core-file expectations.
- Potential divergence risk between `ELF_NGREG` (`__NGREG`) and hardcoded `elf_gregset_t[34]` if architecture constants ever drift.
- Floating-point set uses `elf_greg_t` (integer-typed storage); consumers must interpret format correctly.

### Study notes
- This header is intentionally minimal and type-focused: no behavior, only ABI-shaping typedefs/macros.
- The comment about “tradition says array” is important: array typedef semantics are part of expected debugger/procfs conventions, not just style.

