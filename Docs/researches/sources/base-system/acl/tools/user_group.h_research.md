# Research: sources/base-system/acl/tools/user_group.h

## Purpose
Declares user/group display-name helper APIs used when rendering ACL ownership and qualifier fields.

## Important symbols/config
- `const char *user_name(uid_t uid, int numeric);`
- `const char *group_name(gid_t gid, int numeric);`
- Includes `<pwd.h>` and `<grp.h>` for NSS-backed resolution types/functions.

## Dependencies
- System passwd/group lookup facilities (`getpwuid`, `getgrgid`) in implementation.

## Integration role
Shared utility interface consumed by `getfacl` for readable owner/group and ACL qualifier output.

## Risks
- Header has no include guard in this version, so multiple inclusion safety depends on compile-unit include patterns.
- API returns borrowed pointers; callers must not free and must account for static-buffer behavior in impl.

## Study notes
- Compact interface, but behavior (numeric fallback vs symbolic lookup) significantly affects output reproducibility.
