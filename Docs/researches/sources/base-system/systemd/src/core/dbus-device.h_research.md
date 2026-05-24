# Research: sources/base-system/systemd/src/core/dbus-device.h

Source group: `group-008606-7cf2f1a65e86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/core/dbus-cgroup.c`

**Purpose**
- Implements D-Bus exposure and mutation logic for unit cgroup-related settings (`CGroupContext`) in systemd core.
- Defines both read-side property serialization (`bus_cgroup_vtable` + `property_get_*`) and write-side parsing/validation (`bus_cgroup_set_property`, `bus_cgroup_set_transient_property`).

**Important symbols / configuration**
- `bus_cgroup_vtable[]`: master property table for D-Bus interface; includes modern cgroup v2 properties plus hidden/deprecated v1 compatibility stubs.
- Getter helpers:
  - Generic/enum macros: `BUS_DEFINE_PROPERTY_GET*`.
  - Custom serializers for arrays/struct tuples: `property_get_io_device_*`, `property_get_ip_address_access`, `property_get_socket_bind`, `property_get_cgroup_nft_set`, etc.
- Setter core:
  - `bus_cgroup_set_property(...)`: main dispatcher for persistent and many transient updates.
  - `bus_cgroup_set_transient_property(...)`: transient-only or late-stage handling (notably `DisableControllers`, delegation, BPF filter path, pressure watch knobs).
- Validation-heavy macros:
  - `BUS_DEFINE_SET_CGROUP_WEIGHT`, `BUS_DEFINE_SET_CGROUP_LIMIT` generate repetitive bounds-check + invalidation + unit-file-write logic.
- Side-effect hooks:
  - `unit_invalidate_cgroup(...)`, `unit_invalidate_cgroup_bpf_firewall(...)`.
  - `unit_write_setting[f](...)` persists effective config text.
  - `manager_varlink_send_managed_oom_update(...)` notifies managed OOM subsystem.

**Dependencies**
- Strong coupling to core structs/APIs: `Unit`, `CGroupContext`, `CGroupRuntime`, manager varlink path, unit vtable capabilities (`can_delegate`, `can_set_managed_oom`).
- Uses sd-bus marshalling/unmarshalling APIs extensively.
- Uses helpers from cgroup, BPF, nftables, socket, CPU set, path validation, string/set/list utilities.

**Integration role**
- This is the central D-Bus translation layer between external clients (`systemctl set-property`, transient units, API users) and internal cgroup state.
- Encodes normalization policy (absolute/normalized paths, interface names, prefix bounds, allowed enums), thus serving as an enforcement boundary before kernel-facing cgroup application.

**Risks / edge cases**
- Large branching setter is high-complexity; easy to regress with new properties.
- Mixed semantics (replace vs merge vs clear-on-empty) vary by property and can surprise callers:
  - Some lists merge/dedup (`IPAddress*`, interfaces), others reset on empty payload.
- Property alias/writing nuance: e.g. some D-Bus names write differently formatted unit directives (`CPUQuotaPerSecUSec` -> `CPUQuota=...`).
- BPF/nft/socket-bind capability mismatch logs warnings but may defer runtime failure until unit start.
- Transient handling fallback (`DisableControllers` / `UNIT_STUB`) is intentionally late; ordering sensitivity exists.

**Study notes**
- Trace one full property lifecycle: D-Bus input -> parser -> context mutation -> `unit_write_setting*` output string -> later cgroup apply path.
- Pay attention to `UNIT_WRITE_FLAGS_NOOP`: logic still parses/validates but suppresses mutation/writes.
- Deprecated properties are accepted-and-skipped for compatibility; useful when auditing legacy tooling behavior.

---

## `sources/base-system/systemd/src/core/dbus-cgroup.h`

**Purpose**
- Public header for cgroup D-Bus bindings in core.
- Exposes vtable and key entrypoints used by other core modules.

**Important symbols**
- `extern const sd_bus_vtable bus_cgroup_vtable[];`
- Getter declarations: `bus_property_get_tasks_max`, `bus_property_get_cgroup_pressure_watch`.
- Setter declaration: `bus_cgroup_set_property(...)`.

**Dependencies**
- Includes `sd-bus-vtable.h` and `core-forward.h`; relies on forward declarations of `Unit`, `CGroupContext`, `UnitWriteFlags`.

**Integration role**
- Minimal contract surface between cgroup D-Bus implementation and unit/core bus infrastructure.

**Risks / study notes**
- Thin header, low risk by itself; breakage risk is mostly signature drift against implementation.
- Good anchor for discovering call sites of `bus_cgroup_set_property` during control-flow study.

---

## `sources/base-system/systemd/src/core/dbus-device.c`

**Purpose**
- Defines D-Bus property table for `Device` units.

**Important symbols**
- `bus_device_vtable[]` with one property:
  - `SysFSPath` (`"s"`) mapped to `offsetof(Device, sysfs)`, emits change notifications.

**Dependencies**
- `device.h` for `Device` struct layout.
- sd-bus vtable macros.

**Integration role**
- Minimal read-only (from this file’s view) D-Bus exposure of device unit identity/path in sysfs.

**Risks / study notes**
- Offset-based property binding depends on `Device.sysfs` type/layout stability.
- Very low complexity; mostly a declarative interface definition.

---

## `sources/base-system/systemd/src/core/dbus-device.h`

**Purpose**
- Header declaration for device D-Bus vtable export.

**Important symbols**
- `extern const sd_bus_vtable bus_device_vtable[];`

**Dependencies**
- `sd-bus-vtable.h`.

**Integration role**
- Allows other core bus registration code to attach device-specific D-Bus properties.

**Risks / study notes**
- Trivial; primary value is navigation/discovery for bus registration paths.

