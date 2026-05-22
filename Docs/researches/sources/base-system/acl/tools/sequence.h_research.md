# Research: sources/base-system/acl/tools/sequence.h

## Purpose
Defines in-memory command representation and sequence manipulation API for ACL operations.

## Important symbols/config
- `struct cmd_obj` fields:
  - `c_cmd` (operation type), `c_type` (access/default ACL)
  - `c_tag` (ACL tag), `c_id` (uid/gid qualifier), `c_perm` bits
  - `c_next` singly-linked chain
- `struct seq_obj` with `s_first/s_last` pointers.
- Command constants:
  - `CMD_ENTRY_REPLACE`, `CMD_REMOVE_ENTRY`, `CMD_REMOVE_EXTENDED_ACL`, `CMD_REMOVE_ACL`
- Permission bits: `CMD_PERM_READ/WRITE/EXECUTE/COND_EXECUTE`.
- Iteration constants: `SEQ_FIRST_CMD`, `SEQ_NEXT_CMD`.

## Dependencies
- Depends on `<sys/acl.h>` types for ACL tag/type compatibility.

## Integration role
Canonical intermediate representation between parsing (`parse.c`) and execution (`do_set.c`), used by `setfacl` option handling.

## Risks
- Public mutable struct fields permit external inconsistency if misused.
- `uid_t` is reused for generic qualifier `c_id`; semantic meaning depends on tag type.

## Study notes
- This abstraction keeps parser and mutator decoupled and is a good target for future validation hooks.
