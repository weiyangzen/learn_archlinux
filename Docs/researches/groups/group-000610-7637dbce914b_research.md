# Group Research: group-000610-7637dbce914b

## Scope summary
This group covers the `sources/base-system/acl/tools` CLI layer and supporting parser/sequence/apply components. Together these files define how ACL text is parsed (`parse`), represented (`sequence`), applied (`do_set`), displayed (`getfacl`), and alternatively manipulated with a legacy interface (`chacl`). `Makemodule.am` wires these units into the three tool binaries.

## Integration highlights
- `setfacl.c` is the orchestration/control plane.
- `do_set.c` is the mutation/data plane callback used by `walk_tree`.
- `parse.[ch]` and `sequence.[ch]` form the command IR pipeline.
- `getfacl.c` is both human display and backup-format emitter for restore compatibility.
- `user_group.[ch]` provides UID/GID name rendering abstraction.

## Per-file research docs
- `Docs/researches/sources/base-system/acl/tools/Makemodule.am_research.md`
- `Docs/researches/sources/base-system/acl/tools/chacl.c_research.md`
- `Docs/researches/sources/base-system/acl/tools/do_set.c_research.md`
- `Docs/researches/sources/base-system/acl/tools/do_set.h_research.md`
- `Docs/researches/sources/base-system/acl/tools/getfacl.c_research.md`
- `Docs/researches/sources/base-system/acl/tools/parse.c_research.md`
- `Docs/researches/sources/base-system/acl/tools/parse.h_research.md`
- `Docs/researches/sources/base-system/acl/tools/sequence.c_research.md`
- `Docs/researches/sources/base-system/acl/tools/sequence.h_research.md`
- `Docs/researches/sources/base-system/acl/tools/setfacl.c_research.md`
- `Docs/researches/sources/base-system/acl/tools/user_group.c_research.md`
- `Docs/researches/sources/base-system/acl/tools/user_group.h_research.md`

## Risk themes across group
- Strong dependence on global mutable options across translation units.
- Non-reentrant/static-buffer helper patterns in name/quote conversion paths.
- Option matrix complexity (POSIX mode, recursive traversal, restore semantics) increases behavioral testing surface.
