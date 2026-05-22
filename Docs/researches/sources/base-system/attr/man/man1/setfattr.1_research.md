# Research: sources/base-system/attr/man/man1/setfattr.1

## Purpose
Groff manpage for `setfattr(1)`, covering creation/update/removal/restoration of filesystem extended attributes.

## Important Symbols / Config
- Core mutation modes:
  - `-n, --name=<name>` with optional `-v, --value=<value>`: set/update attribute.
  - `-x, --remove=<name>`: remove attribute.
  - `--restore=<file>`: import attributes from `getfattr --dump` formatted stream.
- Symlink handling:
  - `-h, --no-dereference`: operate on symlink inode, not target.
- Value interpretation:
  - Quoted string => text with escape handling.
  - `0x`/`0X` prefix => hex.
  - `0s`/`0S` prefix => base64.
  - `--raw` => no decode; intended with `getfattr --only-values`.
- Includes practical examples (`user.foo`, `trusted.md5sum`).

## Dependencies
- Requires filesystem/kernel xattr support and permissions for targeted namespace.
- Restore mode depends on `getfattr --dump` output schema.
- Cross-reference dependencies: `getfattr(1)`, `xattr(7)`.

## Integration Role
Provides write/import side of xattr lifecycle: manual edits, scripted batch updates, and restoration workflows. It is the canonical sink for serialized xattr dumps.

## Risks
- Misencoded `-v` values can silently store unexpected bytes (text vs hex/base64 confusion).
- Namespace permission mismatches (e.g., `trusted.*`) can fail in privileged workflows.
- `--restore` on wrong source data can bulk-apply unintended metadata.
- Symlink dereference choices can mutate the wrong inode when scripts are not explicit.

## Study Notes
- Strong coupling to `getfattr` output conventions makes pairwise testing valuable.
- `--raw` is a specialized interoperability feature; scripts should document when it is required.
- This manpage is operationally important for backup/restore and compliance metadata pipelines.
