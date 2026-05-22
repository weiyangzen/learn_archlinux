# Research: sources/base-system/acl/doc/CHANGES

## Purpose
Chronological release log for `acl` user-space package versions (~2.0.14 to 2.2.49), documenting bug fixes, behavior changes, portability updates, packaging adjustments, and documentation work.

## Important Symbols / Config / Interfaces
- Version anchors: `acl 2.2.49`, `2.2.48`, ... `2.0.x`.
- Frequently referenced tools/APIs: `getfacl`, `setfacl`, `acl_equiv_mode()`, `chown(2)`, `stat(2)`.
- Notable behavior flags discussed historically: recursive walking, symlink handling (`-R`, `-L`), quoting in `getfacl` output, `--restore` semantics.

## Dependencies
- Reflects interactions with `libacl`, `libattr`, test scripts, translation files, Debian/RPM packaging, and build/autotools logic.
- References kernel/userspace behavior boundaries indirectly through syscall handling and ACL restoration semantics.

## Integration Role
Acts as maintenance provenance for distributors and maintainers: explains why current ACL behavior exists (for example, mask/effective permissions, symlink traversal policy, and restore ownership safeguards).

## Risks / Watchpoints
- Historical notes show repeated regressions around recursive traversal and symlink behavior; these areas remain high-risk for future refactors.
- `setfacl --restore` ownership/mode coupling (including suid/sgid side effects via `chown`) is a sensitive security/behavior area.
- Duplicate/similar entries in some releases indicate edited history; rely on code/tests for canonical behavior.

## Study Notes
- Prioritize reading entries for `2.2.48` and nearby releases; they contain key correctness fixes still relevant to ACL restore and tree walking.
- Use this file as context, not spec; normative behavior should come from man pages and library/API documentation.
