# Research: sources/base-system/acl/libacl/acl_delete_perm.c

## Purpose
Implements POSIX `acl_delete_perm` to clear selected permission bits.

## Important symbols/config
- `acl_delete_perm(acl_permset_t permset_d, acl_perm_t perm)`.
- Validates bitmask and applies `sperm &= ~perm`.

## Dependencies
- Internal permset handle conversion.

## Integration role
Counterpart to `acl_add_perm` for ACL editing APIs.

## Risks
- Non-standard permission bits are rejected (`-1`).

## Study notes
Operation is idempotent for already-cleared bits.
