# Research: sources/base-system/glibc/sysdeps/mach/sys/syscall.h

Source group: `group-002810-7a4aebe5a29d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/mach/sys/reboot.h`

- **Purpose**
  - Declares Mach/4.3BSD-style reboot interface and boot-flag/device-number constants for user space and kernel-adjacent builds.
  - Exposes `reboot(int __howto)` and the bitmask contract for reboot/halt/debug boot behavior.

- **Important symbols / configuration**
  - Reboot flags: `RB_AUTOBOOT`, `RB_ASKNAME`, `RB_SINGLE`, `RB_KDB`, `RB_HALT`, `RB_INITNAME`, `RB_DFLTROOT`, `RB_NOBOOTRC`, `RB_ALTBOOT`, `RB_UNIPROC`, `RB_DEBUGGER`, `RB_SHIFT`.
  - Boot device decoding/encoding macros: `B_*SHIFT`, `B_*MASK`, `B_ADAPTOR(...)`, `B_CONTROLLER(...)`, `B_UNIT(...)`, `B_PARTITION(...)`, `B_TYPE(...)`, `B_MAGICMASK`, `B_DEVMAGIC`, `MAKEBOOTDEV(...)`.
  - Conditional kernel export: `extern int boothowto;` only under `#ifdef KERNEL` and not assembler (`#ifndef __ASSEMBLER__`).
  - ABI/C linkage wrappers: `__BEGIN_DECLS`, `__END_DECLS`, and `__THROW` via `<features.h>`.

- **Dependencies**
  - Direct include dependency: `<features.h>`.
  - Semantic dependency on Mach reboot/host_reboot behavior and historical BSD boot flag conventions.

- **Integration role**
  - Acts as the Mach sysdeps `sys/reboot.h` compatibility surface inside glibc, bridging libc callers and Mach reboot flag conventions.
  - Preserves legacy boot device bit-packing format so older kernel/startup conventions remain interoperable.

- **Risks / caveats**
  - `RB_DFLTROOT` and `RB_NOBOOTRC` share value `0x20`; this alias is historical but can confuse interpretation.
  - Some flag comments are context-dependent (e.g., `RB_HALT`, `RB_DEBUGGER` behavior differs for `host_reboot()`), so misuse is easy if caller assumes Linux semantics.
  - Boot device macros encode legacy layout and magic constants; portability outside Mach/BSD lineage is low.

- **Study notes**
  - Verify call path from `reboot()` in Mach sysdeps implementation to kernel RPC/syscall layer.
  - Trace where `boothowto` is consumed in kernel/startup code to understand practical effect of each `RB_*` bit.
  - Compare with non-Mach glibc `sys/reboot.h` to avoid cross-platform assumption errors.

---

### FILE: `sources/base-system/glibc/sysdeps/mach/sys/syscall.h`

- **Purpose**
  - Minimal redirect note indicating Mach syscall definitions live in `<mach/syscall_sw.h>`.

- **Important symbols / configuration**
  - No macros or declarations here; it is effectively a placeholder/comment-only header.

- **Dependencies**
  - Logical dependency on `<mach/syscall_sw.h>` for actual syscall number/interface definitions.

- **Integration role**
  - Prevents duplication in Mach sysdeps by centralizing syscall switch definitions in Mach headers rather than libc-local `sys/syscall.h`.

- **Risks / caveats**
  - Code expecting Linux-style `SYS_*`/`__NR_*` from `sys/syscall.h` may fail or behave differently in this Mach-targeted tree.
  - Easy to overlook because file content is only a comment.

- **Study notes**
  - Locate and review `mach/syscall_sw.h` to understand real syscall constants and mapping strategy.
  - Audit consumers including `sys/syscall.h` to confirm they do not assume non-Mach definitions.

