# Research: sources/base-system/shadow/man/id/Makefile.am

Source group: `group-004482-493b3ba7b332`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/id/Makefile.am`

### Purpose
Defines Indonesian (`id`) manpage installation metadata for the Shadow project’s build system (Automake). It tells the build where localized manuals should be installed and which files belong to this locale set.

### Important symbols / configuration
- `mandir = @mandir@/id`
  - Overrides install destination to the Indonesian subdirectory under the configured man root.
  - `@mandir@` is an Autoconf substitution, resolved at configure time.
- `man_MANS = ...`
  - Declares manpages to install:
    - `man1/chsh.1`
    - `man1/login.1`
    - `man8/useradd.8`
  - Section split indicates user command docs (`man1`) and admin command docs (`man8`).
- `EXTRA_DIST = $(man_MANS)`
  - Ensures these manpage files are included in release tarballs even if not generated.

### Dependencies
- GNU Autotools chain:
  - Autoconf for `@mandir@` substitution.
  - Automake for `man_MANS` and distribution semantics.
- Expected source tree paths: `man1/` and `man8/` under this directory.

### Integration role
- Part of locale-specific man documentation packaging.
- Integrates with top-level build/install targets so Indonesian manuals are installed alongside other locales.
- Contributes to release reproducibility via `EXTRA_DIST`.

### Risks
- If listed files are missing or renamed, `make dist`/install can fail.
- Partial locale coverage (only three pages) may leave documentation gaps for Indonesian users.
- Incorrect `mandir` resolution could place pages in unexpected path on nonstandard prefix/configure setups.

### Study notes
- This file is declarative and minimal; behavior is mostly inherited from Automake conventions.
- Useful follow-up is comparing sibling locale `Makefile.am` files to see coverage consistency and whether this locale intentionally ships only these pages.

