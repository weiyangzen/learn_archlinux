# Group Research Trace: `group-000635-ef6a46fb2bec`

## Scope summary
This group covers Bash core internals for expansion/syntax classification (`subst.h`, `syntax.h`), conditional evaluation (`test.c`, `test.h`), signal/trap orchestration (`trap.c`, `trap.h`), and generic unwind-protect cleanup infrastructure (`unwind_prot.c`, `unwind_prot.h`).

## Cross-file integration highlights
- `syntax.h` character classes and control markers (`CTLESC`, `CTLNUL`) are foundational to expansion behavior surfaced through `subst.h` APIs.
- `test.c` and `test.h` provide condition evaluation primitives used by shell builtins and conditional command execution paths.
- `trap.c`/`trap.h` implement asynchronous signal handling and special trap execution, tightly coupled to parser/executor state management.
- `unwind_prot.c`/`unwind_prot.h` provide generic rollback/cleanup semantics that support safe recovery in longjmp-driven control flows seen throughout Bash.

## Per-file research docs written
- `Docs/researches/sources/base-system/bash/subst.h_research.md`
- `Docs/researches/sources/base-system/bash/syntax.h_research.md`
- `Docs/researches/sources/base-system/bash/test.c_research.md`
- `Docs/researches/sources/base-system/bash/test.h_research.md`
- `Docs/researches/sources/base-system/bash/trap.c_research.md`
- `Docs/researches/sources/base-system/bash/trap.h_research.md`
- `Docs/researches/sources/base-system/bash/unwind_prot.c_research.md`
- `Docs/researches/sources/base-system/bash/unwind_prot.h_research.md`

## Notes
All manifest files were readable text sources; no binary/unreadable provenance-only reports were needed in this group.
