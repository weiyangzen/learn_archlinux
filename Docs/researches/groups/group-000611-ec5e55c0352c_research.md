# Group Research Trace: group-000611-ec5e55c0352c

## Scope Summary
This group covers top-level metadata and build/configuration control files for `sources/base-system/attr`, including autotools bootstrap/configure inputs, symbol export policy, pkg-config template, and runtime xattr copy policy.

## Cross-File Integration Notes
- Build bootstrap path is `autogen.sh` -> generated autotools assets -> `configure.ac` -> `Makefile.am` includes submodule build fragments.
- ABI surface is constrained by `exports` and complemented by configure-time symver capability checks.
- Consumer integration path is exported via `libattr.pc` generated from `libattr.pc.in`.
- Runtime behavior for attribute copy semantics is policy-driven through `xattr.conf`.
- Submodule linkage in `.git` confirms this attr tree is managed by the superproject’s submodule metadata.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/attr/.git_research.md`
- `Docs/researches/sources/base-system/attr/.gitignore_research.md`
- `Docs/researches/sources/base-system/attr/Makefile.am_research.md`
- `Docs/researches/sources/base-system/attr/README_research.md`
- `Docs/researches/sources/base-system/attr/autogen.sh_research.md`
- `Docs/researches/sources/base-system/attr/configure.ac_research.md`
- `Docs/researches/sources/base-system/attr/exports_research.md`
- `Docs/researches/sources/base-system/attr/libattr.pc.in_research.md`
- `Docs/researches/sources/base-system/attr/xattr.conf_research.md`
