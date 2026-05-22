# Research: sources/base-system/acl/tools/parse.c

## Purpose
Implements ACL text parsing from CLI strings and files into executable command sequence objects.

## Important symbols/config
- Tokenization helpers: `SKIP_WS`, `skip_tag_name`, `get_token`.
- Main parser: `parse_acl_cmd(text, seq_cmd, parse_mode)`.
  - Supports tags `user/group/other/mask`, abbreviations, optional qualifiers.
  - Resolves user/group names via `__acl_get_uid`/`__acl_get_gid`.
  - Parses perms as symbolic (`rwxX-`) or octal digits.
- Sequence parser: `parse_acl_seq` handles comma-separated input and error index (`which`).
- File readers:
  - `read_acl_comments` parses `# file/owner/group/flags` metadata.
  - `read_acl_seq` parses ACL lines with comments/blank control.

## Dependencies
- `sequence` for command allocation/append.
- `misc` for line reading/unquoting and id lookup helpers.
- ACL constants/types from `<sys/acl.h>`.

## Integration role
Front-door syntax interpreter feeding `setfacl` and `--restore`; determines what textual forms are accepted and how errors are localized.

## Risks
- Parser is permissive in some fallback paths (e.g., unknown tag defaults to user parsing attempt).
- Heavy pointer arithmetic/error jumps; subtle malformed-input bugs are plausible.
- Uses NSS lookups during parsing, so behavior can vary with system user/group databases.

## Study notes
- The parser’s mode flags are essential context; identical text can map differently depending on caller-selected parse mode.
