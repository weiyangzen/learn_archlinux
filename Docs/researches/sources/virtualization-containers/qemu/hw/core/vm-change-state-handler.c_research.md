# Research: sources/virtualization-containers/qemu/hw/core/vm-change-state-handler.c

Source group: `group-036231-d9e4ef0f449d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/core/numa.c`
- **Purpose:** Parses/validates `-numa` CLI options, builds machine NUMA topology, HMAT data, node memory mapping, and NUMA distance table completion.
- **Important symbols/config:** `qemu_numa_opts`, `parse_numa_node/dist/hmat_*`, `set_numa_options`, `numa_complete_configuration`, `have_memdevs/have_mem`, `max_numa_nodeid`, `NUMA_DISTANCE_MIN`, HMAT cache/latency/bandwidth checks.
- **Dependencies:** `MachineState/MachineClass`, memory backend objects (`TYPE_MEMORY_BACKEND`), QAPI NUMA option types, RAM block list/notifier infra, QMP memory-device listing.
- **Integration role:** Core bridge between user NUMA config and runtime machine state (`ms->numa_state`), including RAM region composition for `memdev` mode and hotplug-related NUMA defaults.
- **Risks:** Many paths call `error_report()+exit(1)` (hard fail); strict no-sparse-node policy; mixed `mem=` and `memdev=` forbidden; subtle HMAT compression limits (`UINT16_MAX`) can reject extreme values.
- **Study notes:** Track ordering constraints: nodes must exist before dist/cpu/HMAT refs; if any asymmetry in distances exists, full directed matrix is required.

### `sources/virtualization-containers/qemu/hw/core/or-irq.c`
- **Purpose:** Implements a simple IRQ combiner device that ORs multiple input lines into one output IRQ.
- **Important symbols/config:** `or_irq_handler`, `OrIRQState.levels[]`, property `num-lines`, migration state `vmstate_or_irq` + `vmstate_or_irq_extras` for backward compatibility.
- **Dependencies:** GPIO/qdev APIs, VM migration (`VMSTATE_*`), type system registration.
- **Integration role:** Utility device for SoCs needing wire-OR interrupt aggregation.
- **Risks:** Migration compatibility depends on `OLD_MAX_OR_LINES=16` contract; incorrect `num-lines` assumptions can break saved-state interoperability.
- **Study notes:** Reset clears all `MAX_OR_LINES`, not just active lines; `realize` asserts line-count bound.

### `sources/virtualization-containers/qemu/hw/core/platform-bus.c`
- **Purpose:** Dynamic platform bus helper that auto-maps SysBus device IRQs and MMIO ranges into a shared bus window.
- **Important symbols/config:** `platform_bus_get_irqn`, `platform_bus_get_mmio_addr`, `platform_bus_link_device`, `platform_bus_map_irq/mmio`, `used_irqs` bitmap, properties `num_irqs` and `mmio_size`.
- **Dependencies:** SysBus APIs, memory region APIs, bitmap helpers.
- **Integration role:** Enables late-bound dynamic SysBus devices and ties into FDT generation code.
- **Risks:** Allocation failures are fatal (`exit(1)`); MMIO placement uses first-fit with alignment and no compaction; typoed helper `plaform_bus_refresh_irqs` (name only).
- **Study notes:** MMIO lookup checks container parent equality to ensure region belongs to platform bus.

### `sources/virtualization-containers/qemu/hw/core/ptimer.c`
- **Purpose:** Generic periodic/oneshot countdown timer with nuanced policy flags and migration support.
- **Important symbols/config:** `ptimer_state`, `ptimer_reload`, `ptimer_tick`, `ptimer_transaction_begin/commit`, policy bits (`PTIMER_POLICY_*`), `vmstate_ptimer`.
- **Dependencies:** QEMU timer core (`QEMU_CLOCK_VIRTUAL`), icount/replay/qtest checks, clock API for fractional period derivation.
- **Integration role:** Reusable timing primitive for device models needing accurate countdown behavior under varied semantics.
- **Risks:** Behavior is policy-sensitive and easy to misuse; callback can mutate timer state reentrantly (handled via transaction loop); zero-period/zero-delta paths disable timer.
- **Study notes:** Read path computes count from 64.32 fixed-point period with careful rounding to avoid counter going backward.

