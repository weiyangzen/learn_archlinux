# Group Research: group-000634-6d830ed2bf06

## Scope summary
This group covers Bash core subsystems in `sources/base-system/bash` focused on:
- Programmable completion (`pcomplete.*`, `pcomplib.c`)
- Command pretty-printing and xtrace formatting (`print_cmd.c`)
- Signal and interrupt orchestration (`quit.h`, `sig.*`, `siglist.*`)
- Redirection execution and fd lifecycle management (`redir.*`)
- Shell process bootstrap/runtime wiring (`shell.*`)
- Shared string utilities (`stringlib.c`)

## Cross-file integration notes
- Completion flow spans spec storage (`pcomplib.c`) + runtime generation (`pcomplete.c`) with APIs/types from `pcomplete.h`.
- Redirection (`redir.c`) and signal handling (`sig.c`/`quit.h`) are tightly coupled through safe-point interruption macros and unwind control.
- Shell startup/control (`shell.c` + `shell.h`) orchestrates initialization order of traps, signals, job control, options, startup files, and reader loop.
- Pretty-printer/xtrace (`print_cmd.c`) depends on command/redirection AST semantics and is used for diagnostics/introspection.

## Per-file docs written
- `Docs/researches/sources/base-system/bash/pcomplete.c_research.md`
- `Docs/researches/sources/base-system/bash/pcomplete.h_research.md`
- `Docs/researches/sources/base-system/bash/pcomplib.c_research.md`
- `Docs/researches/sources/base-system/bash/print_cmd.c_research.md`
- `Docs/researches/sources/base-system/bash/quit.h_research.md`
- `Docs/researches/sources/base-system/bash/redir.c_research.md`
- `Docs/researches/sources/base-system/bash/redir.h_research.md`
- `Docs/researches/sources/base-system/bash/shell.c_research.md`
- `Docs/researches/sources/base-system/bash/shell.h_research.md`
- `Docs/researches/sources/base-system/bash/sig.c_research.md`
- `Docs/researches/sources/base-system/bash/sig.h_research.md`
- `Docs/researches/sources/base-system/bash/siglist.c_research.md`
- `Docs/researches/sources/base-system/bash/siglist.h_research.md`
- `Docs/researches/sources/base-system/bash/stringlib.c_research.md`
