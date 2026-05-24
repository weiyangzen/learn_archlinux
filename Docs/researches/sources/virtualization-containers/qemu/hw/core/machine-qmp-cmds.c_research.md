# Research: sources/virtualization-containers/qemu/hw/core/machine-qmp-cmds.c

Source group: `group-036230-c042f4c99d9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/core/Kconfig`
- **Purpose:** Feature toggles for `hw/core` components.
- **Key symbols/config:** `GENERIC_LOADER` defaults `y`; `GUEST_LOADER` requires `TCG && DEVICE_TREE`; `EIF` requires `LIBCBOR && GNUTLS`; `FITLOADER`/`PLATFORM_BUS` depend on device tree support.
- **Dependencies:** Build-time gating on `FDT`, `LIBCBOR`, `GNUTLS`.
- **Integration role:** Drives what `meson.build` compiles and what runtime features exist.
- **Risks:** Mis-set Kconfig can silently drop capabilities (e.g., guest loader, EIF parsing).

### `sources/virtualization-containers/qemu/hw/core/bus.c`
- **Purpose:** Core QOM bus lifecycle, traversal, realization, and reset plumbing.
- **Important symbols:** `qbus_init_internal()`, `qbus_walk_children()`, `bus_set_realized()`, `bus_unparent()`, resettable hooks (`bus_get_reset_state`, `bus_reset_child_foreach`).
- **Dependencies:** QOM object model, resettable interface, RCU/QTAILQ child iteration.
- **Integration role:** Foundation for device tree of buses/devices, hotplug handler link property, and reset propagation.
- **Risks:** Realize/unrealize ordering is subtle; RCU-protected traversal plus mutation must remain carefully separated.

### `sources/virtualization-containers/qemu/hw/core/clock-vmstate.c`
- **Purpose:** Migration state for `Clock` objects.
- **Important symbols:** `vmstate_clock`, subsection `vmstate_muldiv`, `clock_pre_load()`.
- **Dependencies:** VMState migration framework and `Clock` fields (`period`, `multiplier`, `divider`).
- **Integration role:** Ensures migrated clocks restore deterministic timing and scaling.
- **Risks:** Conditional subsection (`needed`) means default values must be correct on load; pre-load reset to `1/1` is critical.

### `sources/virtualization-containers/qemu/hw/core/clock.c`
- **Purpose:** Clock graph implementation (source/child propagation, callbacks, scaling).
- **Important symbols:** `clock_set()`, `clock_set_source()`, `clock_propagate_period()`, `clock_set_mul_div()`, `clock_disconnect()`.
- **Dependencies:** QOM object lifecycle, trace events, `muldiv64`, qtest property exposure.
- **Integration role:** Shared timing primitive used by many devices to model frequency/period relationships.
- **Risks:** Source is immutable (`assert(!clk->source)`), callback lifecycle must avoid dangling parents (`clock_unparent()` clears callback).

### `sources/virtualization-containers/qemu/hw/core/cpu-common.c`
- **Purpose:** Cross-mode CPU base class behavior (create/reset/realize/listing/gdb hooks).
- **Important symbols:** `cpu_create()`, `parse_cpu_option()`, `cpu_exec_realizefn()`, `cpu_exec_unrealizefn()`, `cpu_common_reset_hold/exit`.
- **Dependencies:** QOM `TYPE_CPU`, accelerator hooks, gdbstub, VMState registration, optional plugin hooks (`CONFIG_PLUGIN`).
- **Integration role:** Common CPU object contract used by system and user mode variants.
- **Risks:** Several paths exit process on configuration errors; CPU global feature parsing is one-shot (`cpu_globals_initialized` assert).