### `sources/virtualization-containers/qemu/hw/core/qdev-clock.c`
- **Purpose:** Device-level clock port management (input/output clocks, aliases, lifecycle cleanup).
- **Important symbols/config:** `qdev_init_clock_in/out`, `qdev_init_clocks`, `qdev_alias_clock`, `qdev_connect_clock_in`, `NamedClockList`.
- **Dependencies:** QOM object properties/links, `Clock` class callback/source APIs.
- **Integration role:** Standardizes how devices expose/consume clocks and preserves monitor-visible clock objects through device lifetime.
- **Risks:** Must be called pre-realize; aliasing uses strong link + manual `object_ref`, so refcount balance is subtle.
- **Study notes:** `qdev_finalize_clocklist()` intentionally unreferences non-alias clocks for monitor visibility guarantees.

### `sources/virtualization-containers/qemu/hw/core/qdev-fw.c`
- **Purpose:** Builds firmware-visible device path strings using bus hooks and optional fw-path providers.
- **Important symbols/config:** `qdev_fw_name`, `qdev_get_fw_dev_path`, recursive helper `qdev_get_fw_dev_path_helper`.
- **Dependencies:** BusClass `get_fw_dev_path`, fw-path-provider interface.
- **Integration role:** Supplies stable-ish firmware path naming for OFW/firmware interactions.
- **Risks:** Fixed 128-byte stack buffer in path builder could truncate silently in very deep/long hierarchies.
- **Study notes:** Handler lookup walks up parent objects to allow intermediate providers to override bus defaults.

### `sources/virtualization-containers/qemu/hw/core/qdev-hotplug.c`
- **Purpose:** Common policy checks and handler lookup for hotplug/hotunplug flows.
- **Important symbols/config:** `qdev_hotplug_allowed`, `qdev_hotunplug_allowed`, `qdev_get_hotplug_handler`, `qdev_simple_device_unplug_cb`.
- **Dependencies:** `MachineClass` hotplug hooks, bus hotplug capability checks, unplug blocker checks.
- **Integration role:** Central gate before device_add/device_del operations.
- **Risks:** No bus + no machine handler means hard rejection; errors depend on class hotpluggable flags and bus policy alignment.
- **Study notes:** Machine handler has precedence over bus handler.

### `sources/virtualization-containers/qemu/hw/core/qdev-prop-internal.h`
- **Purpose:** Internal declarations for shared qdev property enum/int default handlers.
- **Important symbols/config:** `qdev_propinfo_get/set_enum`, default setters for enum/int/uint, `qdev_propinfo_get_int32/get_size32`.
- **Dependencies:** QOM property and Visitor APIs.
- **Integration role:** Glue header consumed by both generic and system-specific property implementation units.
- **Risks:** Internal API only; mismatch between declarations and property info users can break runtime property behavior.
- **Study notes:** Keeps common helpers split from large property-definition files.

### `sources/virtualization-containers/qemu/hw/core/qdev-properties-system.c`
- **Purpose:** System-emulation-specific property parsers/formatters for qdev (drive, chardev, netdev, MAC, PCI addr, UUID, enums, complex QAPI lists, etc.).
- **Important symbols/config:** `check_prop_still_unset`, `qdev_prop_*` `PropertyInfo` objects, `set_drive_helper` (iothread-aware), `set_netdev`, `set_pci_devfn`, `set_pci_host_devaddr`, `set_uuid`, specialized enum mappers for PCIe speed/width.
- **Dependencies:** Block layer, chardev, net, PCI, machine/x86 checks, QAPI visitors/types, utility parsers.
- **Integration role:** Main parser layer translating CLI/QMP property values into typed device fields for system targets.
- **Risks:** Many setters are one-shot (override rejected); backend ownership/attachment rules are strict; cross-AioContext replacement blocked; parsing logic has many format corner-cases.
- **Study notes:** Good place to inspect property UX and error text consistency; includes release hooks for dynamic list types to avoid leaks.

