# Research: sources/base-system/bash/lib/readline/doc/fdl.texi

- Purpose: Canonical GNU Free Documentation License (GFDL 1.3) include file for Texinfo manuals.
- Important symbols/config:
  - License version marker: `Version 1.3, 3 November 2008`.
  - Structured sections via Texinfo `@enumerate` (preamble, copying, modifications, combining docs, termination, relicensing, addendum).
- Dependencies: Included by top-level manuals (e.g., `history.texi`, `rlman.texi`) using `@include fdl.texi`.
- Integration role: Provides the legal appendix text shared by both History and Readline manuals; avoids duplication across manuals.
- Risks:
  - If this file diverges from expected FSF text, downstream licensing clarity can be affected.
  - It is long and normative; accidental edits are high-impact and should be reviewed carefully.
- Study notes: Designed as include-only content (no top-level node/section command), so parent documents control placement and indexing.
