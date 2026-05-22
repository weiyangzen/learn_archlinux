# Research: sources/base-system/acl/tools/user_group.c

## Purpose
Implements conversion of UID/GID to printable names, with optional forced numeric formatting.

## Important symbols/config
- `user_name(uid_t uid, int numeric)`:
  - If `numeric==0`, tries `getpwuid`.
  - Otherwise or on miss, formats numeric UID into static `uid_str[22]`.
- `group_name(gid_t gid, int numeric)` mirrors logic with `getgrgid` and `gid_str[22]`.
- On formatting anomaly, returns literal `"?"`.

## Dependencies
- NSS/group databases via `<pwd.h>` and `<grp.h>` calls.
- `snprintf` for bounded numeric conversion.

## Integration role
Name-resolution adapter for human-friendly ACL printing, especially used by `getfacl` formatting paths.

## Risks
- Both functions return pointers to static buffers; not thread-safe and overwritten by subsequent calls.
- `getpwuid/getgrgid` are process-global, non-reentrant lookups.

## Study notes
- Predictable fallback behavior (`numeric` mode and unknown IDs) helps script stability when symbolic names are unavailable.
