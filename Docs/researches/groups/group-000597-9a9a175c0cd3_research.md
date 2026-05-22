# Group Research: group-000597-9a9a175c0cd3

## Scope Summary
This group covers the `sources/base-system/acl/examples` subtree, containing small C examples and lightweight build/distribution metadata for learning `libacl` usage.

## Cross-File Observations
- `Makefile` supports local compilation of four CLI utilities against `libacl`.
- `Makemodule.am` ensures example assets are shipped in source distributions.
- `README` provides minimal onboarding (`make` after ACL library installation).
- Runtime examples split by operation style:
  - Raw ACL API flows: `get-acl.c`, `set-acl.c`, `copy-acl.c`.
  - Higher-level helper API flow: `copyperm.c` via `perm_copy_file()`.
- Error handling is simple and per-operation; batch commands can complete with partial failure.

## Primary Risks Across Group
- Default ACL handling assumes availability and can produce errors in common edge cases.
- Tools are demonstration-grade: no transaction semantics, limited diagnostics, and portability assumptions around headers/libs.
- Packaging and local build paths are separate, which can hide drift if examples change.

## Per-File Research Docs
- `Docs/researches/sources/base-system/acl/examples/Makefile_research.md`
- `Docs/researches/sources/base-system/acl/examples/Makemodule.am_research.md`
- `Docs/researches/sources/base-system/acl/examples/README_research.md`
- `Docs/researches/sources/base-system/acl/examples/copy-acl.c_research.md`
- `Docs/researches/sources/base-system/acl/examples/copyperm.c_research.md`
- `Docs/researches/sources/base-system/acl/examples/get-acl.c_research.md`
- `Docs/researches/sources/base-system/acl/examples/set-acl.c_research.md`
