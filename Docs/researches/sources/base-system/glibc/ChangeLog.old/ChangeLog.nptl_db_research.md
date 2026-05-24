# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.nptl_db

Source group: `group-002202-8f0e23c2941a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/ChangeLog.old/ChangeLog.9`

- **Purpose:** Historical commit log for core glibc development (mostly 1998-09 to 1999-02), covering pre-2.1 stabilization and heavy subsystem churn.
- **Important symbols/configuration:** Frequent references to `version.h (VERSION/RELEASE)`, dynamic loader internals (`_dl_*`, `RTLD_*`, `l_scope`, `l_global`), NPTL/NSCD/NSS paths, `INLINE_SYSCALL`, `__USE_*` feature macros, and architecture sysdeps (i386/alpha/sparc/arm/mips/powerpc/m68k/hurd).
- **Dependencies:** Tight coupling to Linux kernel headers/syscalls, binutils/gcc behavior, architecture ABI details, locale/iconv data tables, and build scripts (`Makerules`, `Makeconfig`, `configure.in`, `scripts/*.awk`).
- **Integration role:** Source-of-truth audit trail for why ABI exports, loader behavior, syscall wrappers, and portability shims look the way they do in later glibc trees.
- **Risks:** Extremely broad scope and pre-git style entries make regression root-cause tracing noisy; some entries are typo/cleanup-only and can over-signal importance; behavior may have been superseded later.
- **Study notes:** Prioritize themes instead of line-by-line reading: (1) rtld thread-safety/scope rewrites, (2) NSCD rewrite, (3) syscall wrapper unification, (4) feature-macro/header hygiene, (5) arch-specific ABI fixes.

## FILE: `sources/base-system/glibc/ChangeLog.old/ChangeLog.libidn`

- **Purpose:** Change history for the `libidn` add-on inside glibc (`libcidn`), from initial import to maintenance and eventual minimal churn.
- **Important symbols/configuration:** `idna_to_ascii_4z`, `idna_to_unicode_4z4z`, `idna_to_unicode_lzlz`, `stringprep*`, `punycode*`, `iconvme*`, `LIBCIDN_SO`, `shlib-versions`, and add-on configure gating when shared libs are disabled.
- **Dependencies:** Imported libidn sources, iconv conversion helpers, dynamic loading (`idn-stub.c`), glibc add-on build system (`configure.in/ac`, `Makefile`, `Versions`).
- **Integration role:** Documents how glibc exposed IDNA/stringprep functionality via a separately versioned shared object and stub loader logic.
- **Risks:** Add-on-specific assumptions (shared-only behavior, stub loading path) can mislead if read against modern in-tree/non-add-on layouts; many entries are copyright/build housekeeping.
- **Study notes:** Focus on 2004 import + ABI wiring, 2005 memory-safety fixes in conversion paths, and 2012+ build/disable logic changes.

## FILE: `sources/base-system/glibc/ChangeLog.old/ChangeLog.nptl_db`

- **Purpose:** Pre-2014 history for `nptl_db/` (the `libthread_db` debugger interface used by tools like gdb to inspect NPTL threads).
- **Important symbols/configuration:** `td_*` API family (`td_ta_*`, `td_thr_*`), `thread_dbP.h`, generated symbol metadata (`db-symbols.awk`, `db-symbols.h`, `db_info.c`, `structs.def`), TLS handling (`td_thr_tlsbase`, `td_thr_tls_get_addr`, `TLS_DTV_AT_TP`).
- **Dependencies:** Proc service interface (`proc_service.h`, `ps_*` callbacks), inferior symbol lookup/read-write, NPTL internal struct layouts, ELF symbol extraction (`readelf`).
- **Integration role:** Captures compatibility contract between debugger-side thread introspection and glibc’s internal pthread/TLS representations.
- **Risks:** High fragility: debugger ABI depends on exact internal offsets/symbol names; architecture/TLS model differences can silently break mappings; locale/tooling assumptions in symbol extraction were a real issue.
- **Study notes:** Key milestones are the 2003 large rewrite (struct-driven metadata model), TLS API maturation (`td_thr_tlsbase`), and later robustness fixes for uninitialized or fake main-thread states.

## FILE: `sources/base-system/glibc/ChangeLog.old/ChangeLog.ports`

- **Purpose:** History of the old `ports/` add-on infrastructure and its eventual retirement.
- **Important symbols/configuration:** `README`, `Makefile` dist rules (`dist-port-*`, tarball patterns), `configure.in/ac`/`preconfigure.*`, `libc-abis`, and removal of legacy `sysdeps/*` port trees.
- **Dependencies:** Add-on packaging/release workflow, autotools-generated configure files, external port-maintainer model.
- **Integration role:** Explains organizational/build transition from separate `ports/` add-on management to consolidated in-tree handling, then removal.
- **Risks:** Historical-only file; paths and workflow described are obsolete, so using it as current process documentation is unsafe.
- **Study notes:** Treat this as migration context: 2004 introduction of add-on infra, 2006 packaging refinements, 2011 large legacy-port cleanup, 2014 final removal.

