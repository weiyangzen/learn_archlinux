# Research: sources/base-system/bash/lib/readline/doc/history.aux

- Purpose: Generated TeX auxiliary cross-reference map for `history.texi`.
- Important symbols/config:
  - `@xrdef{...}` entries mapping section/node labels to titles, section numbers (`-snt`), and page numbers (`-pg`).
  - Covers chapters from interactive history to programming API and appendices.
- Dependencies: Produced by TeX/Texinfo run on `history.texi`; consumed in subsequent passes to resolve references.
- Integration role: Build artifact used during manual compilation; not source documentation.
- Risks:
  - Stale `*.aux` can create inconsistent page references if committed without regeneration.
  - Manual edits are fragile and should be avoided.
- Study notes: Confirms final manual structure (chapter/section ordering) and approximate pagination of API content.
