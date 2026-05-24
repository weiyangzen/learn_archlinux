# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/x86_64/include/asm/prctl.h

Source group: `group-003210-bc40d4e09904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86_64/include/asm/prctl.h`

### Purpose
This header is a glibc compatibility shim over Linux `<asm/prctl.h>` for x86_64.  
It fills in missing `arch_prctl` constants when kernel headers are too old, especially CET Shadow Stack (`SHSTK`) and xstate permission ops.

### Important Symbols / Configuration
- `#include_next <asm/prctl.h>`: include the kernel-provided header first, then patch gaps.
- Guarded fallback defines (only if missing):
  - `ARCH_SHSTK_ENABLE` `0x5001`
  - `ARCH_SHSTK_DISABLE` `0x5002`
  - `ARCH_SHSTK_LOCK` `0x5003`
  - `ARCH_SHSTK_UNLOCK` `0x5004`
  - `ARCH_SHSTK_STATUS` `0x5005`
  - Feature bits:
    - `ARCH_SHSTK_SHSTK` `0x1`
    - `ARCH_SHSTK_WRSS` `0x2`
  - `ARCH_GET_XCOMP_PERM` `0x1022`
  - `ARCH_REQ_XCOMP_PERM` `0x1023`
- Top comment indicates technical debt: remove this file once required kernel headers provide CET bits.

### Dependencies
- Direct dependency on kernel UAPI header `<asm/prctl.h>`.
- Used indirectly by code paths that invoke `arch_prctl` on x86_64 (CET enablement/state handling, xcomp permission requests).

### Integration Role
- Ensures glibc builds and runs consistently across environments with varying kernel header versions.
- Prevents missing-macro build failures while preserving kernel-defined values when available.

### Risks
- Header-version skew: if kernel changes/extends semantics, local fallback may lag.
- Long-term duplication risk: local constants can become stale if not removed after baseline kernel update.
- Subtle runtime mismatches possible if userspace assumes support just because constants exist.

### Study Notes
- Track when glibc’s minimum required kernel headers include CET `arch_prctl` bits to retire this shim.
- Cross-check these numeric constants against current Linux `arch/x86/include/uapi/asm/prctl.h`.
- Follow usages of these macros in glibc CET/x86 startup or thread setup paths to understand behavioral impact.

