# Research: sources/base-system/shadow/man/fr/Makefile.am

Source group: `group-004477-fa6da407073f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/man/fr/Makefile.am`

**Purpose**
- Defines Automake install/distribution rules for French (`fr`) man pages in the `shadow` package.
- Controls which translated man pages are installed to `@mandir@/fr` based on build-time feature flags.

**Important symbols and configuration**
- `mandir = @mandir@/fr`: install destination (Autoconf-substituted base man dir + French locale).
- `man_MANS`: primary set of man pages to install.
- `ENABLE_LASTLOG`: conditionally adds `man8/lastlog.8`.
- `man_nopam`: docs relevant when PAM is not used (`limits`, `login.access`, `porttime`).
- `!USE_PAM`: appends `$(man_nopam)` to installed pages.
- `man_subids`: pages for subordinate UID/GID mapping (`newuidmap`, `newgidmap`, `subuid`, `subgid`).
- `ENABLE_SUBIDS`: conditionally appends `$(man_subids)` to installed pages.
- `EXTRA_DIST`: ensures files are shipped in source tarball even if not installed in current config.
- `USE_PAM` and `!ENABLE_SUBIDS`: add otherwise-excluded sets to `EXTRA_DIST` to keep release completeness.
- `include ../generate_translations.mak`: hooks shared translation-generation/build logic from parent man tree.

**Dependencies**
- GNU Automake conditionals (`if ... endif`) and variables.
- Autoconf substitution (`@mandir@`).
- Relative include dependency on `../generate_translations.mak`.
- Presence of listed `man1/`, `man3/`, `man5/`, `man8/` files in the source tree.

**Integration role**
- Part of locale-specific documentation packaging.
- Keeps install set aligned with compiled feature set (PAM/subids/lastlog), while keeping full doc set in distributable archives.
- Works as a leaf locale Makefile integrated into higher-level man-page build system via included `.mak`.

**Risks / maintenance concerns**
- Conditional drift: feature flags may change in code/configure scripts without corresponding man page list updates.
- Missing file risk: stale entries in `man_MANS`/`EXTRA_DIST` can break `make dist` or install targets.
- Translation coverage gaps: some pages (e.g., `sulogin.8`) are in `EXTRA_DIST` only, implying not installed from this file’s main list.
- Relative include fragility if directory structure changes.

**Study notes**
- Compare this `fr` file with other locale `Makefile.am` files to detect translation parity differences.
- Trace where `ENABLE_LASTLOG`, `USE_PAM`, and `ENABLE_SUBIDS` are defined (likely `configure.ac` + `AM_CONDITIONAL`).
- Inspect `generate_translations.mak` to understand whether generated outputs can modify/augment listed man pages at build time.

