# Group Research: group-000600-14b259a9b7fa

## Scope summary
This group covers the ACL project `libmisc` helper layer and its build wiring. The files provide:
- Build composition (`Makemodule.am`) for `libmisc.la`.
- Reusable memory/line/text escaping utilities (`high_water_alloc`, `next_line`, `quote`, `unquote`).
- Token-to-UID/GID resolution against numeric parsing and NSS (`uid_gid_lookup`).
- Recursive filesystem walk framework with symlink and FD-budget controls (`walk_tree`).

Taken together, these components form low-level infrastructure used by higher ACL tools and libraries, especially around parsing, identity resolution, and recursive path processing.

## Cross-file integration notes
- `__acl_high_water_alloc` underpins both line ingestion (`__acl_next_line`) and quoting (`__acl_quote`) buffer growth strategy.
- `__acl_quote` and `__acl_unquote` are paired transformation utilities for safe reversible text representation.
- `walk_tree.c` is the most behaviorally complex unit and likely the highest-risk surface for recursion/symlink/FD edge cases.
- `Makemodule.am` is the inclusion gate: missing source entries there prevent helper availability at link time.

## Per-file research docs written
- `Docs/researches/sources/base-system/acl/libmisc/Makemodule.am_research.md`
- `Docs/researches/sources/base-system/acl/libmisc/high_water_alloc.c_research.md`
- `Docs/researches/sources/base-system/acl/libmisc/next_line.c_research.md`
- `Docs/researches/sources/base-system/acl/libmisc/quote.c_research.md`
- `Docs/researches/sources/base-system/acl/libmisc/uid_gid_lookup.c_research.md`
- `Docs/researches/sources/base-system/acl/libmisc/unquote.c_research.md`
- `Docs/researches/sources/base-system/acl/libmisc/walk_tree.c_research.md`
