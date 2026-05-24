# Research: sources/base-system/shadow/lib/fs/readlink/readlinknul.c

Source group: `group-004438-cf9d6e5f9c54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/fs/readlink/areadlink.c`
- **Purpose**: Translation unit that emits the inline `areadlink()` definition from the header via `extern inline`.
- **Important symbols/config**: `extern inline char *areadlink(const char *link);`
- **Dependencies**: `config.h`, `fs/readlink/areadlink.h`.
- **Integration role**: Part of the project’s inline-function pattern (definition in header, exported copy in `.c`) so callers across objects can link consistently.
- **Risks**: Behavior depends on compiler/`inline` semantics and project conventions; mismatch could cause duplicate/missing symbols if build flags are unusual.
- **Study notes**: Minimal file; real logic is in `areadlink.h`.

### `sources/base-system/shadow/lib/fs/readlink/areadlink.h`
- **Purpose**: Provides `areadlink()`, a heap-allocating wrapper around symlink reads that returns a NUL-terminated string.
- **Important symbols/config**:
- `inline char *areadlink(const char *link)`
- Uses `PATH_MAX` as initial buffer size.
- Retry loop doubles buffer size on `E2BIG`.
- Uses `malloc_T(size, char)` and `free()`.
- Calls `readlinknul()` for read + termination behavior.
- **Dependencies**: `errno.h`, `stdbool.h`, `stddef.h`, `stdlib.h`, project headers `defines.h`, `alloc/malloc.h`, `attr.h`, `fs/readlink/readlinknul.h`.
- **Integration role**: High-level convenience API for consumers that want “read symlink into owned string” without manual buffer sizing.
- **Risks**:
- Unbounded `size *= 2` growth could overflow `size_t` in extreme/pathological cases.
- Returns `NULL` both on allocation failure and read errors; caller must inspect `errno` for cause.
- Caller owns returned memory and must free it.
- **Study notes**: This wrapper’s correctness relies on `readlinknul()` reliably signaling truncation via `E2BIG`.

### `sources/base-system/shadow/lib/fs/readlink/readlinknul.c`
- **Purpose**: Emits linkable definition for inline `readlinknul()` via `extern inline`.
- **Important symbols/config**: `extern inline ssize_t readlinknul(...)`.
- **Dependencies**: `config.h`, `fs/readlink/readlinknul.h`, `<sys/types.h>`.
- **Integration role**: Companion TU for project-wide availability of the inline helper.
- **Risks**: Same inline/linkage convention sensitivity as `areadlink.c`.
- **Study notes**: Functional behavior lives in the header.

### `sources/base-system/shadow/lib/fs/readlink/readlinknul.h`
- **Purpose**: Defines `readlinknul()`, a `readlink(2)` wrapper that ensures NUL termination and detects truncation.
- **Important symbols/config**:
- `#define readlinknul_a(link, buf) readlinknul(link, buf, countof(buf))`
- `inline ssize_t readlinknul(const char *restrict link, char *restrict buf, ssize_t size)`
- On `len == size`: forces NUL at `buf[size-1]`, sets `errno = E2BIG`, returns `-1`.
- On success: writes NUL at `buf[len]`, returns `len`.
- Uses `stpcpy(..., "")` as a one-byte NUL write idiom.
- **Dependencies**: system headers `errno.h`, `string.h`, `sys/types.h`, `unistd.h`; project headers `attr.h`, `sizeof.h`.
- **Integration role**: Core low-level primitive used by `areadlink()` and potentially other callers needing safe NUL-terminated link text.
- **Risks**:
- `size` is signed (`ssize_t`); no explicit guard for non-positive values.
- `len == size` branch writes `buf[size-1]`; invalid if `size <= 0` (caller precondition implied).
- Diverges from raw `readlink()` semantics by mapping truncation to `E2BIG`.
- **Study notes**: `readlinknul_a` is safest when buffer is a real array; passing a pointer would make `countof` invalid.

