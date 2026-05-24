# Research: sources/base-system/shadow/man/es/Makefile.am

Source group: `group-004471-f0655723a912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/man/es/Makefile.am`

### Purpose
Defines Automake packaging behavior for Spanish (`es`) manpages in the `shadow` source tree. In its current state, it intentionally installs no Spanish manpages.

### Important symbols / configuration
- `mandir = @mandir@/es`  
  Sets the install man directory to the Spanish locale subdir under configured `@mandir@`.
- `man_MANS =`  
  Empty list, so no manpages are built/installed for this locale.
- Commented legacy list (`login.1`, `newgrp.1`, `passwd.1`, etc.)  
  Documents previously tracked Spanish manpages, explicitly marked outdated.
- `EXTRA_DIST = $(man_MANS)`  
  With `man_MANS` empty, this contributes nothing extra to distribution tarballs.

### Dependencies
- GNU Automake semantics (`man_MANS`, `EXTRA_DIST`, variable substitution like `@mandir@`).
- Top-level configure/build system that defines `@mandir@`.

### Integration role
Acts as a locale-specific leaf Makefile fragment under `man/es`, signaling that Spanish manpage support is disabled/pending maintenance while preserving the directory/build hook structure.

### Risks
- No Spanish documentation gets installed, which may reduce usability for Spanish-speaking users.
- Commented outdated file list can drift further from reality and become misleading.
- If maintainers assume parity across locales, this silent empty configuration may mask doc gaps.

### Study notes
- Compare with other locale `man/*/Makefile.am` files to confirm whether this “empty + outdated note” pattern is common.
- If re-enabling Spanish pages, update content first, then repopulate `man_MANS` and validate install/dist targets.
- Check whether upstream moved translation workflow elsewhere (e.g., po4a or external l10n pipeline) before editing this file.

