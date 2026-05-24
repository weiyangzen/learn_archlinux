# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.4

Source group: `group-002201-c04e6c581a3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/glibc/ChangeLog.old/ChangeLog.3](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/ChangeLog.old/ChangeLog.3)

- **Purpose:** Historical change record for early 1994 (roughly Jan–Jun) covering glibc `1.07.x` through `1.08.1`, with heavy focus on GNU Hurd/Mach bring-up plus broad libc portability/build-system work.
- **Important symbols/configuration:** Repeated churn around Hurd hooks and process lifecycle (`_hurd_preinit_hook`, `_hurd_fd_subinit`, `_hurd_fork_*_hook`), fd-table redesign (`_hurd_dtable`, `_hurd_dtablesize`, `_hurd_fd_get`), signal path (`HURD_EINTR_RPC`, `struct hurd_sigstate`, trampoline/sigcontext flow), ioctl packing macros (`_IOC*`, `_IOT*`), and resource constants (`resourcebits.h`, `RLIMIT_*` aliases).
- **Dependencies touched:** Tight coupling among `hurd/*`, `sysdeps/mach/hurd/*`, `mach/*`, and generated MIG interfaces; frequent sync with `sysdeps/unix/*` and architecture ports (`i386`, `mips`, `sparc`, `m68k`, `sysv4`, SCO, IRIX).
- **Integration role:** This file is a provenance map for why low-level Hurd libc behavior looks the way it does (fork/signal/stdio/port-rights semantics), and for when build/autoconf/rules conventions changed (dependency files, install rules, cross-compile handling).
- **Risks visible in history:** High refactor density in signal/fork/ioctl code implies regressions are likely around race conditions, interrupted RPC handling, and port right ownership; many “fix typo / swapped args / wrong units” entries indicate fragile APIs and architecture-specific calling-convention traps.
- **Study notes:** Read chronologically in clusters: (1) Hurd signal+fork rewrites, (2) fd-table/resource-limit redesign, (3) build/configure rule changes, (4) per-arch syscall/asm fixes. Track symbol renames/removals since many later bugs are compatibility fallout.

## [sources/base-system/glibc/ChangeLog.old/ChangeLog.4](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/ChangeLog.old/ChangeLog.4)

- **Purpose:** Continuation for mid/late 1994 (Jun–Dec), spanning `1.08.3` to `1.09.3`, documenting stabilization after major Hurd signal/fork work plus large portability and tooling migrations.
- **Important symbols/configuration:** Key interface evolution includes setjmp unification (`__sigsetjmp`, `jmp_buf`/`sigjmp_buf` model), expanded typed Mach usage (`mach_msg_type_number_t`, `natural_t`, `long int` sigcode), Hurd signal machinery (`pending_data`, `_hurdsig_catch_fault`, `_hurd_internal_post_signal` changes), socket/path lookup renames (`pathtrans`→`lookup`, `AF_LOCAL`/`PF_LOCAL` adoption), and autoconf v2 conversion (`configure.in`, `Makefile.in`, `config.make.in`).
- **Dependencies touched:** Strong interaction between Hurd/Mach internals and architecture ports (notably new/expanded Alpha and MIPS paths), plus substantial upstream code imports (BSD 4.4-Lite and BIND resolver split into `resolv/`).
- **Integration role:** Critical for understanding API/ABI transitions in libc internals during this period: signal return paths, ioctl handlers, directory stream layout, resolver/inet tree boundaries, and generated-build pipeline behavior.
- **Risks visible in history:** Repeated fixes in trampoline/sigreturn/thread state handling signal high crash/corruption risk on arch-specific paths; auth protocol and port-right changes imply subtle IPC lifetime bugs; large third-party code imports can silently alter semantics.
- **Study notes:** Prioritize these threads: (1) Aug “major Hurd signal delivery rewrite,” (2) Nov–Dec setjmp redesign and Autoconf v2 migration, (3) resolver split + BSD imports, (4) Alpha/MIPS port maturity fixes. Use version tags (`1.08.x`, `1.09.x`) as checkpoints for behavioral shifts.

