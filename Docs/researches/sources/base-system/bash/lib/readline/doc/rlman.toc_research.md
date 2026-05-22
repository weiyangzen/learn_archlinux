# Research: sources/base-system/bash/lib/readline/doc/rlman.toc

- Purpose: Generated table-of-contents listing for Readline manual.
- Important symbols/config:
  - `@numchapentry`, `@numsecentry`, `@numsubsecentry`, and appendix entries with page numbers.
  - Shows major structure from interactive editing chapters through completer APIs and appendices.
- Dependencies: Produced by TeX pass over `rlman.texi` and included chapters.
- Integration role: ToC rendering source and a compact structure map for the generated manual.
- Risks:
  - Pagination-sensitive generated output; manual edits are not sustainable.
- Study notes: Helpful to validate chapter ordering and section coverage after content reorganization.
