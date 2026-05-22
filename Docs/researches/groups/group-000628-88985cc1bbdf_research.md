# Group Research Trace: group-000628-88985cc1bbdf

## Scope summary
This group covers Bash interactive/editing and completion internals (`bashline*`, brace completion/expansion), plus foundational command AST and configuration headers (`command.h`, `builtins.h`, `config*.h`, `bashtypes.h`).

Key architectural theme:
- Runtime behavior is heavily driven by compile-time feature macros from `config.h`/`config-top.h`/`config-bot.h`.
- `bashline.c` is a high-coupling integration layer bridging Readline, parser state, completion, and signal/trap handling.
- `braces.c`/`bracecomp.c` form related but distinct stages: generation of brace syntax during completion versus evaluation of brace expansions during word expansion.

## Per-file research docs written
1. `Docs/researches/sources/base-system/bash/bashline.c_research.md`
2. `Docs/researches/sources/base-system/bash/bashline.h_research.md`
3. `Docs/researches/sources/base-system/bash/bashtypes.h_research.md`
4. `Docs/researches/sources/base-system/bash/bracecomp.c_research.md`
5. `Docs/researches/sources/base-system/bash/braces.c_research.md`
6. `Docs/researches/sources/base-system/bash/buildconf.h.in_research.md`
7. `Docs/researches/sources/base-system/bash/builtins.h_research.md`
8. `Docs/researches/sources/base-system/bash/command.h_research.md`
9. `Docs/researches/sources/base-system/bash/config-bot.h_research.md`
10. `Docs/researches/sources/base-system/bash/config-top.h_research.md`
11. `Docs/researches/sources/base-system/bash/config.h.in_research.md`

## Notes on manifest handling
- All manifest files were readable text files; no binary/unreadable metadata-only reports were required.
- Output path shape preserves full source tree context under `Docs/researches/sources/base-system/bash/`.
