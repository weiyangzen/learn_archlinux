# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.20

Source group: `group-002200-c5d1b1b7c9b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/glibc/ChangeLog.old/ChangeLog.20](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/ChangeLog.old/ChangeLog.20)

**Purpose**
- Historical change ledger for glibc development leading into 2.31 (roughly 2019-10 to 2020-02).
- Maps commit IDs to touched files/functions, bug IDs, and release/admin updates (`NEWS`, version bumps, translations).

**Important Symbols / Configuration Themes**
- Time64 and clock migration: `__clock_gettime64`, `__clock_getres64`, `__clock_nanosleep_time64`, `__timer_*64`, `__utimensat64`, `__futimens64`, `__ppoll64`.
- vDSO/rtld integration: `HAVE_CLOCK_GETTIME64_VSYSCALL`, `HAVE_CLOCK_GETRES64_VSYSCALL`, move of vDSO setup into rtld, `dl-vdso-setup.*`.
- Dynamic loader behavior: extensive `dlopen`/`dlclose`/`NODELETE`/IFUNC/audit fixes (`link_map`, `link_map_nodelete`, `link_map_audit_state`), many new ELF tests.
- NPTL internal layout refactors: `struct_mutex.h`, `struct_rwlock.h`, `pthread-offsets.h` cleanup, symbol moves between `libpthread` and `libc`.
- Arch-specific tuning: AArch64 Kunpeng ifuncs, PowerPC cache-line/rtld globals, S390 math and fenv updates, Sparc atomic/v7 removal, MIPS syscall clobber handling.
- Long double compat expansion: major `ldbl-128ibm-compat` symbol/test growth.

**Dependencies**
- Strong Linux-kernel coupling (5.1/5.3/5.4 feature constants, syscall tables, y2038 behavior).
- Toolchain sensitivity (GCC version guards, CET assumptions, Clang feature checks).
- Gnulib synchronization impacts regex/time/intprops behavior.
- Translation/localedata pipeline depends on gettext tooling (`msgmerge`, `msgattrib`).

**Integration Role**
- Serves as provenance index for cross-subsystem changes: libc ABI/versioning, loader semantics, syscall surface, and test coverage.
- Useful pivot for regression triage via commit hash + BZ ID + touched function list.

**Risks / Caveats**
- Changelog granularity is uneven; many entries suppress diffs, so behavior changes can be broader than listed.
- High ABI risk areas: symbol moves (`libpthread`↔`libc`), versioned symbols, hidden/compat symbol rewrites.
- Loader and time64 changes are cross-cutting; regressions may appear only on specific arch/kernel/toolchain combinations.

**Study Notes**
- Prioritize deep reads around: time64/vDSO series, `dlopen` failure/NODELETE series, NPTL struct refactors, and `ldbl-128ibm-compat`.
- Track bug IDs called out repeatedly (`BZ #25112`, `#25396`, `#24214`, `#25097`, etc.) to reconstruct intent/tests quickly.
- Use this file as an entry map, then inspect referenced commits for exact semantics.

