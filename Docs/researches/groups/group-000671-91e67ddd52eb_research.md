# Group Research Trace: group-000671-91e67ddd52eb

## Scope Summary
Analyzed 17 GNU Readline/History source files under `sources/base-system/bash/lib/readline`.
The group covers function-name mapping, history core/search/expansion/file persistence, input/event/timeout handling, incremental search, kill ring + paste logic, keymaps, macro execution, multibyte utilities, locale setup, miscellaneous history/editing commands, and parenthesis matching UX.

## Cross-File Integration Highlights
- History stack is split into:
  - core data model (`history.c`)
  - searching (`histsearch.c`)
  - expansion grammar (`histexpand.c`)
  - persistence (`histfile.c`)
  - public/private interfaces (`history.h`, `histlib.h`).
- Readline command execution path depends on:
  - key/function registries (`keymaps.*`, `funmap.c`)
  - input + timeout + signals (`input.c`)
  - macro injection (`macro.c`)
  - editing primitives (`kill.c`, `misc.c`, `isearch.c`, `parens.c`).
- Locale/multibyte behavior gates are centralized in `nls.c` + `mbutil.c` and consumed by search/expansion/input modules.

## Per-File Research Docs
- `Docs/researches/sources/base-system/bash/lib/readline/funmap.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/histexpand.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/histfile.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/histlib.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/history.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/history.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/histsearch.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/input.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/isearch.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/keymaps.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/keymaps.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/kill.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/macro.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/mbutil.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/misc.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/nls.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/readline/parens.c_research.md`
