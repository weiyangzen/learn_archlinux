# Research: sources/base-system/shadow/man/zh_CN/Makefile.am

Source group: `group-004509-c42d3695658a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/man/zh_CN/Makefile.am`

### Purpose
Automake manifest for installing Simplified Chinese (`zh_CN`) man pages in the `shadow` project. It defines which localized man pages are installed, and conditionally includes pages based on build options (`PAM`, `lastlog`).

### Important symbols / configuration
- `mandir = @mandir@/zh_CN`
  - Installs this locale’s man pages under the Chinese manpath subtree.
- `man_MANS`
  - Primary install list of localized man pages (`man1`, `man3`, `man5`, `man8`) for account/user/group/shadow tools.
- `if ENABLE_LASTLOG ... man_MANS += man8/lastlog.8`
  - Adds `lastlog(8)` only when lastlog support is enabled.
- `man_nopam`
  - Set of manuals relevant when PAM is not used: `limits(5)`, `login.access(5)`, `porttime(5)`.
- `if !USE_PAM ... man_MANS += $(man_nopam)`
  - Installs non-PAM manuals only in non-PAM builds.
- `EXTRA_DIST`
  - Ensures files are included in distribution tarballs, including conditional extras.
  - Always includes `man8/sulogin.8` in dist, even if not installed from `man_MANS`.
- `include ../generate_translations.mak`
  - Pulls shared translation-generation rules/macros from parent man build logic.

### Dependencies
- GNU Automake conditionals/macros: `ENABLE_LASTLOG`, `USE_PAM`.
- Autoconf substitution variable: `@mandir@`.
- External include file: `../generate_translations.mak`.
- Presence of listed localized man source files in this subtree.

### Integration role
This file is the locale-specific packaging/install bridge between shadow’s build configuration and Chinese documentation output. It keeps install behavior aligned with feature toggles (PAM/lastlog) and ensures distribution completeness via `EXTRA_DIST`.

### Risks / edge cases
- Conditional mismatch risk: if build flags and available translated files diverge, install or dist checks may fail.
- `EXTRA_DIST` vs `man_MANS` asymmetry can hide stale/uninstalled files (e.g., `sulogin.8` shipped but not installed here).
- Translation coverage drift: newly added upstream man pages may be missing from this list and silently omitted for `zh_CN`.

### Study notes
- Compare with other locale `Makefile.am` files to detect missing or inconsistent page sets.
- Trace where `ENABLE_LASTLOG`/`USE_PAM` are defined (likely `configure.ac`) to understand full condition matrix.
- Inspect `generate_translations.mak` to see how translated man pages are generated/validated and whether missing translations are tolerated.

