# Research: sources/base-system/systemd/src/core/dbus-service.c

Source group: `group-008608-67bc9f025d29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/core/dbus-manager.c`
- **Purpose**: Implements most of `org.freedesktop.systemd1.Manager` D-Bus API for PID1/user manager: properties, methods, signals, authorization gates, and argument validation.
- **Important symbols/config**:  
  `bus_manager_vtable`, `bus_manager_log_control_vtable`; helpers like `method_generic_unit_operation()`, `list_units_filtered()`, `dump_impl()`, `method_enable_unit_files_generic()` / `method_disable_unit_files_generic()`, `reply_install_changes_and_free()`.  
  Manager objectives set via `m->objective` (`MANAGER_RELOAD`, `REEXECUTE`, `REBOOT`, etc.).  
  Rate limits: `m->dump_ratelimit`, `m->reload_reexec_ratelimit`.  
  Limit guards: `MANAGER_MAX_STATES_PER_CALL`, `MANAGER_MAX_PATTERNS_PER_CALL`, `ENVIRONMENT_ASSIGNMENTS_MAX`.
- **Dependencies**: Heavy coupling to `manager.*`, `unit/job/service/scope` D-Bus helpers, SELinux checks (`mac_selinux_*`), polkit async verification (`bus_verify_*_async`), unit-file install layer (`unit_file_*`, `InstallChange`), sd-bus APIs, watchdog/virt/dynamic-user subsystems.
- **Integration role**: Central RPC boundary between external clients (`systemctl`, other callers) and internal manager actions; routes per-unit calls to type-specific handlers and emits global lifecycle signals (`StartupFinished`, `Reloading`, `UnitFilesChanged`, property-changed).
- **Risks/edge cases**:  
  Async auth paths return `1` and rely on callback reinvocation correctness.  
  Large API surface increases inconsistency risk across legacy/new methods and flags variants.  
  Path/string/flag validation is strict but distributed; future additions can miss checks.  
  Sensitive operations rely on layered SELinux + polkit + capability/ratelimit logic; policy mismatch can be subtle.
- **Study notes**: Start from `bus_manager_vtable` to map method/property names to handlers; then trace shared helpers (`method_generic_unit_operation`, install change pipeline, dump ratelimit path) since most behavior funnels through them.

---

### `sources/base-system/systemd/src/core/dbus-manager.h`
- **Purpose**: Public declarations for manager D-Bus vtables, manager signal helpers, and exported enum-property getter functions.
- **Important symbols/config**: `bus_manager_vtable`, `bus_manager_log_control_vtable`, `bus_manager_send_finished()`, `bus_manager_send_reloading()`, `bus_manager_send_change_signal()`, `bus_property_get_oom_policy()`, `bus_property_get_emergency_action()`.
- **Dependencies**: `sd-bus-vtable.h`, forward declarations from `core-forward.h`.
- **Integration role**: Interface contract used by core manager and unit-type modules (e.g., scope/service files include it for shared property getters).
- **Risks**: Minimal; mismatch risk if declarations drift from implementation.

---

### `sources/base-system/systemd/src/core/dbus-mount.c`
- **Purpose**: D-Bus interface for `Mount` units: property export and transient property mutation.
- **Important symbols/config**: `bus_mount_vtable`; property getters for escaped `Where/What/Options`; transient setter `bus_mount_set_transient_property()` handles `What/Type/Options/TimeoutUSec/DirectoryMode/...`.
- **Dependencies**: mount helpers (`mount_get_*_escaped`, fstab path resolution), generic transient setters, cgroup/exec/kill property setters.
- **Integration role**: Lets transient mount units be configured at runtime, while sharing common cgroup/exec/kill handling with other unit types.
- **Risks/edge cases**: `What=` path normalization uses custom logic (explicitly not `path_is_valid`); transient writes depend on `UNIT_STUB` + `u->transient`.
- **Study notes**: Compare with service/socket transient setters to understand common setter pattern (`bus_*_set_property` -> cgroup -> type-specific -> exec/kill).

---

### `sources/base-system/systemd/src/core/dbus-mount.h`
- **Purpose**: Declares mount vtable and property/commit entry points.
- **Important symbols**: `bus_mount_vtable`, `bus_mount_set_property()`, `bus_mount_commit_properties()`.
- **Integration role**: Hook points for unit D-Bus dispatch and post-set commit flow.
- **Risks**: Low; thin declaration layer.

---

