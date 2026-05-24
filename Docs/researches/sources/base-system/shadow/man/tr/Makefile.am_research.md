# Research: sources/base-system/shadow/man/tr/Makefile.am

Source group: `group-004504-12677e544a2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/man/tr/Makefile.am`

**Purpose**
- Automake manifest for installing Turkish (`tr`) man pages in the Shadow project.
- Defines which translated manual pages are shipped and where they are installed.

**Important symbols / configuration**
- `mandir = @mandir@/tr`
  - Installs docs under the configured man root plus Turkish locale subdir (e.g., `${mandir}/tr`).
  - `@mandir@` is a configure-time substitution.
- `man_MANS = ...`
  - Canonical list of man pages to install (`man1`, `man5`, `man8` sections), including `login`, `passwd`, `su`, `useradd/usermod/userdel`, `groupadd/groupmod/groupdel`, etc.
- `EXTRA_DIST = $(man_MANS)`
  - Ensures these files are included in release tarballs even if not generated.

**Dependencies**
- GNU Autotools/Automake variable conventions (`man_MANS`, `EXTRA_DIST`, substituted `@mandir@`).
- Requires listed man page files to exist at the specified relative paths.

**Integration role**
- Participates in documentation packaging/install flow for localized manuals.
- Connects Turkish man content into the global build/distribution pipeline used by Shadow’s manpage subtree.

**Risks**
- Missing/renamed files in `man_MANS` will break `make dist` or install steps.
- Hardcoded list can drift from upstream manpage additions/removals, causing incomplete locale coverage.
- Locale path assumption (`/tr`) must align with project/localization conventions.

**Study notes**
- Compare with sibling locale `Makefile.am` files to detect translation coverage gaps.
- Verify whether all core Shadow commands have Turkish pages or only a subset by design.
- Check generated `Makefile.in`/install targets to confirm final install path behavior across distros.

