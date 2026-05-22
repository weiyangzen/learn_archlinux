# Group Research: `group-000603-7a67e7706d0c`

## Group Summary
This group covers ACL manpage documentation and its build manifest under `sources/base-system/acl/man/man1`. The set defines how manpages are packaged (`Makemodule.am`) and documents three CLI tools with complementary roles:
- `chacl`: compatibility-oriented ACL changer for IRIX/XFS users.
- `getfacl`: ACL inspection/export utility.
- `setfacl`: ACL modification/restore utility.

Common themes across the docs include ACL mask semantics, recursive traversal with symlink policy controls, and environment-driven POSIX-compat behavior via `POSIXLY_CORRECT`.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/acl/man/man1/Makemodule.am_research.md`
- `Docs/researches/sources/base-system/acl/man/man1/chacl.1_research.md`
- `Docs/researches/sources/base-system/acl/man/man1/getfacl.1_research.md`
- `Docs/researches/sources/base-system/acl/man/man1/setfacl.1_research.md`

## Integration Notes
- The manifest explicitly ships all three command docs, reflecting a mixed model of modern ACL tooling (`getfacl`/`setfacl`) plus legacy compatibility (`chacl`).
- `getfacl` output and `setfacl` input are intentionally interoperable, supporting scripted ACL cloning and restore workflows.
