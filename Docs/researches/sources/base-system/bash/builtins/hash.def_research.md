# Research: sources/base-system/bash/builtins/hash.def

## Purpose
Implements `hash` builtin for command path caching: list, add, remove, clear, and print remembered command path targets.

## Important symbols and config
- Entry point: `hash_builtin`.
- Option behaviors:
  - `-r` flush table (`phash_flush`)
  - `-d` delete names (`phash_remove`)
  - `-t` print target(s) (`phash_search`)
  - `-p path name` insert explicit mapping (`phash_insert`)
  - `-l` portable re-creation format output.
- Lookup helper: `add_hashed_command` avoids hashing functions/builtins.
- Output formatters: `print_hash_info`, `print_portable_hash_info`.

## Dependencies
- Uses shell command lookup/hash subsystems (`findcmd.h`, `hashcmd.h`).
- Honors `hashing_enabled`, `restricted` shell checks, and `posixly_correct` output decisions.

## Integration role
Speeds command resolution and offers shell-level introspection/manipulation of command cache behavior.

## Risks and edge cases
- `-p` accepts arbitrary path; in restricted shells it performs additional validation but still relies on PATH search semantics.
- `hash -r -t name` ordering intentionally means `-t` after flush likely yields not found (documented disappointment comment).
- Cached paths can go stale if filesystem changes; correctness depends on external invalidation policy.

## Study notes
- Verify consistency between auto-hashing during execution and manual `hash` insertion/removal.
- Evaluate output compatibility differences when `posixly_correct` and compatibility level toggles vary.
