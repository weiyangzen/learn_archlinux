# Research: sources/base-system/acl/libacl/acl_get_fd.c

## Purpose
Fetches access ACL from file descriptor, decoding xattr or synthesizing from mode when absent.

## Important symbols/config
- `acl_get_fd(int fd)`.
- Uses initial stack guess `acl_ea_size(16)` and retries on `ERANGE` with exact size.
- On missing ACL (`ENOATTR`/`ENODATA` or zero length), falls back to `fstat` + `acl_from_mode`.

## Dependencies
- `fgetxattr`, `fstat`, `alloca`.
- Internal decoder `__acl_from_xattr`.

## Integration role
FD-based ACL read API for applications avoiding path races.

## Risks
- Uses `alloca` for xattr buffers; large ACLs may pressure stack.
- Treats zero-length xattr as no ACL and falls back to mode.

## Study notes
Function intentionally returns a minimal ACL rather than NULL when ACL xattr is absent but stat succeeds.
