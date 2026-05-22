# Research: sources/base-system/bash/lib/intl/setlocale_null.h

## Purpose
Declares thread-safe locale query APIs and recommended buffer sizes.

## Important Symbols / Config
- Size constants: `SETLOCALE_NULL_MAX`, `SETLOCALE_NULL_ALL_MAX`.
- APIs:
  - `int setlocale_null_r(int category, char *buf, size_t bufsize)`.
  - `const char *setlocale_null(int category)`.
- Documents return/error semantics and multithreading preconditions.

## Dependencies
- Uses `arg-nonnull.h` annotations.
- Requires locale category macros from callers via `<locale.h>` usage context.

## Integration Role
Public contract for safe locale-name retrieval helpers used by gettext internals and potential external consumers.

## Risks / Edge Cases
- Safety guarantees depend on global application behavior around `setlocale` calls.
- Recommended buffer sizes are heuristic upper bounds, not strict ABI guarantees.

## Study Notes
- Header comments contain operational caveats worth preserving in downstream documentation.
