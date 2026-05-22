# Research: sources/base-system/attr/man/man3/attr_get.3

## Purpose
Manual page for `attr_get` and `attr_getf`, which retrieve extended attribute values from filesystem objects via path or file descriptor.

## Important Symbols/Config
- Prototypes:
  - `int attr_get(const char *path, const char *attrname, char *attrvalue, int *valuelength, int flags);`
  - `int attr_getf(int fd, const char *attrname, char *attrvalue, int *valuelength, int flags);`
- Header: `#include <attr/attributes.h>`
- Flags:
  - `ATTR_ROOT` (root namespace; privileged use)
  - `ATTR_DONTFOLLOW` (path mode: do not follow symlinks)
- I/O contract:
  - `valuelength` is in/out: caller passes buffer capacity; callee returns actual value size.
  - `E2BIG` updates `*valuelength` to required size.

## Dependencies
- Runtime support for extended attributes in filesystem/kernel.
- libattr/XFS compatibility API surface.
- Correct caller memory and FD/path validity.

## Integration Role
Defines read-side contract for attribute value retrieval; often paired with `attr_list` (discover names) and `attr_set`/`attr_remove` (mutate state).

## Risks
- Callers may mis-handle `valuelength` and under-allocate buffers.
- Namespace confusion (`ATTR_ROOT` vs default user namespace) can cause unexpected `ENOATTR`/`EPERM`.
- `attr_get` symlink-follow behavior can create security/targeting mistakes if `ATTR_DONTFOLLOW` is omitted.

## Study Notes
- This page is explicit about errno taxonomy, useful for robust error mapping.
- `attr_getf` avoids path traversal concerns and is generally safer in race-sensitive code.
