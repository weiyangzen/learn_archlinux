# Research: sources/base-system/shadow/man/it/Makefile.am

Source group: `group-004485-e06e0d3ac7b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/it/Makefile.am`

### Purpose
Automake manifest for installing Italian (`it`) man pages in the `shadow` package. It controls which translated man pages are installed vs only distributed, with feature-gated inclusion based on PAM/lastlog build options.

### Important symbols / configuration
- `mandir = @mandir@/it`
  - Install target directory for Italian man pages.
- `man_MANS = ...`
  - Core list of man pages to install (sections 1/3/5/8).
- `if ENABLE_LASTLOG ... man_MANS += man8/lastlog.8`
  - Adds `lastlog(8)` only when lastlog support is enabled.
- `man_nopam = ...`
  - Pages relevant to non-PAM auth flow: `limits(5)`, `login.access(5)`, `porttime(5)`.
- `if !USE_PAM ... man_MANS += $(man_nopam)`
  - Installs non-PAM pages only for non-PAM builds.
- `EXTRA_DIST = $(man_MANS) man8/sulogin.8`
  - Ensures all listed man sources plus `sulogin(8)` are shipped in tarballs.
- `if USE_PAM ... EXTRA_DIST += $(man_nopam)`
  - Keeps non-PAM pages in source distribution even when not installed.
- `include ../generate_translations.mak`
  - Pulls shared translation-generation rules/macros.

### Dependencies
- GNU Automake conditionals: `ENABLE_LASTLOG`, `USE_PAM`.
- Autoconf substitution variable: `@mandir@`.
- External include: `../generate_translations.mak`.
- Presence of listed `man*/...` source files in this locale tree.

### Integration role
This file is the Italian locale-specific node in the broader manpage build/install pipeline. It aligns locale docs with the same feature matrix as binaries (PAM vs non-PAM, lastlog enabled/disabled) while still distributing complete translation sources.

### Risks
- Conditional drift: if feature flags change upstream, install/distribution lists can become inconsistent.
- Missing file risk: stale entries in `man_MANS`/`man_nopam` break `make dist` or install targets.
- Translation parity gaps: key pages like `sulogin.8` are distributed but not installed here, likely intentional but easy to misread as omission.

### Study notes
- Compare with sibling locale `Makefile.am` files to confirm consistent conditional patterns.
- Verify how `generate_translations.mak` transforms/validates manpage sources.
- Track whether PAM-conditional docs match current authentication behavior in package configuration.

