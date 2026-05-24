# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-tile

Source group: `group-002205-d0d19a57af11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/ChangeLog.old/ChangeLog.ports-tile`

- **Purpose:** Historical changelog for the TILE-Gx/TILEPro glibc ports during the old `ports` add-on period. It explicitly states this file is archival, and later changes moved to the top-level glibc `ChangeLog` after the port was merged into main sysdeps layout (not add-on).
- **Important symbols/configuration touched:**
- `sysdeps/tile` and `sysdeps/unix/sysv/linux/tile` directory moves into core tree (2014-02-10).
- Dynamic loader/runtime hooks: `_dl_after_load`, `_dl_unmap`, `sim_dlclose`, `_dl_var_init`, `DL_AFTER_LOAD`.
- ABI/versioning artifacts: many `*.abilist` updates across `tilepro`, `tilegx32`, `tilegx64`; symbol additions/removals like `secure_getenv`, `__cxa_thread_atexit_impl`, `clock_*`, `pthread_atfork`.
- Linux interface headers/macros: `sys/ptrace.h` (`PTRACE_*`, `__ptrace_peeksiginfo_args`), `bits/siginfo.h`, `bits/mman.h`, `kernel-features.h` assumptions removal.
- Threading/locking/context paths: `nptl/lowlevellock.h` futex PI/requeue macros, `clone.S`, `getcontext/setcontext/swapcontext`.
- Arch math/string/runtime internals: `s_fma.c`, `s_fmaf.c`, `math_private.h`, `tls-macros.h`, `__tls_get_addr.S`, tilegx/tilepro optimized string/memory files.
- **Dependencies:** Strong coupling to glibc `sysdeps` layering, Linux kernel ABI evolution (ptrace, siginfo, futex, vdso), assembler/linker/compiler feature support (e.g., large memory model checks), and glibc symbol-version policy via abilists.
- **Integration role:** Acts as migration/audit trace for how TILE support was bootstrapped and stabilized across loader, NPTL, math, ABI lists, and Linux syscall/header glue before and during upstream integration.
- **Risks when using this source:**
- It is **not** a current source of truth for post-merge TILE changes.
- Entries are terse and commit-style; they omit rationale/details unless paired with corresponding diffs/BZ reports.
- Some items are mechanical (whitespace/copyright regen), so signal-to-noise can be uneven.
- **Study notes:**
- Treat this as a chronology map: first locate subsystem (`dl-*`, `nptl`, `bits/*`, `tilegx/*`), then inspect actual files/commits for semantics.
- Use BZ IDs called out here (`#15754`, `#15759`, `#15465`, `#15234`, etc.) to recover intent for behavior-impacting changes.
- For anything after 2014-02-10, continue in top-level glibc changelog/history, not this archival file.

