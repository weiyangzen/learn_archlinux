# Research: sources/base-system/shadow/man/sv/Makefile.am

Source group: `group-004503-13fb39736d22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/sv/Makefile.am`

### Purpose
Automake fragment for installing Swedish (`sv`) Shadow man pages under `@mandir@/sv`, with conditional inclusion based on build features (PAM, lastlog) and translation completeness policy.

### Important symbols / configuration
- `mandir = @mandir@/sv`
  - Sets install target to localized Swedish man directory.
- `man_MANS = ...`
  - Core list of Swedish man pages shipped by default (comment notes pages are enabled when translation is >50% complete).
- `if ENABLE_LASTLOG ...`
  - Adds `man8/lastlog.8` only when `lastlog` support is enabled.
- `man_nopam = ...`
  - PAM-independent man pages (`limits.5`, `porttime.5`).
- `if !USE_PAM ...`
  - Installs `man_nopam` only in non-PAM builds.
- `EXTRA_DIST = $(man_MANS)` plus conditional append
  - Ensures relevant man sources are included in distribution tarballs; when `USE_PAM` is true, still distributes `man_nopam` even if not installed.
- `include ../generate_translations.mak`
  - Pulls shared translation-generation rules from parent man tree.

### Dependencies
- Autotools conditionals/macros: `ENABLE_LASTLOG`, `USE_PAM`, `@mandir@`.
- Relative include file: `../generate_translations.mak`.
- Referenced manpage source files under `man1/`, `man3/`, `man5/`, `man8/`.

### Integration role
This file is the Swedish locale packaging/install policy layer in Shadow’s manpage build system, aligning installed docs with feature flags while keeping broader translated content available in source distributions.

### Risks
- Drift risk: `EXTRA_DIST` tracks `man_MANS` dynamically; conditional logic must remain consistent or files may be omitted from dist/install unexpectedly.
- Feature-flag mismatch: incorrect `USE_PAM`/`ENABLE_LASTLOG` evaluation can cause missing or inappropriate localized docs.
- Translation coverage policy is comment-only; enforcement is manual/process-based.

### Study notes
- Compare with other locale `man/*/Makefile.am` files to confirm consistent conditional patterns.
- Inspect `generate_translations.mak` to understand how translation artifacts are generated/validated.
- Verify how top-level `configure.ac` defines `USE_PAM` and `ENABLE_LASTLOG` to map doc behavior to binary feature set.