### `sources/base-system/systemd/src/core/dbus-path.c`
- **Purpose**: D-Bus interface for `Path` units, including `Paths` tuple export and transient path trigger configuration.
- **Important symbols/config**: `bus_path_vtable`; `property_get_paths()` emits `a(ss)` of `(PathType, path)`; `bus_path_set_transient_property()` handles `Paths`, `MakeDirectory`, `DirectoryMode`, trigger limits.
- **Dependencies**: `PathSpec` list management, path validation/simplification, generic transient writers.
- **Integration role**: Converts D-Bus path trigger definitions into in-memory `PathSpec` list and persisted unit settings.
- **Risks/edge cases**: Empty `Paths` array clears specs via `PathExists=` sentinel write; repeated appends prepend specs (`LIST_PREPEND`), so ordering semantics should be verified.
- **Study notes**: Trace `PathSpec` lifecycle in `path.c` to ensure no leaks/ordering surprises.

---

### `sources/base-system/systemd/src/core/dbus-path.h`
- **Purpose**: Path unit D-Bus declarations.
- **Important symbols**: `bus_path_vtable`, `bus_path_set_property()`.
- **Integration role**: Exposes path unit adapter to generic unit D-Bus machinery.
- **Risks**: Low.

---

### `sources/base-system/systemd/src/core/dbus-scope.c`
- **Purpose**: D-Bus interface for `Scope` units, including `Abandon` method and controller tracking/signaling.
- **Important symbols/config**: `bus_scope_vtable`; `bus_scope_method_abandon()`; transient setter supports `PIDs`, `PIDFDs`, `Controller`, timeouts, `OOMPolicy`; controller lifecycle helpers `bus_scope_send_request_stop()` / `bus_scope_track_controller()`.
- **Dependencies**: SELinux + async auth checks, pidref utilities, unit attachability checks, sd-bus tracking (`sd_bus_track_*`), manager API bus coupling.
- **Integration role**: Enables runtime-managed scopes (often externally controlled) to attach processes and keep controller bus identity synchronized.
- **Risks/edge cases**:  
  `Controller=` only works on API bus (not direct connections).  
  `PIDs`/`PIDFDs` require at least one entry (`n <= 0 -> -EINVAL`).  
  Controller disappearance mutates state asynchronously via track callback.
- **Study notes**: Review interplay between controller tracking and unit D-Bus queue updates (`unit_add_to_dbus_queue`).

---

### `sources/base-system/systemd/src/core/dbus-scope.h`
- **Purpose**: Scope D-Bus declarations, including controller helpers and `Abandon` method export.
- **Important symbols**: `bus_scope_vtable`, `bus_scope_set_property()`, `bus_scope_commit_properties()`, `bus_scope_send_request_stop()`, `bus_scope_method_abandon()`, `bus_scope_track_controller()`.
- **Integration role**: Cross-module interface for scope control from manager/unit code.
- **Risks**: Low declaration drift risk.

---

### `sources/base-system/systemd/src/core/dbus-service.c`
- **Purpose**: D-Bus interface for `Service` units; large transient-property parser; runtime methods for bind mounts/mount images and FD-store inspection.
- **Important symbols/config**:  
  `bus_service_vtable`; methods `bus_service_method_bind_mount()`, `bus_service_method_mount_image()`, `bus_service_method_dump_file_descriptor_store()`.  
  Transient parsing in `bus_service_set_transient_property()` for many fields (`Type`, `Restart*`, timeouts, `Exec*`, `OpenFile`, `ExtraFileDescriptors`, `RootDirectoryFileDescriptor`, `RefreshOnReload`, etc.).  
  Helpers `bus_set_transient_exit_status()`, `bus_set_transient_exec_context_fd()`.
- **Dependencies**: cgroup/exec/kill setters, live-mount infrastructure, mount option parser, fd/path validation helpers, signal/status conversion, SELinux + polkit async checks.
- **Integration role**: Main runtime customization and inspection bridge for services, especially transient service creation and advanced FD/mount features.
- **Risks/edge cases**:  
  Very broad transient surface increases parser complexity and regression risk.  
  FD transfer paths duplicate/clone descriptors; lifecycle bugs can leak or invalidate caller expectations.  
  `RootDirectoryFileDescriptor` comment notes caller fd semantics can change (move-mount interactions).  
  Legacy `/var/run` PIDFile rewriting may surprise clients.
- **Study notes**: Best read in clusters: property getters, runtime methods, transient setters, then generic `bus_service_set_property()` dispatch.

---

