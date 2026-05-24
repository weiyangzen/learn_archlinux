# Research: sources/virtualization-containers/qemu/util/yank.c

Source group: `group-037017-dc9fd6b6d1c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/util/yank.c`

### Purpose
Implements QEMU’s “yank” registry and QMP handlers: it tracks yankable instances (block node, chardev, migration), lets subsystems register/unregister callback functions, and executes callbacks when `qmp_yank` is invoked.

### Important symbols / configuration
- `YankInstanceEntry`: maps one `YankInstance` to a list of registered yank callbacks.
- `YankFuncAndParam`: stores `(YankFn *func, void *opaque)` callback records.
- `static QemuMutex yank_lock`: global lock protecting `yank_instance_list`; comment notes it must be held briefly because OOB-capable commands use it.
- `yank_instance_equal()`: type-aware equality for instance identity:
  - `BLOCK_NODE`: compares `node_name`
  - `CHARDEV`: compares `id`
  - `MIGRATION`: always equal (single logical instance)
- Core APIs:
  - `yank_register_instance()` / `yank_unregister_instance()`
  - `yank_register_function()` / `yank_unregister_function()`
  - `qmp_yank()` (execute callbacks)
  - `qmp_query_yank()` (enumerate registered instances)
- Init hook: constructor `yank_init()` initializes the mutex at load time.

### Dependencies
- QEMU infra: `qemu/thread.h`, `qemu/queue.h`, `qemu/lockable.h` (mutex, QLIST, lock guard).
- QAPI/QMP: `qapi/error.h`, `qapi/qapi-commands-yank.h`, `qapi/qapi-visit-yank.h`, `qapi/clone-visitor.h`.
- Memory/helpers via GLib (`g_new0`, `g_free`, `g_str_equal`).

### Integration role
Acts as a central coordination point between QMP management commands and lower-level components that expose “yank” behavior (e.g., forcibly breaking stuck I/O paths). Components register instances and callbacks; management tooling calls `yank`/`query-yank` through QMP.

### Risks / edge cases
- Lock is held while invoking callbacks in `qmp_yank()`. If callbacks block, take long, or re-enter yank APIs, this can hurt OOB responsiveness or deadlock risk.
- Heavy reliance on `assert()`/`abort()` for misuse (`missing entry`, `unregister missing func`), so programmer errors become hard failures.
- `qmp_query_yank()` prepends entries, so output order is reverse of internal traversal/insertion behavior.
- `MIGRATION` equality is unconditional true, enforcing single-instance semantics by type.

### Study notes
- Understand lifecycle contract: instance must be registered before function registration; instance unregistration requires empty callback list.
- `qmp_yank()` uses two passes: first validate all requested instances exist, then execute callbacks, preventing partial execution on missing instance errors.
- Cloning (`QAPI_CLONE`) is used on stored and returned instances, isolating internal state from caller-owned objects.

