# Research: sources/base-system/shadow/lib/shadow/shadow/sgetspent.c

Source group: `group-004448-71e350fdd10b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/shadow/shadow/sgetspent.c`

**Purpose**
- Provides a fallback implementation of `sgetspent()` when libc/system does not provide `HAVE_SGETSPENT`.
- Parses one `/etc/shadow`-format line into a `struct spwd`.

**Important symbols and configuration**
- `#ifndef HAVE_SGETSPENT`: entire parser is conditionally compiled only as compatibility code.
- `FIELDS=9`, `OFIELDS=5`: supports both modern 9-field shadow entries and older SVR3.2 5-field entries.
- Static storage:
  - `static char *dup`
  - `static struct spwd spwd`
  - Return value points to static memory, overwritten on each call.
- Parsing helpers:
  - `stpsep(dup, "\n")`: strips trailing newline.
  - `strsep2arr(..., ":", ...)`: splits colon-separated fields.
  - `streq(fields[i], "")`: detects empty fields.
  - `a2sl(...)` and `str2ul(...)`: strict numeric conversion/validation.

**Dependencies**
- Internal utility headers from this codebase:
  - numeric conversion: `atoi/a2i.h`
  - tokenization/string helpers: `stpsep.h`, `strsep2arr.h`, `streq.h`
  - constants/macros: `defines.h`, `sizeof.h` (`countof()`), `prototypes.h`
- Standard headers: `<shadow.h>` (indirectly via public header), `<stdlib.h>`, `<string.h>`, etc.

**Integration role**
- Acts as ABI-compatible substitute for callers expecting `sgetspent()`.
- Ensures shadow-line parsing behavior stays available across platforms lacking libc support.
- Handles legacy shadow format by defaulting missing late fields (`warn/inact/expire/flag`) to unset values.

**Risks / caveats**
- Not thread-safe and not reentrant due to static internal buffers/struct.
- Caller must not `free()` returned pointers; lifetime ends on next call.
- Strict parse behavior: malformed numeric fields cause `NULL` return, which can reject partially corrupted entries.
- Uses `LONG_MAX` bounds for signed fields; behavior tied to host `long` width.
- Field-count handling is exact (`5` or `9` only, with special-case trailing empty field repair), so unusual delimiter patterns may fail.

**Study notes**
- Empty numeric fields map to sentinel unset values (`-1` or `SHADOW_SP_FLAG_UNSET`), not zero.
- The code distinguishes parsing of `sp_flag` (`unsigned long`) from other long fields.
- The `#else` branch keeps non-empty translation unit when system `sgetspent` exists.

---

### `sources/base-system/shadow/lib/shadow/shadow/sgetspent.h`

**Purpose**
- Declares compatibility API for `sgetspent()` only on systems that lack it.

**Important symbols and configuration**
- Include guard: `SHADOW_INCLUDE_LIB_SHADOW_SHADOW_SGETSPENT_H_`.
- Includes `<shadow.h>` for `struct spwd`.
- Conditional declaration:
  - `#if !defined(HAVE_SGETSPENT) struct spwd *sgetspent(const char *s);`

**Dependencies**
- `config.h` controls feature-test macro `HAVE_SGETSPENT`.
- System `shadow` interface via `<shadow.h>`.

**Integration role**
- Public-facing companion to `sgetspent.c` fallback.
- Prevents duplicate/conflicting declarations when libc already provides `sgetspent`.

**Risks / caveats**
- Correct behavior relies on build system accurately defining `HAVE_SGETSPENT`.
- If feature detection is wrong, could cause missing symbol or duplicate symbol issues.

**Study notes**
- Minimal shim header pattern: config-gated declaration to preserve portability without changing caller code paths.

