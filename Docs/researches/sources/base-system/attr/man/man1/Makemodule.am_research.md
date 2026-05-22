# Research: sources/base-system/attr/man/man1/Makemodule.am

## Purpose
Automake fragment that registers attr-related manpages for distribution packaging. It ensures the three CLI manual pages are included in `dist` tarballs.

## Important Symbols / Config
- `dist_man_MANS += ...`: appends manual-page paths to Automake's distributed manpage list.
- Listed pages:
  - `man/man1/attr.1`
  - `man/man1/getfattr.1`
  - `man/man1/setfattr.1`

## Dependencies
- GNU Automake variable conventions (`dist_man_MANS`).
- Presence of listed files under `man/man1/` during build/dist steps.

## Integration Role
Connects documentation artifacts into the build/release pipeline for the `attr` package. Without this, generated source distributions may omit user-facing command docs.

## Risks
- If file paths drift (rename/move), packaging can silently miss manpages unless dist checks fail.
- Minimal file; breakage risk is mainly maintenance drift rather than logic bugs.

## Study Notes
- This file is a packaging manifest, not runtime code.
- Changes here should be coordinated with manpage path changes and release QA that validates installed docs.
