# Group Research: group-000679-b9190bc5fc4e

## Scope Summary
This group covers Bash's bundled `lib/termcap` fallback implementation: build recipe (`Makefile.in`), internal/public headers (`ltcap.h`, `termcap.h`), core capability DB/parser/output logic (`termcap.c`), parameter-expansion engine (`tparam.c`), and version provenance marker (`version.c`).

Key cross-file themes:
- Legacy termcap compatibility surface with shared global state.
- POSIX/file/environment-driven capability lookup (`TERMCAP`, `/etc/termcap`).
- Old-style portability shims for multiple historical platforms.
- Build recipe currently archives only `termcap.o` and `tparam.o`.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bash/lib/termcap/Makefile.in_research.md`
- `Docs/researches/sources/base-system/bash/lib/termcap/ltcap.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/termcap/termcap.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/termcap/termcap.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/termcap/tparam.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/termcap/version.c_research.md`
