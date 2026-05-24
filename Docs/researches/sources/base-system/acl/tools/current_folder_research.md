# Folder Research: sources/base-system/acl/tools

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 12
- Recursive files: 12
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/acl/tools/Makemodule.am`

- Status: `OK`
- Defines Automake build wiring for ACL command-line tools in this subtree.
- - `tools_ldadd = libacl.la libmisc.la $(LTLIBINTL)` centralizes link deps.

### `sources/base-system/acl/tools/chacl.c`

- Status: `OK`
- Implements `chacl`, a legacy ACL utility that can set, delete, recursively apply, and list access/default ACLs from concise CLI forms.
- - Entry points/helpers: `main`, `usage`, `acl_delete_file`, `list_acl`, `set_acl`, `walk_dir`.

### `sources/base-system/acl/tools/do_set.c`

- Status: `OK`
- Core mutation engine for `setfacl`: applies parsed ACL commands to one filesystem object, validates/recalculates ACLs, and writes results.
- - Lookup/edit primitives: `find_entry`, `set_perm`, `clone_entry`, `remove_extended_entries`.

### `sources/base-system/acl/tools/do_set.h`

- Status: `OK`
- Declares the shared ACL-application callback contract used by `setfacl` traversal/restore paths.
- - `struct do_set_args { seq_t seq; mode_t mode; }`

### `sources/base-system/acl/tools/getfacl.c`

- Status: `OK`
- Implements `getfacl`: reads and prints file access/default ACLs, including recursive walk, tabular mode, and comment-rich backup-style output.
- - CLI/behavior flags: `opt_print_acl`, `opt_print_default_acl`, `opt_comments`, `opt_skip_base`, `opt_tabular`, `opt_numeric`.

### `sources/base-system/acl/tools/parse.c`

- Status: `OK`
- Implements ACL text parsing from CLI strings and files into executable command sequence objects.
- - Tokenization helpers: `SKIP_WS`, `skip_tag_name`, `get_token`.

### `sources/base-system/acl/tools/parse.h`

- Status: `OK`
- Declares ACL text parsing interfaces and parse-mode flags used by `setfacl` command ingestion and restore workflows.
- - Parse mode flags:

### `sources/base-system/acl/tools/sequence.c`

- Status: `OK`
- Implements linked-list lifecycle and manipulation functions for ACL command sequences.
- - Allocation/destruction:

### `sources/base-system/acl/tools/sequence.h`

- Status: `OK`
- Defines in-memory command representation and sequence manipulation API for ACL operations.
- - `struct cmd_obj` fields:

### `sources/base-system/acl/tools/setfacl.c`

- Status: `OK`
- Implements `setfacl` CLI orchestration: parses options/input ACL specs, builds command sequences, traverses targets, and delegates mutations to `do_set`.
- - Globals shaping behavior: `walk_flags`, `opt_recalculate`, `opt_promote`, `opt_test`, `posixly_correct`.

### `sources/base-system/acl/tools/user_group.c`

- Status: `OK`
- Implements conversion of UID/GID to printable names, with optional forced numeric formatting.
- - `user_name(uid_t uid, int numeric)`:

### `sources/base-system/acl/tools/user_group.h`

- Status: `OK`
- Declares user/group display-name helper APIs used when rendering ACL ownership and qualifier fields.
- - `const char *user_name(uid_t uid, int numeric);`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
