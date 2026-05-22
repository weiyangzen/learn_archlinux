# Group Research: group-000639-1664dad7ba9a

Scope summary:
- Group covers Bash builtins build plumbing plus core builtin implementations in option parsing, variable management, eval/source/exec/exit flow, completion, and readline integration.
- The highest integration-risk files in this batch are `common.c`, `declare.def`, `evalstring.c`, `evalfile.c`, and `cd.def` due to global-state coordination and complex control flow.
- Build-time glue (`Makefile.in`) and runtime plugin control (`enable.def`) show how generated `.def` sources and dynamic extensions enter the builtin table.

Per-file research docs written:
- Docs/researches/sources/base-system/bash/builtins/Makefile.in_research.md
- Docs/researches/sources/base-system/bash/builtins/alias.def_research.md
- Docs/researches/sources/base-system/bash/builtins/bashgetopt.c_research.md
- Docs/researches/sources/base-system/bash/builtins/bashgetopt.h_research.md
- Docs/researches/sources/base-system/bash/builtins/bind.def_research.md
- Docs/researches/sources/base-system/bash/builtins/break.def_research.md
- Docs/researches/sources/base-system/bash/builtins/builtin.def_research.md
- Docs/researches/sources/base-system/bash/builtins/caller.def_research.md
- Docs/researches/sources/base-system/bash/builtins/cd.def_research.md
- Docs/researches/sources/base-system/bash/builtins/colon.def_research.md
- Docs/researches/sources/base-system/bash/builtins/command.def_research.md
- Docs/researches/sources/base-system/bash/builtins/common.c_research.md
- Docs/researches/sources/base-system/bash/builtins/common.h_research.md
- Docs/researches/sources/base-system/bash/builtins/complete.def_research.md
- Docs/researches/sources/base-system/bash/builtins/declare.def_research.md
- Docs/researches/sources/base-system/bash/builtins/echo.def_research.md
- Docs/researches/sources/base-system/bash/builtins/enable.def_research.md
- Docs/researches/sources/base-system/bash/builtins/eval.def_research.md
- Docs/researches/sources/base-system/bash/builtins/evalfile.c_research.md
- Docs/researches/sources/base-system/bash/builtins/evalstring.c_research.md
- Docs/researches/sources/base-system/bash/builtins/exec.def_research.md
- Docs/researches/sources/base-system/bash/builtins/exit.def_research.md
