# Group Research: group-000668-945f2c9ba069

## Scope Summary
This group covers Bash's legacy/custom allocator subsystem under `sources/base-system/bash/lib/malloc`, including:
- Build wiring (`Makefile.in`, `stub.c`)
- Core allocator implementation (`malloc.c`, `imalloc.h`, `getpagesize.h`, `sbrk.c`)
- Debug and observability layers (`mstats.h`, `stats.c`, `trace.c`, `table.c/.h`, `watch.c/.h`, `shmalloc.h`)
- Platform alloca fallbacks (`alloca.c`, `i386-alloca.s`, `x386-alloca.s`)
- Auxiliary tooling (`xleaktrace`, `xmalloc.c`)

Key architectural pattern: bucketed free-lists with guard-byte corruption checks, optional mmap for large blocks, and optional tracing/registration/watchpoint instrumentation toggled by compile-time flags.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/bash/lib/malloc/Makefile.in_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/alloca.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/getpagesize.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/i386-alloca.s_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/imalloc.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/malloc.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/mstats.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/sbrk.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/shmalloc.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/stats.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/stub.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/table.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/table.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/trace.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/watch.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/watch.h_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/x386-alloca.s_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/xleaktrace_research.md`
- `Docs/researches/sources/base-system/bash/lib/malloc/xmalloc.c_research.md`
