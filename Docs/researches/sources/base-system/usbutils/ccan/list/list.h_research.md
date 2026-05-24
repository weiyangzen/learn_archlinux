# Research: sources/base-system/usbutils/ccan/list/list.h

Source group: `group-009215-4013fc0628bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/usbutils/ccan/list/list.h`

**Purpose**
- Header-only core of CCAN doubly linked list utilities used by embedding `struct list_node` inside user structs.
- Provides initialization, insertion/removal, traversal, splice/append/prepend, and typed container conversion helpers.

**Important symbols / configuration**
- `struct list_node`, `struct list_head`: intrusive list node and sentinel head.
- `LIST_HEAD_INIT`, `LIST_HEAD`, `list_head_init`, `list_node_init`: empty-list and node self-init patterns.
- Mutation ops: `list_add`, `list_add_tail`, `list_add_before`, `list_add_after`, `list_del`, `list_del_init`, `list_swap`, `list_del_from`.
- Access/traversal: `list_top`, `list_tail`, `list_pop`, `list_next`, `list_prev`, `list_for_each*` and `*_safe*` variants.
- Offset/opaque traversal layer: `list_for_each_off*`, `list_node_to_off_`, `list_node_from_off_`, `list_off_`, `list_off_var_`.
- Debug toggle: `CCAN_LIST_DEBUG` enables `list_check`/`list_check_node` validation and poison-on-delete (`next/prev = NULL`).

**Dependencies**
- `../str/str.h` for `stringify` used in `LIST_LOC`.
- `../container_of/container_of.h` for `container_of`/offset math.
- `../check_type/check_type.h` for compile-time member type checks.
- `<stdbool.h>`, `<assert.h>` from libc.
- `list_check` and `list_check_node` are declared here but expected to be defined elsewhere (likely companion `.c`).

**Integration role**
- Foundational utility likely reused broadly in usbutils/ccan components for lightweight intrusive lists without allocation policy.
- Debug-location plumbing (`LIST_LOC`) improves diagnostics by tagging call sites.
- Supports both strongly typed usage (`list_for_each`) and low-level opaque-memory workflows (`*_off` macros), making it adaptable across modules.

**Risks / gotchas**
- Not thread-safe; callers must provide synchronization for concurrent mutation/iteration.
- `list_del` leaves node undefined in non-debug builds; double-delete/use-after-delete can silently corrupt lists unless `list_del_init` is used.
- Macros evaluate some arguments multiple times (`list_for_each` docs warn about `h`), so side-effect expressions are unsafe.
- `list_empty_nocheck` intentionally allows racing reads and can return transiently wrong results.
- `list_for_each_off*` is powerful but unsafe with wrong offsets/types (explicitly documented as caveat emptor).
- `list_head_off` macro appears to reference `list_head_off((h),(off))` (2-arg symbol) not defined in this header; verify companion definitions before use.

**Study notes**
- Sentinel-head design (`head.n` points to itself when empty) enables O(1) insert/delete at both ends and simple emptiness check.
- Good audit targets in downstream code: correct use of `*_safe` loops during deletion, `list_del_init` when nodes can be removed repeatedly, and avoidance of side effects in macro arguments.
- For debugging memory corruption, compile with `CCAN_LIST_DEBUG` to activate integrity checks and poison behavior.

