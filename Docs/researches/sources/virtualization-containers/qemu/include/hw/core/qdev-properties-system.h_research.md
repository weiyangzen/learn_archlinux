# Research: sources/virtualization-containers/qemu/include/hw/core/qdev-properties-system.h

Source group: `group-036377-bec61f4e2089`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/core/boards.h`
- **Purpose:** Core machine/board contract for system emulation: defines `MachineClass`, `MachineState`, CPU topology/SMP metadata, memory-device state, and machine type/versioning macros.
- **Important symbols/config:** `TYPE_MACHINE`, `MACHINE_TYPE_NAME()`, `DEFINE_MACHINE*` macros, `MachineClass` hooks (`init`, `reset`, `hotplug_allowed`, CPU topology callbacks), lifecycle macros (`MACHINE_VER_DEPRECATION`, `MACHINE_VER_DELETION`), `hw_compat_*` compatibility property arrays.
- **Dependencies:** Pulls in memory, block, hostmem, QAPI machine types, QOM, CPU/resettable; tightly coupled to sysbus hotplug and migration compatibility layers.
- **Integration role:** This is the central interface machine models implement; generic code uses these hooks to parse `-smp`, wire CPUs/memory devices, enforce hotplug policy, and expose machine types to CLI/QAPI.
- **Risks/study notes:** Macro-heavy version logic is subtle (release/devel snapshot rules). Changes to topology/page-size/default CPU flags can break migration compatibility. `ignore_memory_transaction_failures` is legacy-compat sensitive.

## `sources/virtualization-containers/qemu/include/hw/core/clock.h`
- **Purpose:** Generic QOM clock tree API with propagation, callbacks, and migration state support.
- **Important symbols/config:** `Clock`, `ClockEvent` (`ClockUpdate`, `ClockPreUpdate`), fixed-point period units (`2^-32 ns`), conversion macros, `clock_set_source`, `clock_propagate`, `clock_set_mul_div`, `vmstate_clock`.
- **Dependencies:** QOM + queue utilities + 128-bit helper ops (`mulu64`, `divu128`) for precise conversion.
- **Integration role:** Devices expose clocks and synchronize timing chains (PLL/divider/peripheral clocks) without ad hoc frequency plumbing.
- **Risks/study notes:** Single callback per clock (no multi-subscriber API). Caller must avoid illegal propagate usage (input clock with source). Overflow behavior is intentionally saturating/truncating in conversion helpers.

## `sources/virtualization-containers/qemu/include/hw/core/cpu.h`
- **Purpose:** Base CPU object model and runtime state for all targets (TCG/KVM/system emu integrations).
- **Important symbols/config:** `CPUClass` hooks (debug, GDB, PC, arch ID), `CPUState` threading/interrupt/work/TLB state, `CPUTLB*` structs, run-on-CPU APIs, break/watchpoint APIs, reset/exec lifecycle helpers.
- **Dependencies:** Deeply tied to qdev/QOM, MMU/TLB headers, QAPI machine/run-state, accel-specific extension points (`AccelCPUClass`, `SysemuCPUOps`, `TCGCPUOps`).
- **Integration role:** Core execution object used by machine creation, accelerators, debug stubs, migration, and interrupt delivery.
- **Risks/study notes:** Hot-path optimizations (`CPU()` unchecked cast, cached `cc`) require invariants. Concurrency/atomic semantics around `interrupt_request`, `exit_request`, and work queues are critical.

## `sources/virtualization-containers/qemu/include/hw/core/fw-path-provider.h`
- **Purpose:** Interface for objects that can provide firmware device path fragments.
- **Important symbols/config:** `TYPE_FW_PATH_PROVIDER`, `FWPathProviderClass::get_dev_path()`, helper wrappers `fw_path_provider_get_dev_path()` and `try_get`.
- **Dependencies:** QOM interface + `BusState`/`DeviceState` types.
- **Integration role:** Lets buses/devices cooperate when generating firmware-visible paths (OFW/boot firmware naming).
- **Risks/study notes:** Implementations must return allocated strings consistently; null/unsupported cases should be handled by callers via `try_get`.

## `sources/virtualization-containers/qemu/include/hw/core/generic-loader.h`
- **Purpose:** Device state definition for the generic loader device used to inject data/files and optional PC setup.
- **Important symbols/config:** `GenericLoaderState` fields: `addr`, `data`, `data_len`, `cpu_num`, `file`, `force_raw`, `data_be`, `set_pc`.
- **Dependencies:** ELF header, qdev/QOM, `CPUState`.
- **Integration role:** Board/test workflows can preload memory blobs/register values without board-specific custom loader code.
- **Risks/study notes:** Endianness (`data_be`) and `set_pc` behavior can subtly affect boot flows; input validation likely lives in implementation, not here.

## `sources/virtualization-containers/qemu/include/hw/core/hotplug.h`
- **Purpose:** Interface definition for hotplug handlers that mediate plug/unplug operations.
- **Important symbols/config:** `HotplugHandlerClass` callbacks: `pre_plug`, `plug`, `unplug_request`, `unplug`, `is_hotpluggable_bus`; dispatcher helpers `hotplug_handler_*`.
- **Dependencies:** QOM interface + `DeviceState`/`BusState`/`Error`.
- **Integration role:** Used by qdev/machine/bus code to enforce device-specific hotplug sequencing and policy.
- **Risks/study notes:** Asynchronous unplug path (`unplug_request` vs `unplug`) must be implemented carefully to avoid inconsistent device removal state.

## `sources/virtualization-containers/qemu/include/hw/core/hw-error.h`
- **Purpose:** Declares fatal hardware-model error reporting API.
- **Important symbols/config:** `hw_error(const char *fmt, ...)` marked `G_NORETURN`.
- **Dependencies:** GLib annotations/macros.
- **Integration role:** Hard-stop path for unrecoverable emulation/hardware model violations.
- **Risks/study notes:** Any call is process-terminating; should be reserved for invariant failures, not guest-triggerable normal errors.

## `sources/virtualization-containers/qemu/include/hw/core/iommu.h`
- **Purpose:** Shared enums for virtual IOMMU capability/expectation flags and host-IOMMU quirks.
- **Important symbols/config:** `enum viommu_flags` (`WANT_NESTING_PARENT`, `PASID_SUPPORTED`, `WANT_NESTING_DIRTY_TRACKING`), `enum host_iommu_quirks`.
- **Dependencies:** Bit helpers (`BIT_ULL`).
- **Integration role:** Contract between vIOMMU models and host/backend subsystems for nested translation features.
- **Risks/study notes:** Distinguishes “theoretical device capability” from actual host support; code must reconcile both before enabling features.

## `sources/virtualization-containers/qemu/include/hw/core/irq.h`
- **Purpose:** Generic IRQ object and utility API for line assertion, allocation, and wiring.
- **Important symbols/config:** `IRQState`, `qemu_set_irq`, helpers (`raise/lower/pulse`), `qemu_init_irq*`, `qemu_allocate_irqs`, inversion/interception helpers.
- **Dependencies:** QOM, `qemu_irq_handler` type ecosystem.
- **Integration role:** Fundamental glue for interrupt/GPIO signaling across all device models and buses.
- **Risks/study notes:** Silent no-op on disconnected lines can hide miswiring. Output fan-out/fan-in needs splitter/or-irq helpers, not direct multi-connect.

## `sources/virtualization-containers/qemu/include/hw/core/loader-fit.h`
- **Purpose:** API to load U-Boot FIT images with board-provided filters/address translation.
- **Important symbols/config:** `fit_loader_match`, `fit_loader` callbacks (`addr_to_phys`, `fdt_filter`, `kernel_filter`), `load_fit()`.
- **Dependencies:** `hwaddr`, FDT/kernel blob handling in implementation.
- **Integration role:** Board code supplies policy hooks while common loader parses FIT and loads relevant images.
- **Risks/study notes:** Ownership transfer of returned FDT (`*pfdt`) is explicit; caller must `g_free`. Filter callbacks are trust boundaries.

## `sources/virtualization-containers/qemu/include/hw/core/loader.h`
- **Purpose:** Central image/ROM loading API set (raw, ELF, uImage, ramdisk, gzip, ROM transaction management).
- **Important symbols/config:** `load_image_*`, `load_elf_*`, `load_uimage_*`, `rom_add_*`, `rom_transaction_begin/end`, `rom_ptr_for_as`, error codes (`ELF_LOAD_*`), decompression limits.
- **Dependencies:** `fw_cfg`, memory/address-space APIs, ELF/uImage parsing backends.
- **Integration role:** Board/machine init paths rely on this for firmware/kernel/initrd placement and ROM lifecycle/reset behavior.
- **Risks/study notes:** Many variants differ in ROM-vs-RAM semantics and address-space behavior. Prefer `rom_ptr_for_as()` over legacy `rom_ptr()` to handle aliases.

## `sources/virtualization-containers/qemu/include/hw/core/nmi.h`
- **Purpose:** Interface for monitor-triggered NMI handling.
- **Important symbols/config:** `TYPE_NMI`, `NMIClass::nmi_monitor_handler`, top-level `nmi_monitor_handle()`.
- **Dependencies:** QOM + error handling.
- **Integration role:** Provides architecture/machine-specific dispatch for monitor NMI commands.
- **Risks/study notes:** CPU index routing and error reporting are implementation-defined; mis-implementation can target wrong vCPU.

## `sources/virtualization-containers/qemu/include/hw/core/or-irq.h`
- **Purpose:** Device model state for N-input OR gate IRQ combiner.
- **Important symbols/config:** `TYPE_OR_IRQ`, `MAX_OR_LINES=48`, `OrIRQState` (`levels[]`, `out_irq`, `num_lines`).
- **Dependencies:** sysbus/qdev object model.
- **Integration role:** Canonical fan-in helper when multiple sources must drive one interrupt line.
- **Risks/study notes:** Migration-safe expansion note exists; `num_lines`/array bounds must be respected in realize/property paths.

## `sources/virtualization-containers/qemu/include/hw/core/platform-bus.h`
- **Purpose:** Platform bus device support for dynamically created sysbus devices.
- **Important symbols/config:** `PlatformBusDevice` fields (`mmio`, IRQ arrays/bitmap), helpers `platform_bus_get_irqn`, `platform_bus_get_mmio_addr`, `platform_bus_link_device`.
- **Dependencies:** sysbus, memory regions, IRQ APIs.
- **Integration role:** Bridges dynamically added sysbus devices into a consolidated MMIO/IRQ window, often with DT generation support elsewhere.
- **Risks/study notes:** Resource allocator correctness (used IRQ tracking, MMIO offsets) is critical to avoid collisions.

## `sources/virtualization-containers/qemu/include/hw/core/ptimer.h`
- **Purpose:** General periodic down-counter timer framework with explicit behavior policy flags.
- **Important symbols/config:** transaction API (`ptimer_transaction_begin/commit`), configuration setters, run/stop, policy bits (`PTIMER_POLICY_*`), migration macros (`VMSTATE_PTIMER*`).
- **Dependencies:** QEMU timer subsystem + clock integration (`ptimer_set_period_from_clock`).
- **Integration role:** Reusable timer backbone for many device models, encoding varied hardware semantics via policy mask.
- **Risks/study notes:** State-modifying calls must be inside transactions (asserted). Legacy policy has known odd behavior; new devices should choose explicit flags.

## `sources/virtualization-containers/qemu/include/hw/core/qdev-clock.h`
- **Purpose:** Device-facing helpers for declaring, wiring, aliasing, and fetching clock ports.
- **Important symbols/config:** `qdev_init_clock_in/out`, `qdev_connect_clock_in`, `qdev_alias_clock`, `ClockPortInitElem`, `QDEV_CLOCK_IN/OUT`, `qdev_init_clocks`.
- **Dependencies:** Clock core + qdev device model.
- **Integration role:** Standardizes clock exposure in device models similarly to GPIO APIs.
- **Risks/study notes:** Connection must happen pre-realize; alias clocks are for composition only and should not be actively driven by alias owner.

## `sources/virtualization-containers/qemu/include/hw/core/qdev-dma.h`
- **Purpose:** Property macro shim for `dma_addr_t`-style fields.
- **Important symbols/config:** `DEFINE_PROP_DMAADDR` maps to `DEFINE_PROP_UINT64`.
- **Dependencies:** qdev property macro layer.
- **Integration role:** Semantic readability for DMA address properties without custom property type.
- **Risks/study notes:** No extra validation beyond uint64; address-width constraints must be enforced elsewhere.

## `sources/virtualization-containers/qemu/include/hw/core/qdev-properties-system.h`
- **Purpose:** System-emulation-specific property type declarations and convenience macros.
- **Important symbols/config:** many `qdev_prop_*` extern `PropertyInfo` entries (`drive`, `netdev`, `audiodev`, PCIe link params, migration enums, endian, etc.), `qdev_prop_sanitize_s390x_loadparm`.
- **Dependencies:** base qdev properties + QAPI common enums/types.
- **Integration role:** Used by device classes to expose typed CLI/QMP properties with consistent parsing/validation.
- **Risks/study notes:** Macro defaults and enum backing types matter for migration and CLI compatibility; sanitize helpers should be used for arch-specific formatted inputs.

## `sources/virtualization-containers/qemu/include/hw/core/qdev-properties.h`
- **Purpose:** Core property system schema for qdev devices.
- **Important symbols/config:** `Property`, `PropertyInfo`, defining macros (`DEFINE_PROP_*`, arrays/links), runtime setters (`qdev_prop_set_*`), global property support, alias helpers.
- **Dependencies:** QOM property API, compat-properties, qdev core.
- **Integration role:** Primary mechanism for device configuration surfaces (`-device`, QMP), including defaults, type conversion, and property constraints.
- **Risks/study notes:** `set_default` semantics are subtle; post-realize mutation restrictions enforced via helpers. Array/link properties require ownership/lifetime discipline.

## `sources/virtualization-containers/qemu/include/hw/core/qdev.h`
- **Purpose:** Central QEMU device/bus framework definitions and lifecycle APIs.
- **Important symbols/config:** `DeviceClass`, `DeviceState`, `BusClass`, `BusState`, realize/unrealize APIs, GPIO APIs, hotplug/unplug blockers, reset integration, machine init phases.
- **Dependencies:** QOM, atomic/RCU primitives, hotplug/resettable interfaces, IRQ/clock lists.
- **Integration role:** Foundation of all hardware object composition and runtime management in system emulation.
- **Risks/study notes:** Realize/unrealize lifecycle ordering and reference management are frequent failure points. Hotplug policy and machine phase checks gate when dynamic changes are legal.

## `sources/virtualization-containers/qemu/include/hw/core/register.h`
- **Purpose:** Register modeling API for MMIO-visible device state with access policy metadata and hooks.
- **Important symbols/config:** `RegisterAccessInfo` (ro/w1c/reset/cor/rsvd/unimp + callbacks), `RegisterInfo`, `RegisterInfoArray`, block initializers (`register_init_block8/32/64`).
- **Dependencies:** qdev, memory API, register field macro helpers.
- **Integration role:** Provides reusable, consistent read/write/reset behavior for register banks and integrates with `MemoryRegionOps`.
- **Risks/study notes:** Hook ordering (`pre_write` then stored write then `post_write`) impacts side effects. Reserved/clear-on-read semantics must match hardware spec precisely.

## `sources/virtualization-containers/qemu/include/hw/core/registerfields.h`
- **Purpose:** Macro toolkit for declarative register/field constants and bitfield extract/deposit operations.
- **Important symbols/config:** `REG8/16/32/64`, `FIELD`, `FIELD_EX*`, `FIELD_DP*`, signed variants, shared-field variants.
- **Dependencies:** bitops helpers (`extract*`, `deposit*`, masks).
- **Integration role:** Reduces manual bit math and standardizes naming conventions in device register models.
- **Risks/study notes:** Macro misuse can silently produce wrong masks/widths; compile-time bitfield tricks help catch overflow but not all logical mistakes.

## `sources/virtualization-containers/qemu/include/hw/core/resetcontainer.h`
- **Purpose:** Resettable container object that resets a managed list of resettable children.
- **Important symbols/config:** `TYPE_RESETTABLE_CONTAINER`, `resettable_container_add/remove`.
- **Dependencies:** QOM + Resettable interface expectations.
- **Integration role:** Utility for grouping unrelated resettable objects under one reset trigger/order.
- **Risks/study notes:** Reset order is insertion order; callers must manage membership changes coherently with object lifetimes.

## `sources/virtualization-containers/qemu/include/hw/core/resettable.h`
- **Purpose:** Multi-phase reset interface and state machine for objects.
- **Important symbols/config:** `ResetType`, `ResettableClass` phase hooks (`enter/hold/exit`), state (`count`, pending flags), APIs (`resettable_reset/assert/release/change_parent`).
- **Dependencies:** QOM interface; assumes iothread mutex discipline.
- **Integration role:** Standard reset orchestration across devices/buses/machine hierarchy.
- **Risks/study notes:** Phase side-effect rules are strict (enter local-only, hold/exit may affect others). Delayed release currently migration-sensitive per comments.

## `sources/virtualization-containers/qemu/include/hw/core/split-irq.h`
- **Purpose:** Device state for 1-to-N IRQ splitter (fan-out).
- **Important symbols/config:** `TYPE_SPLIT_IRQ`, `MAX_SPLIT_LINES=16`, `SplitIRQ` with single input semantics and `out_irq[]`.
- **Dependencies:** sysbus/qdev.
- **Integration role:** Canonical way to drive multiple sinks from one source line.
- **Risks/study notes:** Bounded outputs; property validation must enforce `num_lines <= MAX_SPLIT_LINES`.

## `sources/virtualization-containers/qemu/include/hw/core/stream.h`
- **Purpose:** Stream sink interface for backpressure-aware byte pushes.
- **Important symbols/config:** `StreamSinkClass` callbacks `can_push()` and `push()`, helpers `stream_push`, `stream_can_push`.
- **Dependencies:** QOM interface.
- **Integration role:** Used by producer/consumer device links where flow control is needed without full bus protocol.
- **Risks/study notes:** Short writes/zero writes are valid backpressure signals; callers must retry later or register notify callback correctly.

## `sources/virtualization-containers/qemu/include/hw/core/sysbus-fdt.h`
- **Purpose:** API to emit FDT nodes for platform bus and dynamic sysbus devices.
- **Important symbols/config:** `platform_bus_add_all_fdt_nodes(fdt, intc, addr, bus_size, irq_start)`.
- **Dependencies:** `hwaddr`, FDT data structure in implementation.
- **Integration role:** Connects dynamic sysbus composition to guest-visible device tree descriptions.
- **Risks/study notes:** Correct interrupt controller reference and address ranges are essential for guest driver discovery.

## `sources/virtualization-containers/qemu/include/hw/core/sysbus.h`
- **Purpose:** Core API for system-bus devices (MMIO/PIO/IRQ resources, mapping, realization).
- **Important symbols/config:** `SysBusDevice`, `SysBusDeviceClass::explicit_ofw_unit_address`, `sysbus_init_mmio/irq`, `sysbus_mmio_map*`, `foreach_dynamic_sysbus_device`, legacy `sysbus_create_*`.
- **Dependencies:** qdev core, memory API.
- **Integration role:** Primary abstraction for non-discoverable SoC/peripheral devices directly on machine/system bus.
- **Risks/study notes:** Fixed resource caps (`QDEV_MAX_MMIO/PIO`) and index-based APIs need bounds discipline. OFW unit-address callback must be side-effect free.

## `sources/virtualization-containers/qemu/include/hw/core/sysemu-cpu-ops.h`
- **Purpose:** System-emulation-specific CPU operation vtable.
- **Important symbols/config:** `SysemuCPUOps` callbacks for work checking, memory mapping, debug translation, address-space selection, crash info, coredump notes, endian reporting, legacy monitor/migration hooks.
- **Dependencies:** CPU core types, memory/debug/migration structs.
- **Integration role:** Separates target CPU class behavior needed only in system emulation from generic CPU model.
- **Risks/study notes:** Prefer `translate_for_debug` over older debug translation hooks. Some fields are marked legacy and should not be used for new targets.

## `sources/virtualization-containers/qemu/include/hw/core/vmstate-if.h`
- **Purpose:** Interface for objects that expose a VMState identifier string.
- **Important symbols/config:** `TYPE_VMSTATE_IF`, `VMStateIfClass::get_id`, inline `vmstate_if_get_id()`.
- **Dependencies:** QOM interface.
- **Integration role:** Lightweight polymorphic hook for migration/vmstate identification logic in heterogeneous objects.
- **Risks/study notes:** `vmstate_if_get_id()` assumes interface implementation provides `get_id`; null-object handled, but null callback safety depends on class setup.

