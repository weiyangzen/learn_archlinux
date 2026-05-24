# Research: sources/base-system/gawk/extension/ext_custom.h

Source group: `group-002129-c7964f6d5977`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/extension/.gitignore`
- **Purpose:** Ignores libtool build artifacts in the extension subproject.
- **Important symbols/config:** `*.l[oa]`, `.libs`, `libtool`.
- **Dependencies:** Assumes libtool-based build workflow.
- **Integration role:** Keeps generated binary metadata out of version control for clean diffs/releases.
- **Risks:** If build toolchain changes (non-libtool), ignore rules may become stale/incomplete.
- **Study notes:** Matches historical ChangeLog mention about ignoring libtool itself.

### `sources/base-system/gawk/extension/ABOUT-NLS`
- **Purpose:** Points to gettext user documentation for localization.
- **Important symbols/config:** External reference to GNU gettext manual.
- **Dependencies:** NLS/gettext setup in `configure.ac` (`AM_GNU_GETTEXT`, `po/`).
- **Integration role:** Documentation anchor for translators/maintainers.
- **Risks:** Link rot or mismatch with currently used gettext version.
- **Study notes:** Minimal content; rely on `configure.ac` and `po` rules for actual behavior.

### `sources/base-system/gawk/extension/AUTHORS`
- **Purpose:** Historical authorship and maintenance lineage for gawk/extensions.
- **Important symbols/config:** Mentions core maintainers (Rubin, Finlason, Stallman, Trueman, Robbins).
- **Dependencies:** None (metadata/legal attribution).
- **Integration role:** Provenance and credit in distributed source.
- **Risks:** Attribution may be incomplete for newer contributors (see ChangeLogs for many others).
- **Study notes:** Use with ChangeLogs for fuller contributor history.

### `sources/base-system/gawk/extension/COPYING`
- **Purpose:** Full GPLv3 license text for the extension package.
- **Important symbols/config:** GPLv3 terms (distribution, modification, patent clauses, warranty disclaimer).
- **Dependencies:** Referenced by source headers and distribution tooling.
- **Integration role:** Defines legal conditions for build, redistribution, and downstream packaging.
- **Risks:** Compliance risk if packagers omit source, notices, or corresponding license files.
- **Study notes:** Combine with per-file headers (`or later`) for exact licensing posture.

### `sources/base-system/gawk/extension/ChangeLog`
- **Purpose:** Primary maintenance history for modern period (post-5.0 era).
- **Important symbols/config:** Frequent touches to `configure.ac`, `Makefile.am`, `readdir.c`, `rwarray.c`, `ordchr.c`, `time.c`; release markers (`5.4.0`, `5.3.x`, etc.).
- **Dependencies:** Mirrors evolution of API compatibility, portability, MPFR/gettext/toolchain behavior.
- **Integration role:** High-signal map of regression-prone areas and rationale for current build/runtime decisions.
- **Risks:** Manual logs can omit details; some entries mention typo-level changes and major behavior changes side-by-side.
- **Study notes:** Recent hotspots: Windows/MinGW compatibility, Unicode handling (`ordchr`), persistent state (`rwarray`), and `readdir` safety fixes (buffer/stat handling in 2026).

### `sources/base-system/gawk/extension/ChangeLog.0`
- **Purpose:** Earliest historical log segment (up to 2011-era rotation).
- **Important symbols/config:** Start of extension rationalization; early `filefuncs`, `rwarray`, test scaffolding.
- **Dependencies:** Legacy development context before newer autotools/API refinements.
- **Integration role:** Provenance for why old files/features appeared or were renamed/removed later.
- **Risks:** Very old assumptions may conflict with current API and build system.
- **Study notes:** Useful mainly for archaeology when tracing very old code paths or deleted files.

### `sources/base-system/gawk/extension/ChangeLog.1`
- **Purpose:** Mid-era log segment (roughly 2012–2019) bridging early and current history.
- **Important symbols/config:** Major extension growth (`readdir`, `inplace`, `time`, `intdiv`), portability patches, API migration, gettext/autotools integration.
- **Dependencies:** Reflects dependency decisions (MPFR, gettext, libtool behavior, platform headers).
- **Integration role:** Explains many conventions still visible in build files and source structure.
- **Risks:** Contains removals/migrations (e.g., moved extensions to gawkextlib) that can confuse historical grep.
- **Study notes:** Key period for API stabilization and cross-platform hardening.

### `sources/base-system/gawk/extension/INSTALL`
- **Purpose:** Generic GNU install/build instructions.
- **Important symbols/config:** `./configure && make && make install`, `DESTDIR`, `--prefix`, VPATH builds, `make distcheck`.
- **Dependencies:** Autoconf/automake conventions; not extension-specific in most details.
- **Integration role:** Standard packaging/operator guidance.
- **Risks:** Generic guidance may not capture extension-specific caveats (MPFR, host quirks, parent-tree integration).
- **Study notes:** Treat as baseline; use `README`, `configure.ac`, and ChangeLogs for project-specific realities.

### `sources/base-system/gawk/extension/Makefile.am`
- **Purpose:** Canonical automake source for building/installing extension shared modules.
- **Important symbols/config:**
  - `pkgextension_LTLIBRARIES`: installable modules (`filefuncs.la`, `fnmatch.la`, `...`, `time.la`).
  - `noinst_LTLIBRARIES`: `testext.la` (test-only shared module).
  - `MY_MODULE_FLAGS = -module -avoid-version -no-undefined`.
  - Per-module `*_SOURCES`, `*_LIBADD` (notably MPFR and `-lm` for `intdiv`).
  - `SUBDIRS = po`, `dist-hook` removing `po/gawk-extensions.pot`.
- **Dependencies:** libtool, gettext (`LTLIBINTL`), optional MPFR/GMP, autotools macros/variables from `configure`.
- **Integration role:** Central build contract; drives install layout, dist contents, and module linkage semantics.
- **Risks:** Manual custom hooks (`install-data-hook`, `uninstall-so`, `dist-hook`) can drift or break dist/install checks; typo in comment (`Becaues`) is harmless.
- **Study notes:** If editing build behavior, update `Makefile.am` first, then regenerate `Makefile.in`.

### `sources/base-system/gawk/extension/Makefile.in`
- **Purpose:** Generated automake output consumed by end users when building from tarballs.
- **Important symbols/config:** Expanded targets/rules for `LTLIBRARIES`, recursive `po` builds, install/uninstall hooks, dist machinery.
- **Dependencies:** Autoconf substitutions (`@...@`), libtool, generated `config.h`, parent `build-aux`.
- **Integration role:** Operational build script in non-maintainer environments.
- **Risks:** Hand-editing is fragile; must be regenerated from `Makefile.am`/`configure.ac`.
- **Study notes:** Useful for debugging actual command lines and dependency expansion after configure substitution.

### `sources/base-system/gawk/extension/NEWS`
- **Purpose:** Minimal release note marker.
- **Important symbols/config:** “Extensions now build separately.”
- **Dependencies:** Historical transition to separate extension build subsystem.
- **Integration role:** Signals architectural split from core build.
- **Risks:** Extremely sparse; not reliable for current feature/changelog understanding.
- **Study notes:** Use ChangeLogs for substantive release history.

### `sources/base-system/gawk/extension/README`
- **Purpose:** Very short project description for this directory.
- **Important symbols/config:** States this directory contains standard bundled gawk extensions.
- **Dependencies:** None beyond repository context.
- **Integration role:** Orientation metadata in source distribution.
- **Risks:** Outdated wording or incompleteness (no build/runtime detail).
- **Study notes:** Pair with `Makefile.am` and `configure.ac` for actual implementation details.

### `sources/base-system/gawk/extension/README.fts`
- **Purpose:** Design/portability rationale for bundling internal `gawkfts` implementation.
- **Important symbols/config:** Discusses `AC_SYS_LARGEFILE`, incompatibility with system `<fts.h>` under `_FILE_OFFSET_BITS=64`, and symbol renaming (`fts_*` -> `gawk_fts_*`).
- **Dependencies:** `gawkfts.c/h`, `filefuncs`/`readdir` behavior, platform libc/header quirks.
- **Integration role:** Explains non-obvious portability and linker decisions preserved in build/source.
- **Risks:** Narrative dated (2012) but still encodes rationale that can be accidentally undone during cleanup/refactors.
- **Study notes:** Critical context before replacing bundled FTS or touching `fts` namespace wrapping.

### `sources/base-system/gawk/extension/aclocal.m4`
- **Purpose:** Generated macro bundle for autoconf/automake/libtool/gettext + project m4 includes.
- **Important symbols/config:** Automake 1.16.5/autoconf 2.71 expectations; includes `../m4/*.m4` (mpfr, gettext, dirfd, etc.).
- **Dependencies:** Toolchain versions and parent `m4` macro files.
- **Integration role:** Enables `autoreconf`/`configure` generation with project-specific checks.
- **Risks:** Regeneration with mismatched tool versions can introduce noisy or breaking diffs.
- **Study notes:** Do not hand-edit; inspect for macro provenance when configure behavior is surprising.

### `sources/base-system/gawk/extension/configh.in`
- **Purpose:** `autoheader` template for generated `config.h`.
- **Important symbols/config:** Feature probes (`HAVE_*`), NLS flags, MPFR, dirfd mapping, platform extension macros, `_FILE_OFFSET_BITS`, and final inclusion of `ext_custom.h`.
- **Dependencies:** `configure.ac` checks and custom macros (`GAWK_*`, gettext, MPFR).
- **Integration role:** Compile-time portability gate used by all extension C sources.
- **Risks:** Incorrect probe outcomes can cause subtle ABI/runtime issues (notably dirfd, largefile, wchar/uchar, Windows code paths).
- **Study notes:** High-value file for understanding compile-time variability across platforms.

### `sources/base-system/gawk/extension/configure.ac`
- **Purpose:** Source of truth for configure-time detection and build configuration of bundled extensions.
- **Important symbols/config:**
  - `AC_INIT(..., 5.4.0, ...)`, `AC_PREREQ(2.71)`, `AM_INIT_AUTOMAKE([1.16 -Wall -Werror])`.
  - Feature toggles: `--disable-pma`, `--disable-mpfr`.
  - gettext init (`AM_GNU_GETTEXT([external])`, version `0.20.2`).
  - `AC_SYS_LARGEFILE`, `LT_INIT([win32-dll disable-static])`.
  - `pkgextensiondir='${libdir}/gawk'${EXTENSIONDIR}` override.
  - Header/function probes incl. `clock_gettime`, `strptime`, `mbrtoc32`, `c32rtomb`, Windows time API.
- **Dependencies:** Parent-tree macros (`GAWK_*`, `GNUPG_CHECK_MPFR`, `AC_ZOS_USS`), libtool/gettext/mpfr toolchain, `.developing` marker behavior.
- **Integration role:** Determines what gets compiled, linked, and where installed; bridges extension subtree with main gawk build conventions.
- **Risks:** Macro availability from `../m4` is a hard dependency; divergence from main gawk configure logic can cause install-path or ABI mismatches.
- **Study notes:** Most important control-plane file for portability and packaging behavior.

### `sources/base-system/gawk/extension/ext_custom.h`
- **Purpose:** Post-config override hook for platform-specific fixes Autoconf cannot infer.
- **Important symbols/config:** Defines `_DEFAULT_SOURCE` when `_GNU_SOURCE` is set and `_DEFAULT_SOURCE` missing.
- **Dependencies:** Included at end of generated `config.h`.
- **Integration role:** Safety valve for libc feature-test macro correctness (notably modern glibc behavior).
- **Risks:** Overriding feature macros can change exposed libc APIs globally; additions should be conservative and tested.
- **Study notes:** Central place for targeted platform workarounds; referenced explicitly in `configure.ac`/`configh.in`.

