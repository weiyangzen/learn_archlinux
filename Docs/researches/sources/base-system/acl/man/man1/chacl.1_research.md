# Research: `sources/base-system/acl/man/man1/chacl.1`

## Purpose
Manual page for `chacl`, an IRIX/XFS compatibility command for changing ACLs on files/directories.

## Important Symbols / Config
- Command modes in synopsis:
  - `chacl acl pathname...`
  - `chacl -b acl dacl pathname...`
  - `chacl -d dacl pathname...`
  - removal/list/recursive flags: `-R`, `-D`, `-B`, `-l`, `-r`
- ACL textual clause model: `tag:name:perm` parsed via `acl_from_text(3)`.
- Tag set: `user|u`, `group|g`, `other|o`, `mask|m`.
- Permission form: `rwx` with `-` placeholders.

## Dependencies
- Runtime ACL parsing/handling through `acl_from_text(3)` and ACL-capable filesystem support.
- Behavioral interaction with:
  - `chmod(1)` (permission bit changes can affect ACL settings)
  - `umask(1)` (does not alter ACLs derived from directory default ACLs)
- Backup/restore context mentions extended attributes and `xfsdump(8)`.

## Integration Role
- Compatibility bridge for users familiar with IRIX/XFS tooling.
- Coexists with `getfacl`/`setfacl`, but docs position those as closer to POSIX draft ACL model.

## Risks
- Replace-style semantics: page warns `chacl` can replace existing ACLs; additive edits require read-modify-write workflow.
- Portability caveat: `-l` and `-r` are Linux-port additions and not IRIX compatible.
- Operational risk if admins assume ACLs are preserved by generic archive tools; page warns they are extended attributes.

## Study Notes
- Good source for historical ACL UX and compatibility behavior.
- Examples highlight minimum ACL vs non-minimum ACL requiring a mask entry.
