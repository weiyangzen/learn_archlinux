# Research: sources/base-system/acl/man/man3/acl_valid.3

## Purpose
Documents `acl_valid(3)`, core validity check for ACL structural/semantic constraints.

## Important symbols/config
- Function: `int acl_valid(acl_t acl)`.
- Enforces required singleton entries and mask requirements for named user/group entries.
- Enforces uniqueness of user/group qualifiers.
- Returns `0` on valid ACL, `-1` on invalid/error with `errno=EINVAL`-style classification.

## Dependencies
- Header: `sys/acl.h`.
- Related diagnostics API: `acl_check`.
- Required before `acl_set_file`/`acl_set_fd` success in many workflows.

## Integration role
Gatekeeper API for ACL mutation pipelines prior to persistence.

## Risks
- Error classification is coarse vs `acl_check`; troubleshooting can be less specific.

## Study notes
Use `acl_valid` for strict acceptance checks and `acl_check` for user-facing detail.
