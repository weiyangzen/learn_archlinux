# Research: sources/base-system/systemd/src/machine/machine-varlink.c

Source group: `group-008726-50c229d676e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/machine/image-dbus.c`
- **Purpose**: D-Bus surface for `org.freedesktop.machine1.Image` objects (properties + mutating/query methods).
- **Key symbols**: `image_vtable`, `image_object`, method handlers `bus_image_method_*`, path helpers `image_object_find()`, `image_bus_path()`, `image_node_enumerator()`.
- **Behavior**:
  - Mutations (`Remove`, `Clone`) run async in forked children, with `operation_new_with_bus_reply()` tracking completion via errno pipe.
  - `Rename`, `MarkReadOnly`, `SetLimit` are synchronous.
  - Metadata getters lazy-load via `image_read_metadata()` when `metadata_valid` is false.
- **Dependencies**: polkit (`bus_verify_polkit_async*`), image ops (`image_remove/clone/read_only/set_limit`), manager cache (`manager_acquire_image`, `rename_image_and_update_cache`), operation framework.
- **Integration role**: Bridges manager/image internals into object-path-addressable D-Bus API under `/org/freedesktop/machine1/image/...`.
- **Risks/notes**:
  - Operation cap (`OPERATIONS_MAX`) can reject valid client requests under load.
  - Auth detail key typo in `SetLimit` uses `"machine"` for image context.
  - `GetMachineID` returns empty byte array for null ID, which clients must treat as “unset”.

## `sources/base-system/systemd/src/machine/image-dbus.h`
- **Purpose**: Public declarations for image D-Bus object implementation and handlers.
- **Key symbols**: `extern const BusObjectImplementation image_object;`, `image_bus_path()`, `bus_image_method_*`.
- **Dependencies**: forward declarations from `machine-forward.h`.
- **Integration role**: Shared contract used by machined registration/routing code.
- **Risks/notes**: Thin header; correctness is mainly in `.c` implementation.

## `sources/base-system/systemd/src/machine/image-varlink.c`
- **Purpose**: Varlink API handlers for image lifecycle and pool management.
- **Key symbols**: `vl_method_update_image`, `vl_method_clone_image`, `vl_method_remove_image`, `vl_method_set_pool_limit`, `vl_method_clean_pool`, `clean_pool_done`.
- **Behavior**:
  - JSON dispatch tables define schema and validation.
  - Clone/remove are async forked operations (`operation_new_with_varlink_reply`).
  - `cleanPool` streams multi-reply output (`SD_VARLINK_METHOD_MORE`) from tmp-file results.
- **Dependencies**: varlink/polkit async auth, image core ops, operation subsystem, `clean_pool_read_*` helpers from `image.c`.
- **Integration role**: Non-D-Bus control plane for same image management domain.
- **Risks/notes**:
  - `update_image` intentionally accumulates and delays some failures (`RET_GATHER`) after partial updates.
  - Async + streaming paths rely on correct temp-file protocol; corruption yields opaque errors.
  - Error namespace mixes constants and literal strings (`io.systemd.MachineImage.*`).

## `sources/base-system/systemd/src/machine/image-varlink.h`
- **Purpose**: Varlink image error IDs and handler prototypes.
- **Key symbols**: `VARLINK_ERROR_MACHINE_IMAGE_*`, `vl_method_*`.
- **Integration role**: Shared constants for consistent varlink error mapping.
- **Risks/notes**: Naming consistency matters for client compatibility.

## `sources/base-system/systemd/src/machine/image.c`
- **Purpose**: Core async “clean image pool” operation plumbing and result parsing.
- **Key symbols**: `image_clean_pool_operation()`, `clean_pool_read_first_entry()`, `clean_pool_read_next_entry()`, `image_clean_pool_mode_table`.
- **Behavior**:
  - Forked worker discovers images, filters vendor/host/hidden rules, removes candidates.
  - Writes structured result into tmpfile: success flag, then `(name\0, usage_exclusive)` records; on failure rewrites file with failed image name.
- **Dependencies**: image discovery/removal, tmpfile utils, operation framework, process/pidref helpers.
- **Integration role**: Backend used by varlink clean-pool method to support long-running cleanups and incremental reporting.
- **Risks/notes**:
  - File-format contract is ad hoc binary and tightly coupled to parser functions.
  - Failure path tries to preserve original errno over tmpfile rewrite failures, which is good but can hide secondary corruption.

## `sources/base-system/systemd/src/machine/image.h`
- **Purpose**: Declares image pool clean modes and helper APIs.
- **Key symbols**: `ImageCleanPoolMode`, `image_clean_pool_operation()`, `clean_pool_read_first_entry()`, `clean_pool_read_next_entry()`.
- **Integration role**: Interface between varlink handlers and core image cleanup logic.
- **Risks/notes**: Enum/string-table mapping must stay aligned with wire values (`all`, `hidden`).

## `sources/base-system/systemd/src/machine/machine-dbus.c`
- **Purpose**: D-Bus API for `org.freedesktop.machine1.Machine` object lifecycle, control, shell/pty access, copy, mount, metadata queries.
- **Key symbols**: `machine_vtable`, `machine_object`, `bus_machine_method_*`, `machine_object_find()`, `machine_send_signal()`, `machine_send_create_reply()`.
- **Behavior**:
  - Extensive polkit gating, often with owner-aware `_full` variants.
  - Methods return FDs (`OpenPTY`, `OpenLogin`, `OpenRootDirectory`) and structured arrays/maps (`GetAddresses`, `GetOSRelease`).
  - Copy operations are async via `machine_copy_from_to_operation()` + operation reply attachment.
