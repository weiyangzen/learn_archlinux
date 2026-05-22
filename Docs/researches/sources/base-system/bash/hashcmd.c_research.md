# Research: sources/base-system/bash/hashcmd.c

## Purpose
Implements Bash’s command hash cache adapter: maps command names to resolved paths and enforces cache correctness rules around current-directory precedence.

## Important symbols/config
- Global table: `hashed_filenames` (`HASH_TABLE *`).
- Lifecycle: `phash_create`, `phash_flush`, `phash_remove`.
- Insert/search: `phash_insert`, `phash_search`.
- `PATH_DATA` payload flags: `HASH_CHKDOT` and `HASH_RELPATH` influence revalidation behavior.
- `phash_freedata`: internal payload destructor.

## Dependencies
- Generic hash engine from `hashlib.*`.
- Lookup/permission helpers from `findcmd.c` (`executable_file`) and `general.c` (`same_file`, `RELPATH`).
- Runtime policy flag `hashing_enabled` from `flags.c`.

## Integration role
Used by command resolution (`search_for_command`) as a performance layer. Ensures hashed entries do not hide `./cmd` when `.` precedes cached path entries.

## Risks
- Mutable cached paths can become stale between checks and execution.
- Some logic edits a path buffer temporarily (`*tail='\0'` then restore), which is safe here but sensitive to future refactors.

## Study notes
`phash_search` always returns a newly allocated string, so caller ownership is explicit and leak-prone if not freed.
