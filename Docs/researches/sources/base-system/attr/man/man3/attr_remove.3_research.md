# Research: sources/base-system/attr/man/man3/attr_remove.3

## Purpose
Manual page for `attr_remove` and `attr_removef`, which delete an existing attribute name/value from a filesystem object.

## Important Symbols/Config
- Prototypes:
  - `int attr_remove(const char *path, const char *attrname, int flags);`
  - `int attr_removef(int fd, const char *attrname, int flags);`
- Header: `#include <attr/attributes.h>`
- Flags:
  - `ATTR_ROOT` (operate in root namespace)
  - `ATTR_DONTFOLLOW` (path variant symlink policy)
- Key errno points:
  - `ENOATTR` when target attribute does not exist
  - Usual path/permission/fd validation errors (`ENOENT`, `EPERM`, `EBADF`, etc.)

## Dependencies
- Extended attribute support and namespace permission model.
- Accurate attribute naming and correct path/fd targeting.

## Integration Role
Delete-side primitive used for cleanup, policy enforcement, metadata migration, and replacement flows that require explicit remove semantics.

## Risks
- Namespace mismatch can remove from/lookup in wrong space or fail unexpectedly.
- Path variant without `ATTR_DONTFOLLOW` can affect symlink targets unintentionally.
- Idempotency expectations vary: missing attributes raise `ENOATTR` instead of silent success.

## Study Notes
- Closely aligned with `attr_set` and `attr_get` contracts; same style of path vs fd dual APIs.
- In strict workflows, treat `ENOATTR` explicitly rather than as generic failure.
