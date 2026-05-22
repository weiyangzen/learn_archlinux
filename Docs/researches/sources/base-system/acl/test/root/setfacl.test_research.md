# Research: sources/base-system/acl/test/root/setfacl.test

## Purpose
Root-only functional test suite for `setfacl` operations, covering ACL entry add/remove/update behavior, mask recalculation rules, default ACL constraints, and representative error handling.

## Important Symbols / Config
- Preconditions: ACL-capable filesystem, `require_root`.
- Setup identities: directory/file owned by `bin:bin`, operations run under `su bin` + `sg bin`.
- ACL mutation coverage:
  - mask-only edits (`setfacl -m m:- g`, `setfacl -x m g`)
  - named user entries (`u:daemon`, `u:root`) and base entries (`u::`, `g::`, `o::`)
  - combined updates with and without explicit mask.
- Validation uses `getfacl g` snapshots including `#effective:` comments.
- Negative-path checks:
  - malformed removal target (`--test -x u:`)
  - invalid subject (`--test -x u:x`)
  - default ACL on non-directory (`-m d:u:root:rwx g`).
- Mask recalculation section:
  - `--test -m ...` auto-inserts mask when omitted.
  - explicit mask (`m::---`) suppresses recalculation.
  - same logic verified for default ACLs with `-d`.

## Dependencies
- ACL tools: `setfacl`, `getfacl`.
- Shell/core tools: `mkdir`, `touch`, `rm`, `ls`, `awk`, `sed`, `su`, `sg`.
- Test harness parser for stdout/stderr assertions.

## Integration Role
Serves as direct CLI-contract verification for `setfacl`, ensuring both successful transformations and user-facing diagnostics stay stable.

## Risks
- Exact diagnostic string matching can break with upstream wording changes.
- Depends on presence/configuration of `bin` and `daemon` accounts.
- Includes two bare `setfacl --test ...` lines without assertion markers; interpretation depends on harness parsing behavior.

## Study Notes
- Distinguishes effective permissions from stored entries, emphasizing mask semantics.
- Good reference for expected `setfacl --test` output formats in automation.
