# Research: sources/base-system/glibc/stdio-common/bits/printf-ldbl.h

Source group: `group-002598-3d9d39d0f293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/stdio-common/bits/printf-ldbl.h`

**Purpose**
- Provides ABI-compatibility glue for `<printf.h>` when glibc is built/used in `-mlong-double-64` compatibility mode.
- Specifically participates in redirecting `printf`-family extension entry points so `long double` handling matches the selected ABI.

**Important symbols / configuration**
- Include guard policy:
  - Fails if included directly unless `_PRINTF_H` is already defined (`#error ... use <printf.h> instead`).
- Key macro use:
  - `__LDBL_REDIR_DECL (printf_size)` declares a redirected form of `printf_size` under long-double compatibility rules.
- Configuration implication:
  - Behavior depends on glibc internal `__LDBL_*` redirection macro setup (platform/toolchain ABI mode sensitive).

**Dependencies**
- Hard dependency on `<printf.h>` inclusion path and its internal macro environment.
- Depends on glibc internal macro definitions for `__LDBL_REDIR_DECL`; this header is not standalone.

**Integration role**
- Tiny but critical ABI bridge in stdio/printf extension plumbing.
- Ensures callers using `printf_size` get symbol-level compatibility across differing `long double` ABIs without source-level changes.

**Risks / gotchas**
- Direct inclusion breaks build by design.
- Misconfigured `long double` ABI redirection macros could cause symbol mismatch or subtle runtime ABI issues.
- Easy to overlook because file is minimal; impact is larger than size suggests (ABI correctness).

**Study notes**
- Next files to inspect for full understanding:
  - `stdio-common/printf.h` (where `_PRINTF_H` and redirection context are established).
  - Definitions of `__LDBL_REDIR_DECL` in glibc headers for target architecture.
  - Related `*-ldbl*.h` headers to map complete long-double compatibility strategy.

