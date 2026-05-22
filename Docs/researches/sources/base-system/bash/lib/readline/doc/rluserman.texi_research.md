# Research: sources/base-system/bash/lib/readline/doc/rluserman.texi

## Purpose
Top-level Texinfo driver for the GNU Readline User Interface manual. It wraps metadata, title page, directory entry, ToC, includes chapter content and GNU FDL appendix.

## Important Symbols / Config
- Header metadata: `@setfilename rluserman.info`, `@settitle GNU Readline Library`.
- Version inclusion: `@include version.texi` populates `@value{VERSION}`, `@value{UPDATED}`, `@value{EDITION}`.
- Main content include: `@include rluser.texi`.
- License include: `@include fdl.texi` under node `GNU Free Documentation License`.
- Info directory registration: `@direntry` with `* RLuserman: (rluserman).`

## Dependencies
- Requires `texinfo.tex` runtime and local includes (`version.texi`, `rluser.texi`, `fdl.texi`).
- Feeds TeX/Texinfo processors that emit `.aux/.toc/.cp/.fn/.vr` and final info/dvi outputs.

## Integration Role
Acts as the composition root for manual packaging and publication targets (Info/DVI/PDF pipelines).

## Risks
- Mismatched include versions (e.g., stale `version.texi`) can mislabel released docs.
- HTTP URL in top node (`http://www.gnu.org/software/readline/`) may age; non-critical but notable.

## Study Notes
- Separation of concerns is clean: metadata shell here, substantive chapter text in `rluser.texi`.
- Best entry point for understanding doc build boundaries and included components.
