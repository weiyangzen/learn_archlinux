# Research: sources/base-system/bash/lib/readline/doc/rlman.aux

- Purpose: Generated cross-reference map for top-level Readline manual (`rlman.texi`).
- Important symbols/config:
  - `@xrdef` entries enumerate all chapter/section labels and page mappings across user and programmer manuals.
  - Captures broad structure: command-line editing, init file syntax, bindable commands, API chapters, completion, and appendices.
- Dependencies: Emitted during TeX build from `rlman.texi` including `rluser.texi` and `rltech.texi`.
- Integration role: Resolves internal references and section metadata in subsequent compilation passes.
- Risks:
  - Stale aux data can misdirect cross-reference page targets.
- Study notes: Acts as a compact machine-readable table of manual topology.
