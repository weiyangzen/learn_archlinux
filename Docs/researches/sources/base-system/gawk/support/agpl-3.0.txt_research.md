# Research: sources/base-system/gawk/support/agpl-3.0.txt

Source group: `group-002169-6b80bd51b6c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/gawk/support/ChangeLog`
- **Purpose**: Primary maintenance history for `support/` since gawk 5.0.0+, documenting upstream syncs, portability fixes, performance tweaks, and release cut points.
- **Important symbols/configuration**:
  - Repeated “Sync/Update from GNULIB” across `dfa*`, `regex*`, `localeinfo*`, `cdefs.h`, `intprops*`, `dynarray*`.
  - Optional persistent allocator path (`pma.c/pma.h`, `USE_PERSISTENT_MALLOC`) appears repeatedly with perf and compatibility fixes.
  - Regex-engine evolution: `minrx.cpp` -> `minrx.c`, charset integration, `char32_t`/`uchar.h` migration, MinGW-specific guards.
- **Dependencies**:
  - Strong external dependency on GNULIB/GLIBC regex and dfa code.
  - Upstream minrx/charset updates from Mike Haertel.
  - Platform/compiler-driven behavior: GCC/Clang/PCC, MinGW, z/OS, OpenVMS, macOS variants.
- **Integration role**: Operational trace for why support-layer files diverge/re-sync with upstreams; useful for blame, patch replay, and regression triage.
- **Risks**:
  - High churn in imported files increases merge drift/regression risk.
  - Frequent portability branches suggest fragile cross-platform assumptions.
  - Perf/workaround toggles (e.g., PMA assertions, malloc(0) behavior) can hide latent allocator bugs.
- **Study notes**:
  - Track major transitions: 2024 MinRX introduction, 2025 charset/minrx acceleration, late-2025 `char32_t` migration, 2026 GNULIB refresh cadence.
  - For bug archaeology, start from entries naming exact functions (`parse_bracket_exp`, `re_node_set_alloc`, `integrity_check`, `chr`).

---

### FILE: `sources/base-system/gawk/support/ChangeLog.0`
- **Purpose**: Archived pre-5.0.0 support history (2016–2019), including initial extraction of support files and early GNULIB/regex sync cycles.
- **Important symbols/configuration**:
  - Creation point of `support/` subtree (2016-12-22).
  - Early additions of build/config helpers (`Makefile.am`, `CMakeLists.txt`, `cdefs.h`, `libc-config.h`).
  - Security-relevant fix references (e.g., AddressSanitizer read-overrun in `regexec.c`).
- **Dependencies**:
  - GLIBC/GNULIB regex and dfa backports.
  - Contributor patches for niche platforms (z/OS, DJGPP, OpenVMS).
- **Integration role**: Historical baseline before `ChangeLog` split; useful when investigating long-lived compatibility shims.
- **Risks**:
  - Old compatibility hacks may still shape current headers/macros.
  - Some fixes were reactive and narrowly scoped; future refactors can accidentally drop them.
- **Study notes**:
  - Use this file when current behavior traces to legacy import decisions, especially `regex_internal.h` macro handling and platform undef/redef patterns.

---

### FILE: `sources/base-system/gawk/support/Makefile.am`
- **Purpose**: Automake source for building `support/libsupport.a` (non-installed static library).
- **Important symbols/configuration**:
  - `AM_CFLAGS=@CFLAGS@`, `AM_LDFLAGS=@LDFLAGS@`, `AR=@AR@`.
  - `libsupport_a_SOURCES` defines core support compilation set.
  - Conditional: `if USE_PERSISTENT_MALLOC` adds `pma.c pma.h`.
  - `DEFS = -DGAWK -DHAVE_CONFIG_H -I"$(srcdir)/.."`.
  - `distclean-local` removes `.deps` and `malloc/.deps`.
- **Dependencies**:
  - Autotools toolchain (`automake`, `configure` substitutions).
  - Source layout assumptions (`malloc/` subtree, parent include dir).
- **Integration role**: Canonical build manifest for support components linked into gawk build.
- **Risks**:
  - Comment typo (“doesn’t need it’s own”) is cosmetic; bigger risk is drift between `libsupport_a_SOURCES` and `EXTRA_DIST`.
  - Conditional PMA source inclusion means behavior/perf differs by configure-time feature.