### `sources/virtualization-containers/qemu/hw/core/cpu-system.c`
- **Purpose:** System-emulation CPU helpers (MMU/debug translation, VMState, sysemu ops glue).
- **Important symbols:** `cpu_translate_for_debug()`, `cpu_asidx_from_attrs()`, `vmstate_cpu_common`, `cpu_vmstate_register/unregister()`.
- **Dependencies:** `SysemuCPUOps`, TCG-specific post-load behavior (`tlb_flush`, legacy interrupt bit cleanup).
- **Integration role:** Extends CPU core for full-system execution and migration.
- **Risks:** Fallback debug translation assumes page-wide permissions; per-target overrides needed when that assumption fails.

### `sources/virtualization-containers/qemu/hw/core/cpu-user.c`
- **Purpose:** User-mode CPU specialization.
- **Important symbols:** user-only property `prctl-unalign-sigbus`; no-op exec/vmstate hooks.
- **Dependencies:** qdev property system; migration expected to be unmigratable or absent.
- **Integration role:** Alternate build target implementation of CPU helper hooks.
- **Risks:** Behavior divergence from system mode is intentional; callers must not assume vmstate registration exists.

### `sources/virtualization-containers/qemu/hw/core/eif.c`
- **Purpose:** Parse EIF enclave image format, extract kernel/initrd/cmdline, validate CRC, compute hashes/fingerprint.
- **Important symbols:** `read_eif_file()`, `read_eif_header()`, section readers, `get_signature_fingerprint_sha384()`.
- **Dependencies:** zlib CRC32, libCBOR parsing, crypto hash/X509 helpers, temp-file handling.
- **Integration role:** Enables EIF-based confidential workload boot flows.
- **Risks:** Large section buffers are fully malloc’d; strict CBOR shape assumptions; temp-file cleanup correctness is essential on failures.

### `sources/virtualization-containers/qemu/hw/core/eif.h`
- **Purpose:** EIF wire-format structs/constants and `read_eif_file()` API.
- **Important symbols:** `EifHeader`, `EifSectionHeader`, `EifSectionTypes`, `MAX_SECTIONS`.
- **Dependencies:** packed struct layout must match on-disk big-endian format.
- **Integration role:** Contract between EIF parser and callers.
- **Risks:** Any layout drift breaks parsing; caller ownership rules for returned paths/buffers must be followed.

### `sources/virtualization-containers/qemu/hw/core/fw-path-provider.c`
- **Purpose:** Interface wrapper for firmware device path generation.
- **Important symbols:** `fw_path_provider_get_dev_path()`, `fw_path_provider_try_get_dev_path()`, `TYPE_FW_PATH_PROVIDER`.
- **Dependencies:** QOM interface mechanism.
- **Integration role:** Lets buses/devices delegate firmware-path formatting to providers.
- **Risks:** Caller must handle `NULL` when object does not implement interface.

### `sources/virtualization-containers/qemu/hw/core/generic-loader.c`
- **Purpose:** Device-style loader that writes values/images into guest memory and optionally sets CPU PC.
- **Important symbols:** `generic_loader_realize()`, reset callback `generic_loader_reset()`, properties (`addr`, `data`, `data-len`, `file`, `cpu-num`, `force-raw`).
- **Dependencies:** loader helpers (`load_elf_as`, `load_uimage_as`, `load_targphys_hex_as`, raw load), DMA write APIs.
- **Integration role:** Command-line and monitor mechanism for ad-hoc boot/data injection.
- **Risks:** Option combinations are strict; reset-time behavior means writes/PC changes happen on every reset.

### `sources/virtualization-containers/qemu/hw/core/gpio.c`
- **Purpose:** qdev GPIO registration, lookup, connection, alias/pass-through helpers.
- **Important symbols:** `qdev_init_gpio_in/out[_named]`, `qdev_connect_gpio_out_named()`, `qdev_intercept_gpio_out()`, `qdev_pass_gpios()`.
- **Dependencies:** IRQ objects, QOM child/link properties, named GPIO bookkeeping.
- **Integration role:** Standard wiring API used by most emulated devices/controllers.
- **Risks:** Name/index mismatches become asserts; `qdev_pass_gpios()` transfers list ownership between devices.