### `sources/virtualization-containers/qemu/hw/core/qdev-properties.c`
- **Purpose:** Core generic property framework for devices: primitive types, arrays, links, defaults, global properties, and class/property registration.
- **Important symbols/config:** `PropertyInfo` instances (`bool/int/size/string/link/array/...`), `qdev_property_add_static`, `device_class_set_props_n`, `qdev_prop_register_global`, `qdev_prop_set_globals`, post-realize setter guard.
- **Dependencies:** QOM object property API, Visitor API, QAPI enum lookup, compat/global property infrastructure.
- **Integration role:** Foundational machinery all device property definitions build on.
- **Risks:** Array property handling is complex (temporary list + manual release); link setters manage refs explicitly; post-realize mutability depends on `realized_set_allowed`.
- **Study notes:** `qdev_prop_find` walks class hierarchy only up to `TYPE_DEVICE`, so non-device properties are intentionally excluded from enum setter helper.

### `sources/virtualization-containers/qemu/hw/core/qdev-user.c`
- **Purpose:** User-mode emulation helper creating a minimal fake `/machine` object tree.
- **Important symbols/config:** `qdev_create_fake_machine()`.
- **Dependencies:** Root QOM container helpers.
- **Integration role:** Lets qdev/machine-container assumptions work in user emulation where full machine object is absent.
- **Risks:** Minimal tree (`machine/unattached`) only; code relying on other machine subcontainers may still fail.
- **Study notes:** Added recently (copyright 2025), likely for unifying qdev code paths across system/user modes.

### `sources/virtualization-containers/qemu/hw/core/qdev.c`
- **Purpose:** Central device lifecycle/runtime framework: parent-bus linkage, realize/unrealize, reset integration, listeners, global props, hotplug state tracking.
- **Important symbols/config:** `qdev_realize*`, `device_set_realized`, `qdev_set_parent_bus`, `device_listener_*`, `qdev_get_machine`, `machine_get_container`, machine phase (`phase_check/advance`), type registration for `TYPE_DEVICE`.
- **Dependencies:** QOM, bus layer, VMState registration, resettable API, hotplug handler hooks, tracing.
- **Integration role:** One of the core files for all device instantiation and teardown semantics in QEMU.
- **Risks:** Realize/unrealize path has many side effects (VMState, reset parent changes, listener ordering); partial-failure unwinding is nontrivial; concurrency visibility around `realized` uses atomics/memory barriers.
- **Study notes:** Canonical path and clock canonicalization happen post-realize; pending delete event emitted at finalize after successful unrealize.

### `sources/virtualization-containers/qemu/hw/core/register.c`
- **Purpose:** Register-definition helper API for MMIO register blocks with RO/W1C/reserved semantics and callbacks.
- **Important symbols/config:** `RegisterInfo`, `RegisterAccessInfo`, `register_write/read/reset`, `register_init_block{8,32,64}`, `register_write_memory/read_memory`.
- **Dependencies:** Memory region IO ops, qemu logging, QOM object for `TYPE_REGISTER_ARRAY`.
- **Integration role:** Reusable framework for device models to avoid hand-rolled register access logic.
- **Risks:** Linear search by address in read/write memory helpers can be costly for large register sets; assumes exact address matches (no sparse decode logic beyond table).
- **Study notes:** `register_enabled_mask()` constrains byte-lane access by transfer size; post-read clear-on-read handled via `ac->cor`.

