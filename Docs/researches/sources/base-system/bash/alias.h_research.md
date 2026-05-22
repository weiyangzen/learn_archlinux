# Research: `sources/base-system/bash/alias.h`

## Purpose
Declares alias data structures, flags, global alias table, and public alias manipulation/expansion interfaces.

## Important symbols/config
- `typedef struct alias { char *name; char *value; char flags; } alias_t;`
- Flags: `AL_EXPANDNEXT`, `AL_BEINGEXPANDED`.
- Externs: `aliases`, CRUD routines, expansion routines, parser helper callback.

## Dependencies
- `hashlib.h` for `HASH_TABLE`.
- Consumers in parser/builtins/readline integration.

## Integration role
Contract layer between alias implementation and the rest of Bash (parser, builtins, completion).

## Risks
- Flag semantics must match parser behavior exactly.
- No ownership annotations; callers must respect allocation/cleanup conventions from `alias.c`.

## Study notes
- Use this header with `alias.c` to confirm which APIs return borrowed vs allocated strings (`alias_expand_word` allocates).
