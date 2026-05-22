# Group Research: group-000637-2bf8462381c7

## Scope Summary
This group covers four historical Bash `CWRU` artifacts: one directory README and three patch/hack texts. The materials document optional, non-upstream-ready compatibility and feature experiments across different eras (1994 completion hacks and 2007 Linux audit integration).

## Cross-File Observations
- `README` classifies `mh-folder-comp` and `sh-redir-hack` as "as-is" diffs requiring manual adjustment.
- `audit-patch` is the most comprehensive artifact, spanning configure/build/docs/runtime code paths and introducing Linux-specific audit dependencies.
- `mh-folder-comp` demonstrates old-style direct Readline modification for domain-specific completion.
- `sh-redir-hack` is a narrowly scoped parser grammar tweak behind a compile-time macro.

## Main Risks Across Group
- Version drift: all diffs target old Bash/Readline baselines and are unlikely to apply unchanged.
- Maintainability: hacks mix policy/domain behavior into low-level parser or line-editor internals.
- Portability: especially for `audit-patch`, which assumes Linux audit stack availability.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bash/CWRU/README_research.md`
- `Docs/researches/sources/base-system/bash/CWRU/audit-patch_research.md`
- `Docs/researches/sources/base-system/bash/CWRU/mh-folder-comp_research.md`
- `Docs/researches/sources/base-system/bash/CWRU/sh-redir-hack_research.md`
