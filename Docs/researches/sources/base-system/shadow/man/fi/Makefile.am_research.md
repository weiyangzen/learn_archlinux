# Research: sources/base-system/shadow/man/fi/Makefile.am

Source group: `group-004475-99520d1ab0da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/fi/Makefile.am`

### Purpose
Defines Finnish (`fi`) manpage installation metadata for the `shadow` source tree using Automake.

### Important symbols / configuration
- `mandir = @mandir@/fi`
  - Sets install target directory for this locale to a Finnish subdirectory under configured man root.
- `man_MANS`
  - Lists localized manpages to install:
  - `man1/chfn.1`
  - `man1/chsh.1`
  - `man1/su.1`
- Commented outdated page note:
  - `passwd.1` intentionally excluded due to known staleness (Launchpad bug reference in comment).
- `EXTRA_DIST = $(man_MANS)`
  - Ensures listed manpage sources are included in distribution tarballs.

### Dependencies
- Automake variable semantics (`man_MANS`, `EXTRA_DIST`, `mandir`).
- Autoconf substitution for `@mandir@`.
- Presence of listed files at the specified relative paths.

### Integration role
This file is the locale-specific packaging/install hook for Finnish man documentation in the larger `shadow` build system. It controls what gets installed and what ships in release archives for this locale.

### Risks
- Missing/renamed files in `man1/` will break dist/install steps.
- Locale path policy (`@mandir@/fi`) must match downstream man-db locale lookup expectations.
- Excluding `passwd.1` avoids stale docs but leaves coverage gap for Finnish users.

### Study notes
- This is a minimal, data-only Automake fragment: no build rules, only install/distribution declarations.
- The explicit “outdated” comment documents a deliberate omission and should be preserved unless the translation is refreshed.

