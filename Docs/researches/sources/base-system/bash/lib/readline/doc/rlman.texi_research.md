# Research: sources/base-system/bash/lib/readline/doc/rlman.texi

- Purpose: Top-level GNU Readline manual assembly file.
- Important symbols/config:
  - Sets metadata (`@setfilename readline.info`, title/version includes).
  - Includes user/programmer chapters via `@include rluser.texi` and `@include rltech.texi`.
  - Index behavior: `@synindex vr fn` and explicit concept/function appendices.
  - Includes GFDL appendix via `fdl.texi`.
- Dependencies: `version.texi`, `rluser.texi`, `rltech.texi`, `fdl.texi`, Texinfo toolchain.
- Integration role: Canonical entrypoint for generating all consolidated Readline manual formats.
- Risks:
  - Any node/menu mismatch here breaks cross-manual navigation.
  - Title/version macros must track release versioning to prevent stale published docs.
- Study notes: Acts as orchestration shell; substantive end-user behavior and C API detail live in included chapter files.
