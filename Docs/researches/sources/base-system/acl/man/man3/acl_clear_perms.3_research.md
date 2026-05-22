# Research: sources/base-system/acl/man/man3/acl_clear_perms.3

## Purpose
Documents `acl_clear_perms(3)`, which removes all permissions from an ACL permission set.

## Important symbols/config
- Function: `int acl_clear_perms(acl_permset_t permset_d)`.
- Leaves descriptor bindings valid; only permission bits are cleared.
- Error: `EINVAL` for invalid permission-set descriptor.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Used with `acl_add_perm` to rebuild permission sets explicitly.

## Integration role
Reset primitive in ACL entry mutation flows.

## Risks
- Easy to produce unintentionally restrictive ACL entries if repopulation is incomplete.

## Study notes
Use as first step for deterministic permission composition rather than incremental remove/add sequences.
