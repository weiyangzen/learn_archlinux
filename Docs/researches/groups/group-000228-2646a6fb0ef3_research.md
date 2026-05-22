# Group Research Trace: `group-000228-2646a6fb0ef3`

## Scope Summary
This group covers the `pkgctl issue` command stack in `devtools`, including command dispatch (`issue.sh`) and all lifecycle subcommands for issue creation, mutation, listing, movement, reopening, closure, commenting, and detailed viewing.

## Architectural Notes
- All modules are Bash scripts sourced at runtime and guarded with include-sentinel variables.
- Shared infrastructure is centralized in `lib/common.sh`, `lib/api/gitlab.sh`, and (for UI) `lib/util/term.sh`.
- User-facing behavior is a mix of API-side writes and terminal rendering (`glow`, `gum`, spinner helpers).
- Several flows include editor-based draft composition and temp/recovery file handling.

## Cross-Cutting Risks
- Toolchain assumptions (`jq`, `glow`, `gum`, `xdg-open`) are strong and not always preflighted.
- Sourced-shell variable hygiene is inconsistent (`msgfile` and others not always local).
- A few suspicious implementation details merit follow-up: undefined `params` in `edit.sh` call path, and `/tmp/notes.json` debug artifact in `view.sh`.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/devtools/src/lib/issue/close.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/issue/comment.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/issue/create.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/issue/edit.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/issue/issue.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/issue/list.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/issue/move.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/issue/reopen.sh_research.md`
- `Docs/researches/sources/arch-packaging/devtools/src/lib/issue/view.sh_research.md`