### `sources/virtualization-containers/qemu/hw/core/reset.c`
- **Purpose:** Legacy reset callback bridge built on new `Resettable` model; maintains singleton reset container for global device reset.
- **Important symbols/config:** `qemu_register_reset(_nosnapshotload)`, `qemu_unregister_reset`, `qemu_devices_reset`, `LegacyReset` object type.
- **Dependencies:** `resettable` interface and `resettable_container`.
- **Integration role:** Compatibility layer so old function-pointer reset handlers participate in reset tree.
- **Risks:** Lookup for unregister scans container via callback matching `(func, opaque)`; duplicate registrations with same tuple can be ambiguous.
- **Study notes:** Snapshot-load reset type can optionally skip handlers via `skip_on_snapshot_load`.

### `sources/virtualization-containers/qemu/hw/core/resetcontainer.c`
- **Purpose:** Implements container object that resets a list of child `Resettable` objects.
- **Important symbols/config:** `ResettableContainer.children` (`GPtrArray`), `resettable_container_add/remove`, `child_foreach`.
- **Dependencies:** Resettable interface contract and QOM type system.
- **Integration role:** Used as root aggregator in global reset path.
- **Risks:** `child_foreach` asserts list length unchanged during callbacks; self-unregister during iteration is explicitly disallowed.
- **Study notes:** No ownership refs beyond pointer array semantics shown here; lifetime assumptions come from callers.

### `sources/virtualization-containers/qemu/hw/core/resettable.c`
- **Purpose:** Core reset state machine with recursive 3-phase semantics (`enter`, `hold`, `exit`) and nested-reset counting.
- **Important symbols/config:** `resettable_reset/assert/release`, `ResettableState.count`, `hold_phase_pending`, `resettable_change_parent`, global guards `enter_phase_in_progress` / `exit_phase_in_progress`.
- **Dependencies:** Resettable class callbacks, tracing.
- **Integration role:** Foundational reset orchestration for devices and reset-aware containers/buses.
- **Risks:** Correctness depends on strict phase ordering and parent-change constraints; count overflow assert (`<=50`) is cycle guard but also a hard cap.
- **Study notes:** Parent changes reconcile reset depth by asserting/releasing reset to match new subtree counts.

### `sources/virtualization-containers/qemu/hw/core/split-irq.c`
- **Purpose:** Fan-out IRQ splitter: one input IRQ level replicated to multiple outputs.
- **Important symbols/config:** `split_irq_handler`, property `num-lines`, `MAX_SPLIT_LINES` bound, non-user-creatable helper device.
- **Dependencies:** GPIO/qdev, type registration.
- **Integration role:** Utility wiring block in SoC topologies.
- **Risks:** Invalid `num-lines` is fatal via realize error; no migration/reset state (stateless by design).
- **Study notes:** Input side is fixed at one GPIO in.

### `sources/virtualization-containers/qemu/hw/core/stream.c`
- **Purpose:** Minimal interface dispatch helpers for streaming sink abstraction.
- **Important symbols/config:** `stream_push`, `stream_can_push`, `TYPE_STREAM_SINK` interface registration.
- **Dependencies:** QOM interface system.
- **Integration role:** Thin virtual call wrapper for byte-stream push pipelines.
- **Risks:** `push` callback is assumed present; missing implementation would crash at class dispatch.
- **Study notes:** `can_push` optional; defaults to `true`.

### `sources/virtualization-containers/qemu/hw/core/sysbus-fdt.c`
- **Purpose:** Generates device tree nodes for dynamic SysBus devices under a platform bus node.
- **Important symbols/config:** `platform_bus_add_all_fdt_nodes`, binding table (`bindings[]`), per-device adders (`add_tpm_tis_fdt_node`, `add_uefi_vars_node`, `no_fdt_node`).
- **Dependencies:** libfdt helpers, platform-bus mapping helpers, sysbus device iteration, optional TPM build flag.
- **Integration role:** Connects runtime dynamic device instantiation with guest-visible DT description.
- **Risks:** Unknown dynamic device types cause fatal `error_report()+exit(1)`; binding list must be kept updated as dynamic sysbus types grow.
- **Study notes:** Platform bus node is created with `compatible = "qemu,platform", "simple-bus"` and 1-cell addr/size assumptions.