### `sources/virtualization-containers/qemu/hw/core/guest-loader.c`
- **Purpose:** Hypervisor-oriented guest blob loader plus FDT `/chosen/module@...` metadata injection.
- **Important symbols:** `guest_loader_realize()`, `loader_insert_platform_data()`.
- **Dependencies:** device tree helpers, machine `fdt`, `load_image_targphys_as`.
- **Integration role:** Bootstraps Dom0-like payloads when bypassing firmware/bootloader.
- **Risks:** Requires machine FDT presence; kernel/initrd are mutually exclusive per device instance.

### `sources/virtualization-containers/qemu/hw/core/guest-loader.h`
- **Purpose:** Guest loader state/type declaration.
- **Important symbols:** `GuestLoaderState`, `TYPE_GUEST_LOADER`.
- **Dependencies:** qdev/QOM type macros.
- **Integration role:** Shared struct used by property system and realize logic.
- **Risks:** Minimal; mostly declarative.

### `sources/virtualization-containers/qemu/hw/core/hotplug.c`
- **Purpose:** Hotplug handler interface dispatch helpers.
- **Important symbols:** `hotplug_handler_pre_plug/plug/unplug_request/unplug()`, `TYPE_HOTPLUG_HANDLER`.
- **Dependencies:** QOM interface class.
- **Integration role:** Bus/machine-specific hotplug policy hooks call through here.
- **Risks:** Optional callbacks mean behavior varies by implementation; callers must pass/propagate `Error`.

### `sources/virtualization-containers/qemu/hw/core/irq.c`
- **Purpose:** Core IRQ object allocation, wiring, transformation utilities.
- **Important symbols:** `qemu_set_irq()`, `qemu_allocate_irq(s)`, `qemu_extend_irqs()`, `qemu_irq_invert()`, `qemu_irq_intercept_in()`.
- **Dependencies:** QOM `TYPE_IRQ`, main-loop/irq handler function pointers.
- **Integration role:** Base interrupt signaling primitive used by GPIO and device models.
- **Risks:** Interception rewrites handlers in-place; lifetime/ownership of allocated IRQ arrays must be respected.

### `sources/virtualization-containers/qemu/hw/core/loader-fit.c`
- **Purpose:** FIT (Flattened Image Tree) image loading for kernel and optional FDT.
- **Important symbols:** `load_fit()`, `fit_load_image_alloc()`, `fit_load_kernel()`, `fit_load_fdt()`, config matching via compatibles.
- **Dependencies:** libfdt, zlib gunzip, ROM loader APIs, optional filter callbacks in `fit_loader`.
- **Integration role:** Board boot path for FIT-packaged payloads.
- **Risks:** Compression/address property errors fail boot; decompression cap (`UBOOT_MAX_DECOMPRESSED_BYTES`) can reject large images.

### `sources/virtualization-containers/qemu/hw/core/loader.c`
- **Purpose:** Central executable/ROM/image loader subsystem (ELF, uImage, hex, gzip/zstd payloads, ROM registry/reset).
- **Important symbols:** `load_elf*_as`, `load_uimage_as`, `load_targphys_hex_as`, `rom_add_*`, `rom_check_and_register_reset()`, `rom_ptr_for_as()`.
- **Dependencies:** file I/O, zlib (and optional zstd), memory/address-space APIs, fw_cfg, migration/runstate integration.
- **Integration role:** Shared backend for machine boot artifacts, option ROMs, firmware blobs, monitor/query exposure.
- **Risks:** Address overlap and aliasing complexity; transaction API misuse can leave partial ROM state; reset-time ROM writes are migration-sensitive.

### `sources/virtualization-containers/qemu/hw/core/machine-hmp-cmds.c`
- **Purpose:** Human monitor (HMP) commands for machine/CPU/memory/accelerator info and control.
- **Important symbols:** `hmp_info_cpus`, `hmp_hotpluggable_cpus`, `hmp_info_memdev`, `hmp_system_reset/powerdown/wakeup`, `hmp_nmi`.
- **Dependencies:** QMP backend calls (`qmp_query_*`, `qmp_system_*`), monitor output helpers.
- **Integration role:** CLI-facing operational/debug surface built atop QMP.
- **Risks:** Mostly presentation layer; must keep in sync with QMP schema evolution.

