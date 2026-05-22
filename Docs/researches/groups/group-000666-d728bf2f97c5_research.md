# Group Research: group-000666-d728bf2f97c5

## Scope Summary
This group covers `sources/base-system/bash/lib/intl` internals centered on:
- Plural-expression parsing (`plural.y` + generated `plural.c/.h`).
- Portable positional `printf` decomposition/parsing/format wrappers.
- Relocatable install path rewriting.
- Locale and thread-safety wrappers (`setlocale*`, lock/thread helpers).
- Fallback red-black-tree search implementation (`tsearch*`).
- Build helper sed templates (`ref-add.sin`, `ref-del.sin`).

The files are integration-critical gettext/libintl portability infrastructure with extensive platform-conditioned behavior.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bash/lib/intl/plural.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/plural.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/plural.y_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/printf-args.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/printf-args.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/printf-parse.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/printf-parse.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/printf.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/ref-add.sin_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/ref-del.sin_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/relocatable.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/relocatable.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/setlocale-lock.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/setlocale.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/setlocale_null.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/setlocale_null.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/textdomain.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/thread-optim.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/threadlib.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/tsearch.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/tsearch.h_research.md`
