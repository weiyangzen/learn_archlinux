# Research: `sources/base-system/acl/man/man1/setfacl.1`

## Purpose
Manual page for `setfacl`, the primary utility for setting/modifying/removing/restoring ACLs.

## Important Symbols / Config
- Main operation families:
  - Modify/remove entries: `-m`, `-M`, `-x`, `-X`
  - Replace ACL wholesale: `--set`, `--set-file`
  - Restore snapshot: `--restore={file|-}`
- ACL-shaping controls:
  - `-b` remove extended entries
  - `-k` remove default ACL
  - `-d` operate on default ACL
  - `-n/--no-mask` and `--mask` control mask recalculation
- Traversal/execution behavior:
  - `-R`, `-L`, `-P`, `--test`
  - explicit mutual exclusion notes with `--restore`.
- ACL entry grammar documented for `user/group/mask/other` and `default:` prefixes.
- Environment sensitivity: `POSIXLY_CORRECT` disables non-standard options and relaxes `-x`/`-X` parsing rules.

## Dependencies
- ACL-enabled filesystem semantics; fallback behavior on non-ACL filesystems maps as closely as possible to mode bits and returns non-zero on mismatch.
- Tight workflow dependency with `getfacl(1)` format for import/restore compatibility.
- Permission model relies on file ownership or `CAP_FOWNER` capability.

## Integration Role
- Authoritative ACL mutation tool in the ACL utilities suite.
- Supports both targeted edits and full subtree permission restoration, enabling backup/recovery and policy rollout patterns.

## Risks
- Destructive potential with `--set`, `-b`, `-k`, and recursive flags if target scope is wrong.
- Mask auto-recalculation can produce surprising effective rights unless `-n`/`--mask` is chosen intentionally.
- On non-ACL filesystems, partial projection to mode bits may not preserve intended fine-grained policy.
- `--restore` can reset owner/group and special bits when comments are present, increasing blast radius.

## Study Notes
- Man page includes validation invariants for ACL structure and auto-created entries; useful when debugging malformed ACL specs.
- Examples demonstrate canonical pipe workflow: `getfacl file1 | setfacl --set-file=- file2`.
