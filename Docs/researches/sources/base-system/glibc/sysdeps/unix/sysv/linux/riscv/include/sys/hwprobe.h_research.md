# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/include/sys/hwprobe.h

Source group: `group-003166-1d714b6e60d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/include/sys/hwprobe.h`

- **Purpose**
  - RISC-V/Linux sysdeps wrapper header that chains to the next `sys/hwprobe.h` in include search order, then adds glibc-internal visibility declarations.
  - Ensures architecture-specific internal symbol exposure without replacing the public header API.

- **Important symbols / configuration**
  - Include guard pattern is indirect:
    - `#ifndef _SYS_HWPROBE_H` then `# include_next <sys/hwprobe.h>`.
    - This relies on the next header to define `_SYS_HWPROBE_H`.
  - Internal-only gate:
    - `#ifndef _ISOMAC` protects non-ISO/internal glibc declarations.
  - Internal symbol declaration:
    - `libc_hidden_proto (__riscv_hwprobe)` declares hidden visibility for the internal probe entrypoint.

- **Dependencies**
  - Depends on a prior/next `sys/hwprobe.h` in include path (`include_next` semantics).
  - Depends on glibc internal macros:
    - `_ISOMAC`
    - `libc_hidden_proto`

- **Integration role**
  - Part of glibc’s sysdeps layering for RISC-V on Linux.
  - Bridges public hwprobe interface and internal libc symbol handling so internal calls can bypass PLT/extern exposure patterns as intended.

- **Risks / edge cases**
  - `include_next` is sensitive to include path ordering; wrong header ordering can break resolution.
  - If `_SYS_HWPROBE_H` naming/guard conventions change upstream, this wrapper logic may misfire.
  - Internal declaration is excluded under `_ISOMAC`; misuse of that macro in build contexts can hide needed internals.

- **Study notes**
  - Verify where `__riscv_hwprobe` is defined and called to understand ABI/internal-call expectations.
  - Compare with equivalent headers in other architectures to confirm this is a standard hidden-proto pattern.
  - Track the originating public `sys/hwprobe.h` to map which constants/structs are expected before this wrapper is processed.

