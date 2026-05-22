# Research: sources/base-system/acl/man/man3/acl_copy_int.3

## Purpose
Documents `acl_copy_int(3)`, importing ACL from external serialized form into libacl internal form.

## Important symbols/config
- Function: `acl_t acl_copy_int(const void *buf_p)`.
- Returns newly allocated ACL working storage; free with `acl_free`.
- Errors: `EINVAL` for invalid external ACL blob, `ENOMEM` on allocation limits.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Counterpart export function: `acl_copy_ext(3)`.

## Integration role
Deserialization step when ACL data is transferred between processes/subsystems.

## Risks
- Accepts opaque blob only; malformed inputs fail hard.
- Ownership management required to avoid leaks.

## Study notes
Validate source provenance of serialized ACL data before importing.
