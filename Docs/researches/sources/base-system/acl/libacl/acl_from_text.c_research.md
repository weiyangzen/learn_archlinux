# Research: sources/base-system/acl/libacl/acl_from_text.c

## Purpose
Parses textual ACL representation into mutable ACL object.

## Important symbols/config
- `acl_from_text(const char *buf_p)` loops through comma/newline-separated entries.
- `SKIP_WS` macro also skips comment fragments starting with `#`.
- `parse_acl_entry` recognizes user/group/mask/other tags, optional qualifiers, and `rwx-` perms.
- Uses `__acl_get_uid` / `__acl_get_gid` and quote/unquote helpers.

## Dependencies
- `misc.h` parsing helpers (`__acl_unquote` and ID lookup helpers).
- Public mutators: `acl_create_entry`, `acl_copy_entry`.

## Integration role
Inbound text interoperability layer for tools and configuration pipelines.

## Risks
- Strict parser sets `EINVAL` on small syntax deviations.
- Includes GCC diagnostic pragmas around address warning suppression in temporary-object copy path.

## Study notes
Mask and other entries accept missing empty qualifier field for Solaris compatibility.
