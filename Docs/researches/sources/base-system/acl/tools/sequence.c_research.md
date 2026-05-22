# Research: sources/base-system/acl/tools/sequence.c

## Purpose
Implements linked-list lifecycle and manipulation functions for ACL command sequences.

## Important symbols/config
- Allocation/destruction:
  - `cmd_init`, `cmd_free`
  - `seq_init`, `seq_free`
- Sequence ops:
  - `seq_empty`, `seq_append`, `seq_append_cmd`
  - `seq_get_cmd` iterator (`SEQ_FIRST_CMD` / `SEQ_NEXT_CMD`)
  - `seq_delete_cmd` remove arbitrary node
- `cmd_init` initializes defaults (`ACL_UNDEFINED_TAG`, zero perms).

## Dependencies
- Standard allocation (`malloc/free`), plus definitions from `sequence.h`.

## Integration role
Provides lightweight command container services used by parser construction and runtime command traversal in `setfacl`/`do_set`.

## Risks
- No deep validation when appending commands; caller discipline is required.
- Error signaling is minimal (`-1/0/1`), making misuse easy if callers ignore return values.
- Singly-linked deletion does linear search; acceptable for short sequences but not optimized.

## Study notes
- Small, stable utility layer; correctness depends more on caller semantics than internal complexity.