- **Dependencies**: machine core (`machine_*`), namespace/mount/copy helpers, polkit, bus object framework.
- **Integration role**: Primary D-Bus control interface exposed by machined for machine instances.
- **Risks/notes**:
  - Security-sensitive checks around root user namespace shelling are subtle and easy to regress.
  - Path validation is strict for mount/copy but correctness depends on deeper namespace behavior.
  - Async operation count limit can throttle heavy automation.

## `sources/base-system/systemd/src/machine/machine-dbus.h`
- **Purpose**: D-Bus machine API declarations + public copy-flag ABI.
- **Key symbols**: `MachineCopyFlags` (`MACHINE_COPY_REPLACE`), `machine_object`, handler prototypes, signal/reply helpers.
- **Integration role**: Stable header boundary for machine D-Bus implementation users.
- **Risks/notes**: Flag bits are public API (“do not change”), so backward compatibility is strict.

## `sources/base-system/systemd/src/machine/machine-forward.h`
- **Purpose**: Forward declarations to reduce include coupling.
- **Key symbols**: `Machine`, `Manager`, `Operation`.
- **Integration role**: Shared lightweight include for headers needing type references only.
- **Risks/notes**: Minimal; mostly compile-time hygiene.

## `sources/base-system/systemd/src/machine/machine-varlink.c`
- **Purpose**: Varlink equivalent of machine management API (register, terminate, kill, open tty/login/shell, map uid/gid, bind mount, copy, open root dir).
- **Key symbols**: `vl_method_register`, `lookup_machine_by_name_or_pidref`, `vl_method_open`, `vl_method_map_from/to`, `vl_method_bind_mount`, `vl_method_copy_internal`.
- **Behavior**:
  - Uses rich JSON dispatch/validation, including dual lookup modes (`name` or `pid` with optional automatic peer PID).
  - Polkit checks mirror D-Bus policy intent.
  - FD return paths use `sd_varlink_push_fd` with index in JSON payload.
- **Dependencies**: machine core ops, varlink/polkit, pidref utilities, namespace/mount/copy modules.
- **Integration role**: Alternative protocol frontend for machined, sharing core logic with D-Bus backend.
- **Risks/notes**:
  - Complex parameter structs and cleanup handlers increase maintenance surface.
  - Security checks for namespace shell access are duplicated logic; drift risk vs D-Bus path.
  - Mapping APIs can return “different machines for uid/gid” conflict; clients must handle this explicitly.

## `sources/base-system/systemd/src/machine/machine-varlink.h`
- **Purpose**: Varlink machine error constants, lookup macro for dispatch tables, and method prototypes.
- **Key symbols**: `VARLINK_ERROR_MACHINE_*`, `VARLINK_DISPATCH_MACHINE_LOOKUP_FIELDS(t)`.
- **Integration role**: Shared varlink contract for machine API handlers.
- **Risks/notes**: Macro-based field expansion is concise but can obscure dispatch layout during review.

## `sources/base-system/systemd/src/machine/machine.c`
- **Purpose**: Core machine object lifecycle/state persistence, scope/cgroup integration, process tracking, namespace-based operations, UID/GID mapping logic.
- **Key symbols**:
  - Lifecycle: `machine_new/link/free/start/stop/finalize/save/load`.
  - Process/state tracking: `machine_watch_pidfd`, `machine_watch_cgroup`, `machine_may_gc`.
  - Runtime ops: `machine_kill`, `machine_openpt`, `machine_start_getty/shell`, `machine_copy_from_to_operation`, `machine_open_root_directory`.
  - UID/GID mapping: `machine_get_uid_shift`, `machine_owns_uid/gid`, `machine_translate_uid/gid`.
- **Dependencies**: systemd bus/event/cgroup APIs, namespace/process helpers, copy/mount utilities, filesystem/state-file helpers.
- **Integration role**: Central business logic called by both D-Bus and varlink handlers.
- **Risks/notes**:
  - Many privilege/namespace transitions (`namespace_fork`, `setns`, fd passing) are correctness- and security-critical.
  - State file is “private data” but still parsed; malformed or stale fields can cause partial state degradation.
  - UID/GID map handling intentionally rejects complex mappings (`-ENXIO`), limiting feature support to simpler setups.

## `sources/base-system/systemd/src/machine/machine.h`
- **Purpose**: Core machine model/types and public APIs for machined internals.
- **Key symbols**: `Machine` struct, enums (`MachineState`, `MachineClass`, `KillWhom`, `AcquireMetadata`), API declarations for lifecycle/control/mapping/copy/open operations.
- **Configuration/contracts**:
  - `MACHINE_CLASS_CAN_REGISTER` restricts registration classes.
  - `machine_default_shell_path()` fixed to `/bin/sh`.
- **Integration role**: Canonical interface shared across D-Bus, varlink, manager, and operation code.
- **Risks/notes**:
  - `Machine` packs many mutable runtime fields; invariants are distributed across implementation files.
  - Comments explicitly warn `root_directory` is untrusted informational input from callers.

