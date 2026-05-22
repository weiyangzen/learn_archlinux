# Research: sources/base-system/acl/man/man3/acl_to_text.3

## Purpose
Documents `acl_to_text(3)`, conversion of ACL object into canonical long text form.

## Important symbols/config
- Function: `char *acl_to_text(acl_t acl, ssize_t *len_p)`.
- Optional `len_p` returns string length excluding NUL terminator.
- Output format: long form per `acl(5)`.
- Allocates string; free with `acl_free`.

## Dependencies
- Header: `sys/acl.h`.
- Counterpart parser: `acl_from_text`; richer formatter: `acl_to_any_text`.

## Integration role
Baseline serialization format for interoperable ACL text round-tripping.

## Risks
- Invalid ACL structures fail conversion (`EINVAL`).
- Not suitable for direct policy decisions without validation.

## Study notes
Useful as canonicalization step when comparing ACL text snapshots.
