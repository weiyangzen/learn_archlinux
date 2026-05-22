# Research: sources/base-system/acl/libmisc/uid_gid_lookup.c

## Purpose
Resolves user/group tokens into numeric IDs via direct numeric parsing first, then system account/group database lookup.

## Important symbols/config
- `static int get_id(const char *token, id_t *id_p)`
  - Parses numeric token with `strtol(..., base 0)`.
  - Supports negative numeric compatibility mapping via `l &= 0xFFFF` (e.g., `-2 -> 65534`).
- `static char *grow_buffer(char **buffer, size_t *bufsize, int type)`
  - Uses `sysconf(_SC_GETPW_R_SIZE_MAX/_SC_GETGR_R_SIZE_MAX)` fallback `16384`, then doubles.
- Public helpers:
  - `int __acl_get_uid(const char *token, uid_t *uid_p)` via `getpwnam_r`
  - `int __acl_get_gid(const char *token, gid_t *gid_p)` via `getgrnam_r`
- Error handling:
  - Retries on `ERANGE` with larger buffer.
  - Sets `errno` to resolver error or `EINVAL` when unresolved.
  - Returns `0` success, `-1` failure.

## Dependencies
- POSIX account/group APIs: `<pwd.h>`, `<grp.h>`, `getpwnam_r`, `getgrnam_r`.
- `sysconf` for recommended buffer sizes.
- ACL-local headers `libacl.h`, `misc.h`.

## Integration role
Provides robust token-to-ID normalization for ACL command parsing and application logic, decoupling callers from NSS buffer management details.

## Risks
- 16-bit masking of negative IDs is legacy-compatible but surprising; could hide invalid input expectations.
- `strtol` range overflow handling is implicit; very large numeric tokens may behave platform-dependently when cast to `id_t`.
- NSS lookup behavior depends on host configuration (files/LDAP/SSSD etc.), which can affect latency and determinism.

## Study notes
- File is careful about freeing temporary buffers on all paths.
- `__acl_get_gid` calls `get_id(token, (uid_t *)gid_p)`; works by layout-compatible integer types but is stylistically brittle.
