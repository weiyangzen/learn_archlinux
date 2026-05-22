# Research: sources/base-system/acl/man/man3/acl_entries.3

## Purpose
Documents Linux-specific `acl_entries(3)`, returning count of entries in an ACL.

## Important symbols/config
- Function: `int acl_entries(acl_t acl)`.
- Returns count on success, `-1` on error.
- Error: `EINVAL` for invalid ACL pointer.

## Dependencies
- Header: `acl/libacl.h`.
- Often used before iteration with `acl_get_entry`.

## Integration role
Convenience introspection API for diagnostics and sizing heuristics.

## Risks
- Non-portable extension beyond abandoned POSIX.1e draft API set.

## Study notes
Count does not replace validation; use `acl_valid`/`acl_check` for integrity.
