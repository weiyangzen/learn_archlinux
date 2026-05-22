# Group Research Trace: group-000640-52f3608d9fe5

- Worker slot: `43`
- Scope: Bash builtin implementation/generator sources under `sources/base-system/bash/builtins`.
- Outcome: Completed per-file research docs for all 20 manifest entries, each focused on purpose, key symbols/config, dependencies, integration role, risks, and study notes.

## Group summary
This group covers a dense cross-section of Bash internals:
- Runtime builtins for history/job control/input/formatting (`fc`, `history`, `jobs`, `read`, `printf`, etc.).
- Shared option parsing substrate (`getopt.c/.h`, `getopts.def`).
- Directory stack/job/signal control glue (`pushd`, `fg/bg`, `kill`).
- Build-time metadata compilers and documentation emitters (`mkbuiltins.c`, `gen-helpfiles.c`, `reserved.def`, `psize` helpers).

Common architectural pattern: `.def` files combine user-facing docs and C implementation stubs, then `mkbuiltins` extracts/assembles builtin registries and help assets. Runtime reliability depends heavily on global shell state coordination, signal safety, and strict cleanup paths.

## Per-file docs written
- `Docs/researches/sources/base-system/bash/builtins/fc.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/fg_bg.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/gen-helpfiles.c_research.md`
- `Docs/researches/sources/base-system/bash/builtins/getopt.c_research.md`
- `Docs/researches/sources/base-system/bash/builtins/getopt.h_research.md`
- `Docs/researches/sources/base-system/bash/builtins/getopts.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/hash.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/help.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/history.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/jobs.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/kill.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/let.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/mapfile.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/mkbuiltins.c_research.md`
- `Docs/researches/sources/base-system/bash/builtins/printf.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/psize.c_research.md`
- `Docs/researches/sources/base-system/bash/builtins/psize.sh_research.md`
- `Docs/researches/sources/base-system/bash/builtins/pushd.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/read.def_research.md`
- `Docs/researches/sources/base-system/bash/builtins/reserved.def_research.md`