- **Study notes**:
  - Treat this as the source of truth; `Makefile.in` should be regenerated, not hand-edited.

---

### FILE: `sources/base-system/gawk/support/Makefile.in`
- **Purpose**: Generated Automake output consumed during configure/build.
- **Important symbols/configuration**:
  - Carries expanded build graph for `libsupport.a`, dependency include rules, distro packaging (`DISTFILES`), and clean/distclean targets.
  - Encodes `@USE_PERSISTENT_MALLOC_TRUE@` branches into `am__append_1` and optional `pma` object build.
- **Dependencies**:
  - Generated from `Makefile.am` + autotools versions (`automake 1.16.5` in header).
  - Uses configure substitutions (`@CC@`, `@CFLAGS@`, `@DEPDIR@`, etc.).
- **Integration role**: Actual make execution contract in source releases and non-maintainer builds.
- **Risks**:
  - Manual edits are brittle and will be overwritten by regeneration.
  - Tool-version differences can cause noisy diffs and subtle behavior changes.
- **Study notes**:
  - When reviewing build logic, inspect `Makefile.am` first; use `Makefile.in` to confirm generated behavior for a specific release snapshot.

---

### FILE: `sources/base-system/gawk/support/agpl-3.0.txt`
- **Purpose**: Full text of GNU AGPLv3 license.
- **Important symbols/configuration**:
  - Not code; legal artifact. Key AGPL feature is network-interaction source-disclosure obligations (Section 13).
- **Dependencies**:
  - Policy/legal dependency, likely tied to `pma`’s upstream licensing history (not inferable beyond file presence).
- **Integration role**: Ensures redistribution includes required license text for components under AGPL terms.
- **Risks**:
  - License-compliance risk if file is removed, mismatched, or not propagated in distributions.
- **Study notes**:
  - Confirm each source file’s header license aligns with shipped license texts (GPL/LGPL/AGPL mix exists in this subtree).

---

### FILE: `sources/base-system/gawk/support/attribute.h`
- **Purpose**: Minimal compatibility shim to satisfy GNULIB expectations.
- **Important symbols/configuration**:
  - Defines `FALLTHROUGH` as `((void) 0)`.
- **Dependencies**:
  - Included by code paths expecting a `FALLTHROUGH` marker macro.
- **Integration role**: Prevents build breaks where GNULIB-origin code references attribute-style fallthrough markers.
- **Risks**:
  - This definition is semantic no-op; it suppresses some style/annotation intent and may not provide compiler diagnostics that `__attribute__((fallthrough))` would.
- **Study notes**:
  - Check include order/conflicts if another `FALLTHROUGH` macro appears from toolchain headers.

---

### FILE: `sources/base-system/gawk/support/cdefs.h`
- **Purpose**: Imported GLIBC/GNULIB-style compiler/ABI feature macro header used by regex/dfa support code.
- **Important symbols/configuration**:
  - Compiler capability probes: `__glibc_has_attribute`, `__glibc_has_builtin`, `__glibc_has_extension`.
  - Function/attribute macros: `__THROW`, `__NTH`, `__attribute_*`, `__REDIRECT*`, `__fortify_*`.
  - Portability shims: `__BEGIN_DECLS`, `__END_DECLS`, `__restrict*`, `_Static_assert`, `_Noreturn`.
  - Conditional behavior gate: `__GNULIB_CDEFS` disables some glibc-only sections.
- **Dependencies**:
  - Relies on `<features.h>` and (unless gated) glibc internals like `<bits/wordsize.h>`, `<bits/long-double.h>`.
  - Requires numerous compiler predefined macros (GCC/Clang version checks).
- **Integration role**: Foundational compatibility layer for imported support code; centralizes compiler ABI/attribute abstractions.
- **Risks**:
  - Extremely high macro complexity; easy to regress non-glibc or non-GCC/Clang builds.
  - Header conflicts are likely if external code defines overlapping internal names/macros.
  - Fortify/redirection logic can change semantics across toolchain versions.
- **Study notes**:
  - Treat as upstream-managed: prefer sync from GNULIB/GLIBC over local ad hoc edits.
  - For portability bugs, inspect macro expansion under target compiler (`-dM`, preprocessed output) before changing behavior.