### `sources/base-system/systemd/src/core/dbus-service.h`
- **Purpose**: Service D-Bus API declarations.
- **Important symbols**: `bus_service_vtable`, `bus_service_set_property()`, `bus_service_commit_properties()`, runtime methods for bind-mount/mount-image/FD-store dump.
- **Integration role**: Shared declarations used by manager and unit dispatch code.
- **Risks**: Low.

---

### `sources/base-system/systemd/src/core/dbus-slice.c`
- **Purpose**: D-Bus interface for `Slice` units, mainly concurrency properties and current activity count.
- **Important symbols/config**: `bus_slice_vtable`; `property_get_currently_active()` uses `slice_get_currently_active(...)`; transient setter for `ConcurrencyHardMax` / `ConcurrencySoftMax`.
- **Dependencies**: slice core logic + cgroup property setter.
- **Integration role**: Exposes scheduling/concurrency controls and live count to clients.
- **Risks/edge cases**: Comments note properties are currently effectively constant but intentionally not marked const for future mutability.
- **Study notes**: Check how `slice_get_currently_active` handles pending units for operational semantics.

---

### `sources/base-system/systemd/src/core/dbus-slice.h`
- **Purpose**: Slice D-Bus declarations.
- **Important symbols**: `bus_slice_vtable`, `bus_slice_set_property()`, `bus_slice_commit_properties()`.
- **Integration role**: Minimal interface for slice unit dispatch.
- **Risks**: Low.

---

### `sources/base-system/systemd/src/core/dbus-socket.c`
- **Purpose**: D-Bus interface for `Socket` units with extensive transient runtime configuration, including listen endpoints and network/socket tuning.
- **Important symbols/config**:  
  `bus_socket_vtable`; `property_get_listen()` serializes socket ports as `(type,address)`.  
  `bus_socket_set_transient_property()` handles many booleans, integers, sizes, modes, limits, protocol/timestamping/defer-trigger enums, `Symlinks`, `Listen`, and exec commands.  
  Type-safe setter macros include truncation guard (`check_size_t_truncation`) and protocol conversion.
- **Dependencies**: socket address parsing (`socket_address_parse*`, netlink parser), path/ip/fdname validation, cgroup/exec/kill property handling, string/vector utilities.
- **Integration role**: Critical adapter from D-Bus transient definitions to internal `SocketPort` and socket option structures.
- **Risks/edge cases**:  
  Large parser matrix; subtle validation inconsistencies possible.  
  `Listen` parsing has mode-specific validation branches (filesystem vs network vs netlink).  
  Empty `Listen`/`Symlinks` arrays trigger reset behaviors that callers must understand.
- **Study notes**: Focus on `Listen` branch first; it is the most stateful path (`LIST_APPEND`, address parsing, reset semantics).

---

### `sources/base-system/systemd/src/core/dbus-socket.h`
- **Purpose**: Socket D-Bus declarations.
- **Important symbols**: `bus_socket_vtable`, `bus_socket_set_property()`, `bus_socket_commit_properties()`.
- **Integration role**: Entry points for unit D-Bus dispatch.
- **Risks**: Low.

---

### `sources/base-system/systemd/src/core/dbus-swap.c`
- **Purpose**: D-Bus interface for `Swap` units with read properties plus cgroup property setting.
- **Important symbols/config**: `bus_swap_vtable`; getters for priority/options/result; `bus_swap_set_property()` delegates to cgroup setter only.
- **Dependencies**: swap core getters, cgroup D-Bus property layer.
- **Integration role**: Lightweight adapter exposing swap runtime state and allowing shared cgroup config surface.
- **Risks/edge cases**: No transient-type-specific setters here; behavior is intentionally narrow.
- **Study notes**: Compare with mount/service/socket to see which unit types intentionally avoid transient property expansion.

---

### `sources/base-system/systemd/src/core/dbus-swap.h`
- **Purpose**: Swap D-Bus declarations.
- **Important symbols**: `bus_swap_vtable`, `bus_swap_set_property()`, `bus_swap_commit_properties()`.
- **Integration role**: Minimal interface wiring.
- **Risks**: Low.

---

### `sources/base-system/systemd/src/core/dbus-target.c`
- **Purpose**: Defines empty D-Bus vtable for `Target` units.
- **Important symbols**: `bus_target_vtable` with only start/end markers.
- **Integration role**: Placeholder interface so target units participate in typed vtable mapping without extra target-specific properties/methods.
- **Risks**: None significant.

---

### `sources/base-system/systemd/src/core/dbus-target.h`
- **Purpose**: Declaration for target vtable.
- **Important symbols**: `bus_target_vtable`.
- **Integration role**: Header hook for registration/build linkage.
- **Risks**: Low.

