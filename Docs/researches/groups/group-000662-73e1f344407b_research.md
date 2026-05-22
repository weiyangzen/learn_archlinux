# Group Research Trace: group-000662-73e1f344407b

## Scope summary
This group covers Bash’s internal glob/match subsystem under `sources/base-system/bash/lib/glob/`, including build wiring (`Makefile.in`), top-level pathname expansion (`glob.c`), matcher engine templates (`glob_loop.c`, `gm_loop.c`, `sm_loop.c`), concrete matcher construction (`smatch.c`, `strmatch.*`), collation symbol data (`collsyms.h`), and multibyte conversion helpers (`xmbsrtowcs.c`).

## Cross-file integration notes
- `glob.c` orchestrates filesystem traversal and delegates token matching to `strmatch`.
- `strmatch.c` is a wrapper; core semantics live in `smatch.c` + included `sm_loop.c` template.
- `gmisc.c` + `gm_loop.c` provide extglob/pattern-shape helpers used by glob orchestration.
- `collsyms.h` is a macro-parameterized data template consumed by matcher code for POSIX bracket symbol parsing.
- `xmbsrtowcs.c` underpins multibyte conversion and fallback behaviors that influence matching correctness.

## Per-file research docs written
- `Docs/researches/sources/base-system/bash/lib/glob/Makefile.in_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/collsyms.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/glob.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/glob.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/glob_loop.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/gm_loop.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/gmisc.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/sm_loop.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/smatch.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/strmatch.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/strmatch.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/glob/xmbsrtowcs.c_research.md`
