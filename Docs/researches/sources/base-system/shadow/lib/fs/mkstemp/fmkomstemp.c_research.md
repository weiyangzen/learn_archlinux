# Research: sources/base-system/shadow/lib/fs/mkstemp/fmkomstemp.c

Source group: `group-004437-443b5480f1b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/fs/mkstemp/fmkomstemp.c`
- **Purpose**: Translation unit that forces emission of the `fmkomstemp()` inline definition from the header.
- **Important symbols/config**: `extern inline FILE *fmkomstemp(char *template, unsigned int flags, mode_t m);` relies on the header body and compiler inline semantics.
- **Dependencies**: `config.h`, `fs/mkstemp/fmkomstemp.h`, `<stdio.h>`, `<sys/types.h>`.
- **Integration role**: Part of the library build pattern where function logic lives in headers, while `.c` files provide a linkable definition.
- **Risks**: Inline linkage behavior differs across C standards/compilers; wrong flags/toolchain settings can cause duplicate/missing symbols.
- **Study notes**: Check project-wide inline policy (`inline` vs `extern inline`) and how `config.h` normalizes compiler behavior.

### `sources/base-system/shadow/lib/fs/mkstemp/fmkomstemp.h`
- **Purpose**: Provides `fmkomstemp()` to create a secure temp file and return a `FILE *` stream.
- **Important symbols/config**:
  - `inline FILE *fmkomstemp(char *template, unsigned int flags, mode_t m)`
  - Calls `mkomstemp()` then `fdopen(fd, "w")`.
  - On `fdopen` failure: `close(fd); unlink(template);`.
- **Dependencies**: `mkomstemp.h`, POSIX I/O (`close`, `unlink`), stdio (`FILE`, `fdopen`), types (`mode_t`).
- **Integration role**: Higher-level convenience wrapper for callers that want buffered stdio instead of raw file descriptors.
- **Risks**:
  - Hardcoded `"w"` stream mode may be too restrictive if caller expects read/write behavior.
  - Cleanup assumes `template` path remains valid and unlinkable; unlink failure can leave temp artifacts.
- **Study notes**: Confirm expected stream access patterns in callers; verify whether `"w+"` would ever be required.

### `sources/base-system/shadow/lib/fs/mkstemp/mkomstemp.c`
- **Purpose**: Translation unit for emitting a linkable `mkomstemp()` definition from the inline header implementation.
- **Important symbols/config**: `extern inline int mkomstemp(char *template, unsigned int flags, mode_t m);`.
- **Dependencies**: `config.h`, `fs/mkstemp/mkomstemp.h`, `<sys/types.h>`.
- **Integration role**: Same header-inline + TU-emission pattern used by this utility layer.
- **Risks**: Same compiler/linkage portability caveats as other `extern inline` TU stubs.
- **Study notes**: Validate ABI/export expectations in build scripts and symbol maps (if any).

### `sources/base-system/shadow/lib/fs/mkstemp/mkomstemp.h`
- **Purpose**: Implements secure temp creation with explicit open flags and post-create mode adjustment.
- **Important symbols/config**:
  - `inline int mkomstemp(char *template, unsigned int flags, mode_t m)`
  - Core flow: `mkostemp(template, flags)` -> `fchmod(fd, m)` -> return `fd`.
  - Failure path: `close(fd); unlink(template); return -1;`.
- **Dependencies**: GNU/POSIX temp API (`mkostemp`), file mode API (`fchmod`), file ops (`close`, `unlink`), `config.h`.
- **Integration role**: Base primitive used by `fmkomstemp()` and likely other temp-file users needing explicit mode control.
- **Risks**:
  - `mkostemp` is non-ISO (platform portability concern).
  - Mode is changed after creation; behavior depends on default creation mode and umask interactions.
  - Caller must provide mutable `template` with trailing `XXXXXX` (implicit contract not enforced here).
- **Study notes**: Review how callers set `flags` and `template`; ensure portability guards/fallbacks exist for non-`mkostemp` platforms.

