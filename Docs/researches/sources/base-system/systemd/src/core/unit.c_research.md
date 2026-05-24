# Research: sources/base-system/systemd/src/core/unit.c

Source group: `group-008621-a1a64a9fd711`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/core/unit.c`

**Purpose**
- Central generic implementation of systemd `Unit` behavior shared by all unit types (`service`, `socket`, `mount`, etc.).
- Owns lifecycle primitives: creation, naming/aliasing, loading, start/stop/reload, state notification, GC, cleanup, dependency graph updates, runtime/export metadata, and process/cgroup control.
- Bridges type-specific behavior through `UnitVTable` callbacks while enforcing common invariants.

**Important Symbols / Configuration**
- `unit_vtable[_UNIT_TYPE_MAX]`: dispatch table binding each unit type to its ops.
- Lifecycle core: `unit_new`, `unit_add_name`, `unit_load`, `unit_start`, `unit_stop`, `unit_reload`, `unit_free`, `unit_notify`.
- Dependency core: `unit_add_dependency*`, `unit_remove_dependencies`, `unit_merge*`, `unit_has_dependency`, transitive/set helpers.
- Queueing primitives: `unit_add_to_*_queue` / `unit_submit_to_*_queue` for load, dbus, gc, cleanup, stop-when-unneeded, uphold, bound, release-resources.
- Context patching/validation: `unit_patch_contexts`, `unit_verify_contexts`, `unit_add_exec_dependencies`, `unit_add_mount_dependencies`, `unit_add_slice_dependencies`.
- Process/cgroup handling: `unit_kill`, `unit_kill_context`, `unit_watch_pidref`, `unit_prepare_exec`, `unit_setup_exec_runtime`, `unit_setup_cgroup_runtime`.
- Export/log plumbing: `unit_export_state_files`, invocation/log-level symlink exports, `unit_log_resources`.
- Constants: “mentionworthy/noticeworthy” thresholds for CPU/memory/IO/IP logging.
- Runtime/env toggles: `SYSTEMD_SUPPORT_<TYPE>` in `unit_type_supported()`, `SYSTEMD_UNIT_PATH` via `setenv_unit_path()`.

**Dependencies**
- Heavy coupling to `Manager`, `Job`, dependency hashmaps/sets, cgroup/exec/kill contexts, and unit-type-specific vtables.
- Uses sd-bus/sd-event/sd-id128/sd-varlink APIs for IPC, job signaling, and async bus-name tracking.
- Uses filesystem helpers for transient units/drop-ins and `/run/systemd/units/*` exports.
- Uses cgroup/quota/netfilter helpers for resource accounting, quota stats, kill traversal, and nft set updates.

**Integration Role**
- Acts as the core “unit kernel” under PID 1 (and user manager): manager/event loop and unit-type modules call into this file for almost all cross-cutting behaviors.
- Normalizes behavior across types (state machine, dependency semantics, queueing, logging), while deferring type-specific logic via vtable hooks.

**Risks / Sharp Edges**
- Complex state transitions and queue flags can regress subtly (unexpected job completion, missed queue insertion/removal).
- Dependency mutation/merge has partial rollback patterns; failures can leave conservative-but-changed reservation state.
- Many paths assume strict ownership discipline (`TAKE_PTR`, hashmap/set moves); easy source of leaks/UAF if changed carelessly.
- Start/stop/reload semantics depend on fine-grained return codes (`-EAGAIN`, `-EALREADY`, `-ENOEXEC`, etc.); caller behavior can break if altered.
- PrivateTmp and mount dependency patching logic is nuanced, especially with `DefaultDependencies=no` and rootfs options.
- Export/unlink path names must stay consistent; mismatch would leave stale runtime metadata files.

**Study Notes**
- Read in this order for comprehension: naming/loading (`unit_add_name`/`unit_load`) -> dependency add/remove/merge -> state transitions (`unit_notify`) -> execution/cgroup prep -> cleanup/GC.
- Track three axes together: `load_state`, `active_state`, and queued jobs; most correctness issues come from their interaction.
- For behavior changes, validate both system and user managers (`MANAGER_IS_SYSTEM` branches are frequent).

