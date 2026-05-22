# Group Research Trace: group-000596-1a46f0a7801d

## Scope Summary
Processed 9 manifest files under `sources/base-system/acl/doc/`, covering: project change history, dual-license legal texts, GNU install guidance, automake doc-distribution metadata, TODO notes, extension API docs, internal `libacl` design notes, and a legacy ACL manpage.

## Group-Level Observations
- Documentation set mixes normative artifacts (licenses, install conventions) with historical/developer notes (`CHANGES`, `libacl.txt`, `old-acl.5`, `TODO`).
- ACL behavior-sensitive topics recurring across files: mask/effective permissions, ACL-text roundtrip reliability, symlink traversal, restore/ownership semantics, and portability boundaries.
- Licensing is explicitly mixed GPL-2 and LGPL-2.1; per-file annotation remains essential for compliance.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/acl/doc/CHANGES_research.md`
- `Docs/researches/sources/base-system/acl/doc/COPYING_research.md`
- `Docs/researches/sources/base-system/acl/doc/COPYING.LGPL_research.md`
- `Docs/researches/sources/base-system/acl/doc/INSTALL_research.md`
- `Docs/researches/sources/base-system/acl/doc/Makemodule.am_research.md`
- `Docs/researches/sources/base-system/acl/doc/TODO_research.md`
- `Docs/researches/sources/base-system/acl/doc/extensions.txt_research.md`
- `Docs/researches/sources/base-system/acl/doc/libacl.txt_research.md`
- `Docs/researches/sources/base-system/acl/doc/old-acl.5_research.md`
