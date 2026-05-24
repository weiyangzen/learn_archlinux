# Research: sources/base-system/shadow/man/pt_BR/Makefile.am

Source group: `group-004498-6249cf0c3c58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/pt_BR/Makefile.am`

### Purpose
Defines Automake install/distribution rules for Portuguese (Brazil) localized man pages in the `shadow` project.

### Important symbols / configuration
- `mandir = @mandir@/pt_BR`
  - Sets the target man-page install root to the localized subdirectory `pt_BR` under the configured `@mandir@`.
- `man_MANS = ...`
  - Declares the man pages to install:
    - `man1/gpasswd.1`
    - `man8/groupadd.8`
    - `man8/groupdel.8`
    - `man8/groupmod.8`
    - `man5/passwd.5`
    - `man5/shadow.5`
- `EXTRA_DIST = $(man_MANS)`
  - Ensures these files are included in distribution tarballs even if not built/generated.

### Dependencies
- GNU Automake variable conventions (`man_MANS`, `EXTRA_DIST`).
- Autoconf substitution for `@mandir@`.
- Presence of listed localized man files in the source tree.

### Integration role
Part of the repo’s localization/manpage packaging path for `shadow`; it controls both install location and release artifact inclusion for `pt_BR` docs.

### Risks
- Missing listed files will break `make dist` or install steps.
- If `pt_BR` docs are stale relative to upstream English pages, users may get outdated guidance.
- Hardcoded list requires manual maintenance when commands/pages are added or renamed.

### Study notes
- Compare with other locale `Makefile.am` files to detect translation coverage gaps.
- Check whether all core `shadow` command manpages have `pt_BR` equivalents.
- Confirm build system generates/manages this via `autoreconf` chain and not by custom scripts.

