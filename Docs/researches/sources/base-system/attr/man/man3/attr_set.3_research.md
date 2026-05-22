# Research: sources/base-system/attr/man/man3/attr_set.3

## Purpose
Manual page for `attr_set` and `attr_setf`, which create or update extended attribute values on filesystem objects.

## Important Symbols/Config
- Prototypes:
  - `int attr_set(const char *path, const char *attrname, const char *attrvalue, const int valuelength, int flags);`
  - `int attr_setf(int fd, const char *attrname, const char *attrvalue, const int valuelength, int flags);`
- Header: `#include <attr/attributes.h>`
- Flags:
  - `ATTR_ROOT` (root namespace)
  - `ATTR_DONTFOLLOW` (path traversal behavior)
  - `ATTR_CREATE` (fail with `EEXIST` if already present)
  - `ATTR_REPLACE` (fail with `ENOATTR` if missing)
  - `ATTR_CREATE` and `ATTR_REPLACE` together are invalid (`EINVAL`)
- Default semantic without create/replace flags:
  - Upsert behavior (create if absent, replace if present)
- Size constraint:
  - `E2BIG` if `valuelength` exceeds attribute max

## Dependencies
- Filesystem/kernel xattr implementation and libattr interface.
- Caller-supplied raw byte buffer and precise length.

## Integration Role
Primary write-side API for metadata tagging/policy annotations, paired with list/get/remove and used directly or via `attr_multi` batching.

## Risks
- Flag misuse changes behavior from upsert to strict create/replace and can introduce logic bugs.
- Incorrect length handling can truncate intent or trigger `E2BIG`/memory issues.
- Path-based calls may be vulnerable to symlink surprises if flags are not chosen deliberately.

## Study Notes
- This page defines the strongest behavioral branching among basic ops due to create/replace modes.
- Prefer fd-based `attr_setf` when race resistance around path resolution matters.
