# Research: sources/base-system/btrfs-progs/kernel-lib/list.h

## Purpose
Provides the full Linux-style intrusive linked list API for userspace btrfs-progs: doubly-linked `list_head`, hash list (`hlist`), mutation helpers, and iteration macros.

## Important symbols/config
- Core structs: `struct list_head`, `struct hlist_head`, `struct hlist_node`.
- Initialization/macros: `LIST_HEAD_INIT`, `LIST_HEAD`, `INIT_LIST_HEAD`, `INIT_HLIST_*`.
- Core operations: `list_add`, `list_add_tail`, `list_del`, `list_move`, `list_splice*`, `list_cut_*`, `list_rotate_*`.
- Query helpers: `list_empty`, `list_is_singular`, `list_is_first/last/head`.
- Safe/typed iteration macros: `list_for_each_entry*`, `hlist_for_each_entry*`.
- Debug/poisoning: `LIST_POISON1/2`, optional `CONFIG_DEBUG_LIST` validation hooks.

## Dependencies
- `kerncompat.h` for `READ_ONCE`, `WRITE_ONCE`, `container_of` and compiler helpers.
- `stddef.h`, `stdbool.h`.

## Integration role
Foundational container primitive used widely in btrfs-progs subsystems where embedded-node intrusive lists are preferred for low overhead and kernel API parity.

## Risks
- Incorrect node lifetime or double-delete can corrupt lists; poison values only help detection in some builds.
- Most APIs are not thread-safe by themselves.
- Large macro surface can hide misuse (wrong `member`, invalid cursor progression).

## Study notes
This is mostly a direct kernel-port utility header. For maintenance, focus on semantics of `*_safe` iterators and careful use of `list_del_init` vs `list_del`.
