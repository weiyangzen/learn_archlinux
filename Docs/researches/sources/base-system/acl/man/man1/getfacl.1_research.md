# Research: `sources/base-system/acl/man/man1/getfacl.1`

## Purpose
Manual page for `getfacl`, which reads and prints access/default ACLs for files and directories.

## Important Symbols / Config
- Core CLI shape: `getfacl [options] file ...` and stdin file-list mode via `-`.
- Key options:
  - Scope/filter: `-a/--access`, `-d/--default`, `-s/--skip-base`
  - Output style: `-c/--omit-header`, `-e/--all-effective`, `-E/--no-effective`, `-t/--tabular`, `-n/--numeric`, `-p/--absolute-names`
  - Traversal: `-R`, `-L`, `-P`
- Output schema details:
  - Header comments `# file`, `# owner`, `# group`, optional `# flags`
  - Base ACL entries (`user::`, `group::`, `other::`), named entries, `mask::`, optional `default:*` entries.
- Environment sensitivity: `POSIXLY_CORRECT` alters defaults (notably ACL/default-ACL output behavior and flags comment generation).

## Dependencies
- ACL-capable filesystem and kernel/userland ACL interfaces.
- Pairing with `setfacl(1)`; output is designed for round-trip ingestion.

## Integration Role
- Primary ACL inspection/export utility.
- Serves as backup/transfer source format for ACL restoration workflows (`getfacl` output piped to `setfacl`).

## Risks
- Interpretation risk: effective rights comments can differ from nominal entry perms due to mask; operators may misread access if mask semantics are ignored.
- Recursive traversal semantics with symlinks (`-L` vs `-P`) can cause unintended coverage in audits/scripts.
- `POSIXLY_CORRECT` changes defaults, which can break automation expecting GNU-style default output.

## Study Notes
- The man page explicitly documents machine-usable output conventions, making it useful for tooling design.
- Default ACL presence only applies to directories; regular files never carry default ACLs.
