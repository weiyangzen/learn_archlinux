# Research: sources/base-system/attr/man/man3/attr_list.3

## Purpose
Manual page for `attr_list` and `attr_listf`, which enumerate attribute names (and value lengths) on filesystem objects.

## Important Symbols/Config
- Prototypes:
  - `int attr_list(const char *path, char *buffer, const int buffersize, int flags, attrlist_cursor_t *cursor);`
  - `int attr_listf(int fd, char *buffer, const int buffersize, int flags, attrlist_cursor_t *cursor);`
- Header: `#include <attr/attributes.h>`
- Buffer payload structures:
  - `attrlist_t` with `al_count`, `al_more`, `al_offset[]`
  - `attrlist_ent_t` with `a_valuelen`, `a_name[]`
  - `ATTR_ENTRY(buffer, index)` helper macro for decoding entries
- Flags:
  - `ATTR_ROOT`
  - `ATTR_DONTFOLLOW`
- Cursor contract:
  - Opaque kernel-tracking position
  - Must be zeroed before first call
  - Can be maintained per-thread/context for thread-safe usage patterns
- Buffer constraints:
  - Must hold structures plus at least one max-sized name
  - Not larger than `ATTR_MAX_VALUELEN` (documented as currently 64KB)
  - 32-bit alignment expectations for buffer/bufsize in fault cases

## Dependencies
- Extended attribute subsystem and libattr types/macros.
- Caller-managed cursor lifecycle and correct buffer sizing/alignment.

## Integration Role
Primary discovery API for attribute inventory; supplies names and value lengths that drive subsequent `attr_get` reads or cleanup/migration logic.

## Risks
- Incorrect cursor initialization causes incomplete/repeated scans.
- Mis-sized or misaligned buffers trigger `EINVAL`/`EFAULT`.
- `al_more` must be respected; otherwise enumeration is silently partial.

## Study Notes
- This interface does not return values, only metadata; design encourages two-step list-then-get flow.
- `attr_listf` is preferable when code already owns stable file descriptors.
