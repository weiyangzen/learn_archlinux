# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.15

Source group: `group-002198-1089cecdb233`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/ChangeLog.old/ChangeLog.15`

### Purpose
- Historical maintenance log for glibc leading into **2.3.4** (mostly 2004 entries), spanning libc core, dynamic loader, NSS/NSCD, resolver, regex, malloc, libio, architecture ports, and build/configure rules.
- Serves as provenance for bug fixes, ABI/symbol visibility changes, new tests, and cross-architecture syscall/runtime behavior updates.

### Important Symbols / Configuration Knobs
- Dynamic loader/linking: `dlmopen`, `Lmid_t`, `LM_ID_BASE`, `LM_ID_NEWLM`, `RTLD_DEEPBIND`, namespace structures (`_dl_ns`, `DL_NNS`), `__RTLD_CALLMAP`, private `libdl` hook plumbing (`_dlfcn_hook`).
- Hardening/fortify: `_FORTIFY_SOURCE`, `__USE_FORTIFY_LEVEL`, `__chk_fail`, `__*chk` entry points, `_IO_FLAGS2_CHECK_PERCENT_N` (later renamed `_IO_FLAGS2_FORTIFY`).
- Secure execution/env filtering: `UNSECURE_ENVVARS` additions (`LD_DEBUG`, `LD_SHOW_AUXV`, etc.), secure rtld env processing changes.
- NSCD evolution: persistent mmap-backed caches, shared mappings with clients, `GETAI`/`INITGROUPS` request types, SELinux checks, dynamic worker-thread scaling, paranoia/restart mode.
- Time/locale/resolver knobs: `RES_NOIP6DOTINT`, `AI_NUMERICSERV`, getaddrinfo canonical-name behavior revisions, timezone reload logic.
- Syscall/arch infra: broad introduction/cleanup of `INTERNAL_SYSCALL_NCS`, `RTLD_PRIVATE_ERRNO` split to `rtld_errno`, many `clone.S` NPTL PID-cache fixes across architectures.

### Dependencies and Affected Areas
- Tight coupling across: `elf/` (rtld), `dlfcn/`, `nss/` + `nscd/`, `resolv/`, `posix/regex`, `malloc/`, `libio/`, and many `sysdeps/*` architecture trees.
- Build-system dependencies include `configure.in`, `Makeconfig`, `Makerules`, per-arch `Makefile` logic, and generated artifacts (`configure`, errlist tables, tests).
- Many entries are synchronization points with external interfaces: Linux kernel headers/syscalls, SELinux, GCC behavior changes, and tzdata imports.

### Integration Role
- This file is not executable code; it is integration metadata mapping when and why behavior changed.
- Useful for:
  - Tracing regression origin (by date/subsystem/BZ id).
  - Understanding symbol/ABI exposure decisions.
  - Reconstructing why specific test cases were added (e.g., `tst-dlmopen*`, `tst-getaddrinfo2`, `tst-chk*`, regex tests).

### Risks / Caveats
- High change density and cross-cutting edits mean easy misattribution if used without opening the referenced source files.
- Some entries are typo-only, formatting-only, or regenerate-only; they look similar to semantic fixes.
- Architecture-specific fixes (Alpha/IA64/MIPS/PPC/SPARC/S390/SH/x86) can hide portability assumptions if generalized.
- Historical semantics (2004 glibc + kernel/GCC assumptions) may not map directly to modern behavior.

### Study Notes
- Best clustered reading order:
  1. `elf/` + `dlfcn/` namespace and deepbind changes (`dlmopen`, `_dl_ns`, `RTLD_DEEPBIND`).
  2. NSCD redesign (persistent cache, shared mappings, SELinux, GETAI/INITGROUPS).
  3. Fortify/hardening introduction (`__*chk`, stdio/string wrappers).
  4. getaddrinfo/resolver behavior and DNS canonname handling.
  5. regex engine refactors (Bonzini series) and associated tests.
- Use BZ tags (`[BZ #…]`) as anchors for bug-driven deep dives.
- Pair each changelog entry with the touched path for verification; this file alone is a map, not ground truth code.

