# Research: sources/base-system/shadow/man/hu/Makefile.am

Source group: `group-004478-fe26b8532964`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/hu/Makefile.am`

### Purpose
Automake fragment for installing Hungarian (`hu`) man pages in the Shadow package. It defines which translated manpages are built/distributed and where they are installed.

### Important symbols / configuration
- `mandir = @mandir@/hu`
  - Installs these manpages under the Hungarian locale subdirectory of the configured man directory.
- `man_MANS`
  - Explicit list of manpage files to install:
  - `man1/chsh.1`, `gpasswd.1`, `login.1`, `newgrp.1`, `passwd.1`, `sg.1`, `su.1`
  - `man5/passwd.5`
- `if ENABLE_LASTLOG ... man_MANS += man8/lastlog.8`
  - Conditional inclusion based on configure-time feature flag `ENABLE_LASTLOG`.
- `EXTRA_DIST = $(man_MANS)`
  - Ensures listed man files are included in release tarballs, even if not always installed.

### Dependencies
- GNU Automake conditionals and variable expansion.
- Configure substitution for `@mandir@`.
- Build-system definition of `ENABLE_LASTLOG` (likely from `configure.ac`).
- Presence of listed source manpage files in corresponding paths.

### Integration role
This file is part of localized manpage packaging. It contributes Hungarian docs to install/dist targets, and conditionally tracks `lastlog(8)` based on global feature configuration, aligning documentation output with enabled functionality.

### Risks
- If `ENABLE_LASTLOG` is inconsistent with actual binary/manpage availability, install/dist mismatch can occur.
- Hardcoded file list requires manual updates when manpages are added/removed/renamed.
- Locale-specific path (`/hu`) assumes packaging/runtime conventions match this layout.

### Study notes
- Verify where `ENABLE_LASTLOG` is defined and what controls it.
- Compare with other locale `man/*/Makefile.am` files for consistency.
- Check whether `EXTRA_DIST` should include additional locale-specific assets beyond `man_MANS`.

