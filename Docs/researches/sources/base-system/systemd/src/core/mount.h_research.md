# Research: sources/base-system/systemd/src/core/mount.h

Source group: `group-008617-214cbe5c1068`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/core/mount.c`

**Purpose**
Implements systemd’s `.mount` unit runtime: load/verify mount units, derive dependencies, execute mount/umount/remount commands, reconcile state with `/proc/self/mountinfo`, and expose behavior via `UnitVTable`.

**Important symbols and configuration**
- State machine:
  - `MountState` transitions via `mount_set_state()`, `mount_enter_mounting()`, `mount_enter_unmounting()`, `mount_enter_remounting()`, `mount_enter_dead()`, `mount_enter_mounted()`, `mount_enter_signal()`.
  - `state_translation_table` maps mount substates to generic `UnitActiveState`.
- Process/timer control:
  - `mount_spawn()` runs `mount`/`umount` commands, arms timeout, watches PID.
  - `mount_dispatch_timer()` handles timeout escalation (TERM/KILL paths).
  - `mount_sigchld_event()` finalizes results and post-exec transitions.
- Mount parameter sources:
  - Fragment (`Where=`, `What=`, etc.) vs kernel-observed (`/proc/self/mountinfo`) via `get_mount_parameters*()`.
- Dependency synthesis:
  - `mount_add_device_dependencies()`, `mount_add_mount_dependencies()`, `mount_add_default_*dependencies()`.
  - Handles `BindsTo=` vs `Requires=` based on `x-systemd.device-bound=`.
  - Network classification via `_netdev`/fstype.
- Option handling:
  - Filters `nofail/fail/noauto/auto` before command line.
  - Supports `x-systemd.graceful-option=` with fs capability probing.
- Runtime tuning knobs:
  - `SYSTEMD_DEFAULT_MOUNT_RATE_LIMIT_INTERVAL_SEC`
  - `SYSTEMD_DEFAULT_MOUNT_RATE_LIMIT_BURST`
- Libmount path (`#if HAVE_LIBMOUNT`):
  - Monitor kernel/userspace mount events, rescan and reconcile units on change.

**Dependencies**
- Internal systemd core: `unit.*`, `manager.*`, `device.*`, `execute.*`, cgroup/kill contexts, serialization, dbus hooks (`bus_mount_*`).
- Filesystem/mount helpers: `fstab-util`, `mount-util`, `libmount-util`, mountpoint/path utils.
- External tools: `MOUNT_PATH` and `UMOUNT_PATH` executables.
- Event loop: `sd-event` IO + timer sources.

**Integration role**
- Registered as `mount_vtable`, wiring mount behavior into the generic unit engine (load/start/stop/reload/clean/serialize/enumerate/supported).
- Bridges declarative unit config and observed kernel mount reality; keeps unit state synchronized with live mount table.
- Feeds dependency graph updates to manager when mount table changes dynamically.

**Risks / edge cases**
- High state complexity with many race-sensitive paths (especially SIGCHLD vs mountinfo ordering).
- Dual source of truth (unit fragment vs mountinfo) can cause subtle transition corner cases.
- Unmount retries capped by `RETRY_UMOUNT_MAX` (32); stacked mounts beyond this remain mounted.
- Behavior varies with `HAVE_LIBMOUNT`; without it, live tracking is limited.
- Potential observability issue: `mount_sigchld_event()` clears `control_command_id` before logging command name, which may degrade exit logs.
- Uses external `mount/umount`; semantics can vary across environments/filesystems.

**Study notes**
- Read in this order for comprehension: lifecycle (`mount_load/start/stop/reload`) -> transition helpers (`mount_enter_*`) -> reconciliation (`mount_process_proc_self_mountinfo`) -> dependency builders.
- Focus on how `from_proc_self_mountinfo` changes semantics for final state selection and dependency masks.

---

## `sources/base-system/systemd/src/core/mount.h`

**Purpose**
Declares mount-unit data model, enums, and public interfaces used by core/systemd mount management.

**Important symbols and configuration**
- `MountExecCommand`: `MOUNT`, `UNMOUNT`, `REMOUNT`.
- `MountResult`: success/failure taxonomy (timeout, exit-code, signal, protocol, etc.).
- `MountParameters`: `{ what, options, fstype }` for both fragment and mountinfo sources.
- `MountProcFlags`: per-scan reconciliation markers (`IS_MOUNTED`, `JUST_MOUNTED`, `JUST_CHANGED`).
- `struct Mount`:
  - Embeds `Unit meta`.
  - Tracks source provenance (`from_fragment`, `from_proc_self_mountinfo`).
  - Stores exec/kill/cgroup contexts, runtime handles, state/deserialized state, control PID/command, timer source, retry counter.

**Dependencies**
- Core headers: `unit.h`, `execute.h`, `kill.h`, `cgroup.h`, `pidref.h`, forward manager types.
- String-table plumbing for command/result string conversion.

**Integration role**
- Defines the ABI contract between mount implementation and the broader unit framework.
- Exposes `mount_vtable` and helper accessors (`mount_get_*_escaped`, `mount_get_fstype`) for status/DBus/reporting paths.

**Risks / notes**
- Header declares `mount_fd_event(Manager *m, int events)` but this symbol is not present in the shown `mount.c`; verify whether implemented elsewhere or stale declaration.
- Bitfields and dual-parameter storage are compact but easy to misuse without strict state/source discipline.

**Study notes**
- Treat this header as the map for `mount.c`: every state/result/proc flag is actively used in transition/reconciliation logic.
- Track `control_command_id` + `control_pid` fields when debugging stuck mount jobs.