### `sources/virtualization-containers/qemu/hw/core/sysbus.c`
- **Purpose:** Core System Bus framework: MMIO/IRQ registration/mapping, default sysbus creation, dynamic sysbus discovery helpers.
- **Important symbols/config:** `sysbus_init_mmio/irq`, `sysbus_mmio_map*`, `sysbus_connect_irq`, `foreach_dynamic_sysbus_device`, `sysbus_get_default`, type defs (`TYPE_SYSTEM_BUS`, `TYPE_SYS_BUS_DEVICE`, `TYPE_DYNAMIC_SYS_BUS_DEVICE`).
- **Dependencies:** qdev/bus APIs, system memory address space, monitor printing.
- **Integration role:** Base infrastructure used by most machine-level non-PCI devices.
- **Risks:** MMIO remap removes prior subregion; dynamic device scanning depends on machine containers (`peripheral`, `peripheral-anon`) existing.
- **Study notes:** `sysbus_device_realize()` is intentionally empty to preserve parent realize chaining behavior.

### `sources/virtualization-containers/qemu/hw/core/trace-events`
- **Purpose:** Tracepoint definitions for hw/core components.
- **Important symbols/config:** Events for `qdev` parent-bus updates, resettable phase transitions, clock source/value updates, loader ROM writes, CPU reset.
- **Dependencies:** QEMU trace backend codegen.
- **Integration role:** Observability hooks for debugging lifecycle/reset/clock behavior.
- **Risks:** High-frequency events (clock/reset) can create trace volume overhead when enabled.
- **Study notes:** Reset traces expose counts/type transitions, useful for diagnosing parent-change/reset-depth bugs.

### `sources/virtualization-containers/qemu/hw/core/trace.h`
- **Purpose:** Includes generated trace header for hw/core module.
- **Important symbols/config:** `#include "trace/trace-hw_core.h"`.
- **Dependencies:** Trace codegen output.
- **Integration role:** Single include point for trace macros used across these source files.
- **Risks:** Build breaks if trace generation is out of sync.
- **Study notes:** No logic; purely wiring.

### `sources/virtualization-containers/qemu/hw/core/uboot_image.h`
- **Purpose:** Imported U-Boot image format constants and legacy image header definition.
- **Important symbols/config:** enums `IH_OS_*`, `IH_ARCH_*`, `IH_TYPE_*`, `IH_COMP_*`, `IH_MAGIC`, `IH_NMLEN`, `uboot_image_header_t`.
- **Dependencies:** Consumer code parsing/building uImage headers (not shown here).
- **Integration role:** Shared ABI definitions for boot image handling compatibility.
- **Risks:** Enum ordering is ABI-sensitive (comments explicitly forbid insertion); big-endian on-wire field interpretation required.
- **Study notes:** Header notes clarify inclusion is normal use, not derivative-work concern.

### `sources/virtualization-containers/qemu/hw/core/vm-change-state-handler.c`
- **Purpose:** Device-scoped VM runstate callback registration ordered by qdev tree depth.
- **Important symbols/config:** `qdev_add_vm_change_state_handler(_full)`, `qdev_get_dev_tree_depth`.
- **Dependencies:** `system/runstate.h` handler APIs and qdev parent-bus hierarchy.
- **Integration role:** Ensures parent-before-child on VM start and reverse on stop by using depth as priority.
- **Risks:** Assumes stable parent-tree depth at registration time; callback API requires `cb` and `cb_ret` mutual exclusion.
- **Study notes:** Useful for controllers whose children depend on parent runstate preparation.

### `sources/virtualization-containers/qemu/hw/core/vmstate-if.c`
- **Purpose:** Registers `TYPE_VMSTATE_IF` interface type.
- **Important symbols/config:** `vmstate_if_info`, `VMStateIfClass`.
- **Dependencies:** QOM interface system.
- **Integration role:** Marker/interface used by objects participating in VM state registration patterns.
- **Risks:** Minimal file; issues here would be type-registration level, affecting broad migration infra.
- **Study notes:** Pure bootstrap; no runtime behavior beyond type availability.

