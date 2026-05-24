# Research: sources/base-system/shadow/man/ko/Makefile.am

Source group: `group-004491-4fe2565181ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/ko/Makefile.am`

### Purpose
Defines which Korean (`ko`) man pages are installed/distributed for the `shadow` project and where they are installed.

### Important symbols / configuration
- `mandir = @mandir@/ko`
  - Installs this locale’s manuals under the configured man root plus `/ko`.
  - `@mandir@` is an Autoconf-substituted variable.
- `man_MANS = ...`
  - Explicit list of man page files to install:
    - `man1/chfn.1`, `man1/chsh.1`, `man1/login.1`, `man1/su.1`
    - `man5/passwd.5`
    - `man8/vigr.8`, `man8/vipw.8`
- Commented note:
  - `# newgrp.1 must be updated` and `# newgrp.1` is commented out, indicating intentional exclusion pending translation/update.
- `EXTRA_DIST = $(man_MANS)`
  - Ensures listed man files are included in distribution tarballs, even if not built/generated.

### Dependencies
- GNU Autotools/Automake conventions (`Makefile.am`, `man_MANS`, `EXTRA_DIST`).
- Autoconf substitution for `@mandir@`.
- Presence of listed man source files in repo paths.

### Integration role
- Locale-specific build metadata within `shadow/man/ko`.
- Feeds install and packaging steps so Korean man pages are shipped and installed in standard man hierarchy.

### Risks / maintenance concerns
- Drift risk: `newgrp.1` is explicitly outdated and excluded.
- Manual list maintenance: adding/removing man pages requires synchronized edits here.
- If file paths change, packaging/install can silently miss locale docs.

### Study notes
- Compare with other locale `Makefile.am` files to detect missing Korean coverage.
- Verify whether `newgrp.1` now exists/was updated elsewhere before re-enabling.
- Check install output path expectations (`.../share/man/ko/...`) in the project’s configure/install flow.

