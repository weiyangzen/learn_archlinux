# Group Research: group-000667-7994db0efff7

## Scope Summary
This group covers the `sources/base-system/bash/lib/intl` formatting and safety support cluster around dynamic printf implementations (`vasnprintf`/`vasnwprintf`), format parsing metadata, compile-time verification helpers, and checked size arithmetic utilities.

## Cross-File Integration Notes
- `vasnprintf.c` is the central engine and consumes parser metadata (`wprintf-parse.h` in wide mode), compile-time checks (`verify.h`), and overflow-safe sizing (`xsize.h`).
- `vasnprintf.h` and `vasnwprintf.h` expose narrow and wide APIs that bind to the same macro-parametrized implementation strategy.
- `xsize.c` exists to realize linkage semantics for inline helpers from `xsize.h`.
- `version.c` contributes an ABI-facing version symbol, not formatting behavior.

## Per-File Reports Written
- `Docs/researches/sources/base-system/bash/lib/intl/vasnprintf.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/vasnprintf.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/vasnwprintf.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/verify.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/version.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/wprintf-parse.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/xsize.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/intl/xsize.h_research.md`
