# Research: sources/base-system/acl/tools/getfacl.c

## Purpose
Implements `getfacl`: reads and prints file access/default ACLs, including recursive walk, tabular mode, and comment-rich backup-style output.

## Important symbols/config
- CLI/behavior flags: `opt_print_acl`, `opt_print_default_acl`, `opt_comments`, `opt_skip_base`, `opt_tabular`, `opt_numeric`.
- Traversal controls via `walk_flags` (`-R/-L/-P`, one-filesystem).
- Core functions:
  - `do_print` per-path callback for ACL retrieval and output.
  - `do_show`/`show_line` tabular formatter with mask-aware uppercase effective perms.
  - `get_list` + `user_name`/`group_name` integration for display names.
- POSIX compatibility mode gate via `POSIXLY_CORRECT` environment.

## Dependencies
- libacl read/format APIs (`acl_get_file`, `acl_to_any_text`, `acl_equiv_mode`).
- Shared helpers: `walk_tree`, `misc` quoting/line helpers, `user_group` name lookup.

## Integration role
Primary ACL export/inspection tool; its comment format is consumed by `setfacl --restore` parsing paths.

## Risks
- Name resolution uses static-buffer helpers and non-reentrant NSS calls.
- Output behavior changes significantly between POSIX and extended mode, which can affect scripts.
- Path rewriting (stripping leading `/`) can surprise downstream consumers if `-p` is omitted.

## Study notes
- The file doubles as both human inspection UI and machine-restorable format generator.
