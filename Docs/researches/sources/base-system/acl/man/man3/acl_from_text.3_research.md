# Research: sources/base-system/acl/man/man3/acl_from_text.3

## Purpose
Documents `acl_from_text(3)`, parsing long or short ACL textual form into ACL working storage.

## Important symbols/config
- Function: `acl_t acl_from_text(const char *buf_p)`.
- Accepts formats defined in `acl(5)`.
- Returns allocated ACL; free via `acl_free`.
- Errors: `EINVAL` parse/translation failure, `ENOMEM` allocation constraints.

## Dependencies
- Header: `sys/acl.h`.
- Companion formatter: `acl_to_text`, `acl_to_any_text`.

## Integration role
Text ingestion entry point for config-driven ACL tooling.

## Risks
- Parser strictness means malformed text fails entirely.
- Caller must validate semantic expectations after parse (e.g., `acl_valid`).

## Study notes
Use for round-trip tests with `acl_to_text` when verifying parser/formatter consistency.
