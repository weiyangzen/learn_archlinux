# Group Research: group-000677-d81f6c80e4d4

## Scope summary
Worker slot 13 reviewed 47 manifest files under `sources/base-system/bash/lib/sh`, all text C/make sources. This subset is the Bash portability/runtime helper library layer (`libsh.a` wiring plus compatibility shims for libc/syscall gaps, path/time/network/tty/string/multibyte utilities).

## Cross-file integration highlights
- `Makefile.in` is the build contract that ties all helper modules into `libsh.a`, including generated-header dependencies and template-instantiated objects.
- Formatting stack centers around `fmtulong.c` + generated variants and a large `snprintf.c` fallback engine.
- Path stack splits lexical canonicalization (`pathcanon.c`) from physical symlink resolution (`pathphys.c`), with `makepath.c` composition glue.
- Access and environment behavior are shell-aware wrappers (`eaccess.c`, optional `getenv.c`) coupled to Bash global user/variable state.
- Multibyte safety is shared by `shmbchar.c`, `mbs*` comparators, and quote/case modules.
- Network pseudo-device support relies on `netopen.c`/`netconn.c` and conditional resolver backends.

## Risks/themes across the group
- Heavy compile-time branching means behavior differs substantially by platform macros.
- Several fallback modules rely on legacy libc internals or approximated semantics (`fpurge.c`, `rename.c`, `mktime.c`, `snprintf.c`), requiring targeted regression tests.
- Many helpers use static internal buffers/state (non-reentrant/thread-sensitive by design).

## Per-file research docs written
- `Docs/researches/sources/base-system/bash/lib/sh/Makefile.in_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/anonfile.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/casemod.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/clktck.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/clock.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/compat.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/dprintf.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/eaccess.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/fmtullong.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/fmtulong.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/fmtumax.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/fnxform.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/fpurge.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/getcwd.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/getenv.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/gettimeofday.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/inet_aton.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/input_avail.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/itos.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/mailstat.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/makepath.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/mbscasecmp.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/mbschr.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/mbscmp.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/mbsncmp.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/memset.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/mktime.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/netconn.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/netopen.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/oslib.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/pathcanon.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/pathphys.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/random.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/reallocarray.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/rename.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/setlinebuf.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/shmatch.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/shmbchar.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/shquote.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/shtty.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/snprintf.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/spell.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/strcasecmp.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/strcasestr.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/strchrnul.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/strdup.c_research.md`
- `Docs/researches/sources/base-system/bash/lib/sh/strerror.c_research.md`
