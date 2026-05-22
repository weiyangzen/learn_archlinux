# Research: sources/base-system/acl/examples/get-acl.c

## Purpose
Example CLI to print ACL information for one or more paths, including owner/group metadata and directory default ACL entries.

## Important Symbols/Config
- Uses `stat()` to obtain `st_mode`, `st_uid`, `st_gid` and detect directories with `S_ISDIR`.
- Access ACL retrieval and serialization:
  - `acl_get_file(path, ACL_TYPE_ACCESS)`
  - `acl_to_text(acl, NULL)`
- Directory default ACL retrieval and formatting:
  - `acl_get_file(path, ACL_TYPE_DEFAULT)`
  - `acl_to_text(default_acl, NULL)`
  - `strtok(..., "\n")` to emit each line as `default:<entry>`.
- Output style mirrors classic ACL listing format with `# file`, `# owner`, `# group` headers.

## Dependencies
- System headers: `sys/stat.h`, `sys/acl.h`, plus stdio/string/errno/libgen.
- Links against ACL library.

## Integration Role
Acts as readable reference implementation for ACL inspection and text rendering, suitable for understanding ACL text format and directory default ACL handling.

## Risks
- For directories lacking default ACL, code treats this as an error and sets nonzero return status.
- Uses `strtok` (destructive tokenizer) on ACL text buffer; acceptable here but not thread-safe and mutates source string.
- UID/GID printed as numeric IDs only; no name resolution.

## Study Notes
- Demonstrates expected free order (`acl_free` on ACL objects and text buffers).
- Formatting of default ACL by prefixing `default:` is a practical parsing hint for downstream tooling.
