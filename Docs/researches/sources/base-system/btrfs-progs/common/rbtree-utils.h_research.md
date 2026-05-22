# Research: sources/base-system/btrfs-progs/common/rbtree-utils.h

- Purpose: Declares generic rb-tree callback types and helper APIs.
- Important symbols/config: `rb_compare_nodes`, `rb_compare_keys`, `rb_free_node`, `FREE_RB_BASED_TREE` helper macro.
- Dependencies: Forward-declared rb structs to reduce include overhead.
- Integration role: Shared abstraction for implementing tree-backed containers.
- Risks: Macro-generated free wrappers can obscure call sites if overused without naming discipline.
- Study notes: Interface is intentionally simple and reusable across unrelated tree payload types.
