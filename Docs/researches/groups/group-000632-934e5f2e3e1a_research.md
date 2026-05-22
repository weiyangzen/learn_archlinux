# Group Research Trace: group-000632-934e5f2e3e1a

## Scope summary
This group covers Bash core runtime internals around process lifecycle and parser construction in `sources/base-system/bash/`: full job control (`jobs.c/.h`), no-job-control fallback (`nojobs.c`), AST construction (`make_cmd.c/.h`), locale and lexer support (`locale.c`, `mksyntax.c`, `list.c`), and interactive mail notifications (`mailcheck.c/.h`).

## Cross-file integration highlights
- `jobs.h` defines the shared contract used by both `jobs.c` and `nojobs.c`; executor/builtins depend on this stable API regardless of backend.
- `jobs.c` is the authoritative interactive orchestration layer (process groups, `SIGCHLD`, terminal ownership, async notifications).
- `nojobs.c` preserves wait/child semantics where job control is off, with many job-list and terminal operations stubbed/no-op.
- `make_cmd.c/.h` forms parser AST nodes consumed by execution/runtime layers, including here-doc ingest and redirect semantics.
- `locale.c` affects lexical behavior at runtime by updating syntax blank/break classes; `mksyntax.c` generates baseline tables at build time.
- `mailcheck.c/.h` is a user-notification subsystem that integrates with shell variable state and command loop timing.

## Per-file research docs written
- `Docs/researches/sources/base-system/bash/jobs.c_research.md`
- `Docs/researches/sources/base-system/bash/jobs.h_research.md`
- `Docs/researches/sources/base-system/bash/list.c_research.md`
- `Docs/researches/sources/base-system/bash/locale.c_research.md`
- `Docs/researches/sources/base-system/bash/mailcheck.c_research.md`
- `Docs/researches/sources/base-system/bash/mailcheck.h_research.md`
- `Docs/researches/sources/base-system/bash/make_cmd.c_research.md`
- `Docs/researches/sources/base-system/bash/make_cmd.h_research.md`
- `Docs/researches/sources/base-system/bash/mksyntax.c_research.md`
- `Docs/researches/sources/base-system/bash/nojobs.c_research.md`
