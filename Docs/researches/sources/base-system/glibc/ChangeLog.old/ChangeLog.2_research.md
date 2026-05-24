# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.2

Source group: `group-002199-58944282078b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/ChangeLog.old/ChangeLog.2`

### Purpose
Historical maintenance log for early glibc (roughly Sep 1992 to Jan 1994), capturing release points (`1.05` through `1.07`) and fine-grained edits across build system, sysdeps ports, libc APIs, stdio, malloc, time, and POSIX conformance work.

### Important Symbols / Configuration Signals
- Build orchestration is centered on `Makeconfig`, `Makerules`, top-level `Makefile`, and `configure.in` changes.
- Repeated config knobs/macros: `_LIBC`, `__GNU_LIBRARY__`, `HAVE_GNU_LD`, `HAVE_GNU_AS`, `NO_UNDERSCORES`, `__USE_*` feature guards.
- Syscall/plumbing portability shows up via `sysdep.h`, generated `syscall.h`, `errnos.h`, `ioctls.h`, and per-OS sysdeps trees.
- ABI/API shaping appears in headers like `posix/sys/wait.h`, `signal/signal.h`, `termios/termios.h`, `time/sys/time.h`, `io/fcntl.h`, `dirent/dirent.h`.
- Notable subsystem transitions:
  - `stdio/printf_fp.c` rewrite to GMP-style multiprecision helpers (`dbl2mpn`, `gmp.h`, mpn files).
  - Ongoing `time`/timezone ingestion from ADO (`zic`, `zdump`, zone data files).
  - Major sysdeps layout churn (`unix/common`, `bsd`, `sysv4`, Solaris, SCO, Alpha OSF/1, Hurd/Mach).

### Dependencies
- Strong dependence on generated artifacts and toolchain behavior (Autoconf, assembler variants, linker capabilities, sed/awk portability).
- Tight coupling between generic code and architecture/OS overrides in `sysdeps/...`.
- External code imports are explicit: GNU MP snippets and BIND resolver updates; timezone code/data imported from ADO.

### Integration Role
- Serves as the authoritative historical rationale for why many compatibility shims, feature checks, and odd build rules exist in old glibc trees.
- Useful for tracing provenance of API/macro behavior and file moves when reconciling legacy branches or archaeology in `sysdeps`.
- Explains cross-platform support strategy during formative libc refactors (unification + per-target escape hatches).

### Risks / Caveats
- Not a spec: entries are terse, sometimes humorous, and occasionally typo-prone; implementation truth is in the referenced source revisions.
- High rename/move density can mislead tooling if path history is assumed stable.
- Behavior described may be superseded quickly by nearby entries; single-entry interpretation is risky without chronological context.

### Study Notes
- Read this as thematic waves, not isolated commits:
  - Build/config system normalization.
  - Sysdeps restructuring and port bring-up.
  - Header/API conformance tightening.
  - Numeric/stdio/time correctness fixes.
- For deeper follow-up, pair with nearby files in this order: `Makerules`/`Makeconfig` evolution, `sysdeps/unix/configure`, `stdio/printf_fp.c` + mpn files, `time/__tzset.c`/`tzfile.c`, and `posix/sys/wait.h` history.

