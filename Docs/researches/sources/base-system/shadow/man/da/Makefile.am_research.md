# Research: sources/base-system/shadow/man/da/Makefile.am

Source group: `group-004469-17653f42bfa8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/da/Makefile.am`

### Purpose
Build-system fragment for Danish (`da`) manpage packaging in the `shadow` source tree. It defines which translated manpages are installed and how they are distributed in source tarballs.

### Important symbols / configuration
- `mandir = @mandir@/da`
  - Installs these manpages under the Danish locale subdirectory.
- `man_MANS = ...`
  - Active translated manpages currently enabled (comment says threshold is >50% translated).
  - Includes:
    - `man1/chfn.1`
    - `man8/groupdel.8`
    - `man5/gshadow.5`
    - `man1/newgrp.1`
    - `man8/nologin.8`
    - `man1/sg.1`
    - `man8/vigr.8`
    - `man8/vipw.8`
- `man_nopam =`
  - Placeholder list for manpages only relevant when PAM is not used; currently empty.
- Conditional blocks:
  - `if !USE_PAM` adds `$(man_nopam)` to `man_MANS` for non-PAM builds.
  - `if USE_PAM` still adds `$(man_nopam)` to `EXTRA_DIST`, ensuring distribution completeness if needed.
- `EXTRA_DIST = $(man_MANS)` (+ conditional additions)
  - Ensures listed manpage files are included in distribution artifacts.
- `include ../generate_translations.mak`
  - Pulls shared translation-generation logic from parent man directory.

### Dependencies
- Autotools/Automake variable expansion and conditionals (`@mandir@`, `if USE_PAM`).
- Build-time `USE_PAM` configure condition.
- Shared include file: `../generate_translations.mak`.
- Presence of referenced `man*/*.?` files in this locale tree.

### Integration role
This file is the locale-specific hook connecting Danish manpage sources into the global `shadow` manpage build/distribution pipeline, while respecting PAM feature toggles.

### Risks / maintenance concerns
- `man_nopam` is empty: conditionals are currently no-ops for installed content; future additions must be kept consistent across `man_MANS` and `EXTRA_DIST`.
- Commented translation-threshold policy is manual and can drift from actual translation completeness.
- Missing/renamed manpage files would break build/dist steps.

### Study notes
- Compare with sibling locale `Makefile.am` files to see how partially translated pages are gated.
- Inspect `generate_translations.mak` to understand generated targets/rules and whether translation status checks are automated or purely curated.

