# Research: sources/base-system/acl/tools/chacl.c

## Purpose
Implements `chacl`, a legacy ACL utility that can set, delete, recursively apply, and list access/default ACLs from concise CLI forms.

## Important symbols/config
- Entry points/helpers: `main`, `usage`, `acl_delete_file`, `list_acl`, `set_acl`, `walk_dir`.
- Option model (single-switch mode): `-b`, `-d`, `-R`, `-D`, `-B`, `-l`, `-r`.
- `rflag` enables recursive descent via manual `opendir/readdir` traversal.
- ACL parsing/validation: `acl_from_text` + `acl_check` before applying.

## Dependencies
- POSIX ACL APIs (`acl_get_file`, `acl_set_file`, `acl_delete_def_file`, `acl_to_any_text`).
- libc directory/stat APIs and gettext/localization setup.

## Integration role
Provides compatibility-style functionality parallel to `setfacl`/`getfacl`, with simpler internal flow and direct ACL API calls.

## Risks
- Recursive traversal is hand-rolled and does not use `walk_tree`; symlink/loop semantics are less controlled.
- `acl_delete_file` mutates ACL while iterating entries; behavior depends on libacl iterator guarantees.
- `sprintf` on composed path uses prior exact allocation, but still old-style API surface.

## Study notes
- This tool is operationally useful for historical workflows but architecturally separate from the richer `setfacl` command sequence pipeline.
