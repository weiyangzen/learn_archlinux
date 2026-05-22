# Research: sources/base-system/acl/tools/parse.h

## Purpose
Declares ACL text parsing interfaces and parse-mode flags used by `setfacl` command ingestion and restore workflows.

## Important symbols/config
- Parse mode flags:
  - `SEQ_PARSE_WITH_PERM`, `SEQ_PARSE_NO_PERM`, `SEQ_PARSE_ANY_PERM`
  - `SEQ_PARSE_MULTI` (multi-line/blank-terminated blocks)
  - `SEQ_PARSE_DEFAULT` (`default:` prefix handling)
  - `SEQ_PROMOTE_ACL` (promote parsed entries to default ACL type)
- APIs:
  - `parse_acl_cmd`, `parse_acl_seq`
  - `read_acl_comments` (metadata headers from `getfacl` output)
  - `read_acl_seq` (line-based ACL entry reader)

## Dependencies
- Uses `sequence.h` command/sequence types.
- Uses uid/gid/mode types from system headers.

## Integration role
Public parser contract bridging textual ACL syntax and internal `cmd_t` sequence execution.

## Risks
- Bitmask-flag combinations can be invalid but are not type-constrained.
- Restore parsing behavior relies on callers providing correct mode combinations.

## Study notes
- This header is the parser feature matrix; understanding flag interplay explains most CLI syntax differences.
