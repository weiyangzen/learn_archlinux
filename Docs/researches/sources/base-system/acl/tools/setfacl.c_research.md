# Research: sources/base-system/acl/tools/setfacl.c

## Purpose
Implements `setfacl` CLI orchestration: parses options/input ACL specs, builds command sequences, traverses targets, and delegates mutations to `do_set`.

## Important symbols/config
- Globals shaping behavior: `walk_flags`, `opt_recalculate`, `opt_promote`, `opt_test`, `posixly_correct`.
- Option domains:
  - Modify/remove/set: `-m/-M/-x/-X/-s/-S`
  - Cleanup: `-b/-k`
  - Traversal: `-R/-L/-P`
  - Restore/test: `--restore`, `--test`
- Key helpers:
  - `has_any_of_type` trims redundant remove commands in set flows.
  - `next_file` dispatches to `walk_tree(..., do_set, ...)`.
  - `restore` replays `getfacl -R` style backups, including owner/group and special-mode restoration.

## Dependencies
- Parsing pipeline: `sequence.[ch]`, `parse.[ch]`.
- Mutation backend: `do_set.[ch]`.
- Traversal framework: `walk_tree`.

## Integration role
Control-plane entrypoint for ACL writes, connecting textual syntax, command IR, path traversal, and persistent filesystem updates.

## Risks
- Rich mode matrix (POSIX/non-POSIX, promote/default, restore) increases branching complexity.
- Restore path performs `chown/chmod`; privilege and filesystem semantics can produce partial-apply states.
- Uses GNU `getopt` non-option callback style (`-:`/`\1`) that is easy to misread during maintenance.

## Study notes
- Most high-level ACL behavior differences are expressed here; `do_set` then enforces lower-level normalization and apply rules.
