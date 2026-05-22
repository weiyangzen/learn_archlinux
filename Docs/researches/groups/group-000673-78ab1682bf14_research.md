# Group Research Trace: group-000673-78ab1682bf14

## Scope summary
Reviewed 11 GNU Readline source/header files in `sources/base-system/bash/lib/readline` focused on terminal control, core text editing, tilde expansion, undo infrastructure, utility helpers, vi keymaps/mode engine, and allocation wrappers.

## Group-level observations
- Architectural split is clear: low-level terminal capabilities (`terminal.c`), editing primitives (`text.c`), state recovery (`undo.c`), and vi behavior overlay (`vi_mode.c` + `vi_keymap.c`).
- Multibyte and callback support are cross-cutting complexity multipliers, especially in `text.c` and `vi_mode.c`.
- Memory model is intentionally fail-fast (`xmalloc`/`xrealloc`) with simple null-safe free wrapper (`xfree`).
- `tilde.h` exposes `tilde_find_word`, but `tilde.c` has it compiled out (`#if 0`) in this source snapshot.

## Per-file research docs written
- `Docs/researches/sources/base-system/bash/lib/readline/terminal.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/text.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/tilde.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/tilde.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/undo.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/util.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/vi_keymap.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/vi_mode.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/xfree.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/xmalloc.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/xmalloc.h_research.md`
