# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.1

Source group: `group-002197-e9c6071f5437`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/ChangeLog.old/ChangeLog.1`

**Purpose**
- Historical engineering log for very early glibc development (1991–1992), covering versions `0.1` through `1.04`.
- Captures why files, APIs, sysdeps ports, and build rules changed, not just what changed.

**Important Symbols / Configuration**
- Repeated build/config knobs: `configure`, `Makefile`, `Makeconfig`, `Makerules`, `Rules`, `sysdep` directory selection, `objdir`/out-of-tree builds.
- Feature/portability macros repeatedly adjusted: `__USE_BSD`, `__USE_GNU`, `__OPTIMIZE__`, `__FAVOR_BSD`, `HAVE_GNU_LD`, `__cplusplus`.
- Syscall/asm interface patterns evolve: `PSEUDO`, `SYSCALL`, `SYSCALL__`, `sysdep.h`, `syscall.h`.
- ABI/header normalization work appears frequently (`gid_t`, `mode_t`, `sigset_t`, `va_list`, `const`, C++ guards, de-ansideclization).

**Dependencies and External Inputs**
- Heavy code intake/sync from BSD/Net2/4.4 and timezone sources (`localtime3`), plus architecture-specific sysdeps trees.
- Toolchain assumptions are explicit: GNU `ld`, `as`, GCC behavior, `ar`/`ranlib` quirks, old make behavior.
- Linux/i386 bring-up and broader UNIX BSD/SysV divergence are central dependency axes.

**Integration Role in Repo**
- Acts as provenance for libc behavior and layout decisions: where functions moved, why stubs exist, why headers/macros look unusual, and how sysdeps routing was shaped.
- Useful index for tracing regressions in stdio, math/ieee754, termios, timezone, malloc, and portability shims.

**Risks / Caveats**
- Entries describe transitional states; many paths/symbol names were renamed later, so direct path lookup may fail.
- Some fixes target obsolete toolchain bugs; blindly applying lessons can reintroduce legacy complexity.
- Behavior notes are terse and occasionally humorous/implicit, so intent may need confirmation in code at that revision.

**Study Notes**
- Read this file as thematic streams, not linearly: `build system`, `sysdeps reorg`, `stdio correctness`, `math/ieee754`, `timezone`, `header/API hygiene`.
- For deeper source research, pair each theme with corresponding directories (`sysdeps/*`, `stdio/*`, `time/*`, `math/*`) and verify final landing points after renames.
- Version markers (`0.4.1`, `0.5`, `0.6`, `1.00`, `1.01`, `1.02`, `1.03`, `1.04`) provide good checkpoints for change clustering.

