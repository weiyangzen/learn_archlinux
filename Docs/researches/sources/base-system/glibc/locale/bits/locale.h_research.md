# Research: sources/base-system/glibc/locale/bits/locale.h

Source group: `group-002364-e108fbbcfff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/locale/bits/locale.h`

### Purpose
Defines internal numeric IDs for locale categories used by glibc (`__LC_*` values). It is a low-level header meant to back public locale APIs, not to be included directly.

### Important Symbols / Configuration
- Include guard policy:
  - Hard error unless included through `<locale.h>` or `<langinfo.h>`:
    - `#if !defined _LOCALE_H && !defined _LANGINFO_H`
- Category constants:
  - `__LC_CTYPE = 0`
  - `__LC_NUMERIC = 1`
  - `__LC_TIME = 2`
  - `__LC_COLLATE = 3`
  - `__LC_MONETARY = 4`
  - `__LC_MESSAGES = 5`
  - `__LC_ALL = 6`
  - Extended categories:
    - `__LC_PAPER`..`__LC_IDENTIFICATION` = `7..12`

### Dependencies
- Compile-time dependency on include-order/context macros from:
  - `<locale.h>` (`_LOCALE_H`)
  - `<langinfo.h>` (`_LANGINFO_H`)
- No function or runtime dependencies in this file itself.

### Integration Role
- Provides canonical category index mapping used across locale-related internals.
- Acts as a shared contract between locale and langinfo-facing components in glibc.

### Risks
- Numeric values are effectively ABI/internal-contract sensitive; reordering/changing can break assumptions in other libc components.
- Direct inclusion bypassing intended public headers is explicitly blocked and would fail compilation.

### Study Notes
- Distinguish public `LC_*` macros from internal `__LC_*` identifiers.
- `__LC_ALL` is represented as a category code (`6`) in this internal map.
- Extended locale categories (`PAPER`, `NAME`, `ADDRESS`, etc.) indicate glibc supports more than the core POSIX locale set.

