# Research: sources/base-system/acl/test/setfacl-X.test

## Purpose
Tests `setfacl` `X` permission behavior (execute only for directories/already-executable files) across mixed file/dir targets and varying argument orders.

## Important Symbols / Config
- Establishes default ACL on cwd: `setfacl -dm u:bin:rwx .`.
- Applies entries with `u:root:rwX` under both normal and `-n` (no mask recalculation) modes.
- Verifies outputs with `getfacl --omit-header --no-effective` for `f`, `g`, `d`, `e`.
- Repeats operations with different object ordering to ensure deterministic semantics.

## Dependencies
- `setfacl`, `getfacl`, `touch`, `mkdir`, `chmod`.

## Integration Role
Focused semantic test for ACL parser/permission-expansion logic around uppercase `X`, a common source of behavioral regressions.

## Risks
- Strict expectation of output ordering and mask handling can vary by implementation versions.

## Study Notes
- Demonstrates that non-executable regular files can still show ACL execute entry while masked to `rw-` when `-n` and inherited defaults interact.