### `sources/virtualization-containers/qemu/hw/core/machine-qmp-cmds.c`
- **Purpose:** QMP implementation for machine/cpu/memory/accelerator introspection and control.
- **Important symbols:** `qmp_query_cpus_fast`, `qmp_query_machines`, `qmp_query_hotpluggable_cpus`, `qmp_query_memdev`, `qmp_x_query_irq`, `qmp_system_reset`.
- **Dependencies:** machine state, object tree traversal, accelerator/NUMA/memory-device subsystems.
- **Integration role:** Programmatic management API consumed by tooling/orchestration.
- **Risks:** “Fast” CPU query intentionally avoids vCPU thread interruption (stale detail tradeoff).

### `sources/virtualization-containers/qemu/hw/core/machine-smp.c`
- **Purpose:** Parse/validate `-smp` topology and cache-topology policy.
- **Important symbols:** `machine_parse_smp_config()`, `machine_parse_smp_cache()`, `machine_check_smp_cache()`.
- **Dependencies:** `MachineClass.smp_props`, QAPI SMP/cache structures.
- **Integration role:** Normalizes user CPU topology into `MachineState.smp` used by board CPU slot creation.
- **Risks:** Omitted-field auto-computation can surprise users; compatibility behavior (`prefer_sockets`) is version-sensitive.

### `sources/virtualization-containers/qemu/hw/core/machine.c`
- **Purpose:** Core machine type framework: class properties, defaults, compat props, initialization/finalization, NUMA/CPU validation.
- **Important symbols:** compat arrays `hw_compat_*`, `machine_run_board_init()`, `qdev_machine_creation_done()`, `machine_query_hotpluggable_cpus()`, numerous property getters/setters.
- **Dependencies:** almost all core subsystems (memory backend, CPUs, NUMA, reset/replay, ROM loader, confidential guest support, QOM).
- **Integration role:** Primary orchestration layer from CLI/QMP config to realized machine.
- **Risks:** High coupling and ordering sensitivity (memdev creation, NUMA finalization, ROM registration, phase transitions).

### `sources/virtualization-containers/qemu/hw/core/meson.build`
- **Purpose:** Build composition for `hw/core` across common/system/user targets.
- **Important symbols/config:** conditional `system_ss.add(when: 'CONFIG_*')`; EIF links `zlib`, `libcbor`, `gnutls`.
- **Dependencies:** Kconfig symbols map directly to compiled objects.
- **Integration role:** Build-time partition between `common_ss`, `system_ss`, `user_ss`.
- **Risks:** Misaligned Kconfig/meson conditions produce missing symbols or dead code paths.

### `sources/virtualization-containers/qemu/hw/core/nmi.c`
- **Purpose:** NMI interface traversal and monitor-trigger dispatch.
- **Important symbols:** `nmi_monitor_handle()`, recursive `object_child_foreach` walk, `TYPE_NMI`.
- **Dependencies:** QOM interface and object tree.
- **Integration role:** Generic “inject NMI” plumbing independent of machine-specific NMI providers.
- **Risks:** Global tree traversal can trigger multiple handlers; first error propagation semantics matter for user-visible behavior.

### `sources/virtualization-containers/qemu/hw/core/null-machine.c`
- **Purpose:** Minimal “none” machine for bare setups/testing.
- **Important symbols:** `machine_none_init()`, `DEFINE_MACHINE_WITH_INTERFACES("none", ...)`.
- **Dependencies:** optional CPU creation, system memory region, board class flags.
- **Integration role:** baseline machine with almost no peripherals; encourages using loader device for kernel/data injection.
- **Risks:** Explicitly rejects `-kernel`; users must understand this machine’s intentionally limited boot path.



