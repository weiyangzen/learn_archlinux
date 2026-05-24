# Research: sources/virtualization-containers/qemu/hw/acpi/acpi-mem-hotplug-stub.c

Source group: `group-036208-14b151b3e9eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/Kconfig`
- **Purpose:** Build-time feature graph for QEMU ACPI support and subfeatures (x86 ACPI, hotplug, APEI/GHES, CXL, ERST, VMGENID/VMCLOCK).
- **Important symbols/config:** `ACPI`, `ACPI_X86`, `ACPI_ICH9`, `ACPI_PIIX4`, `ACPI_CPU_HOTPLUG`, `ACPI_MEMORY_HOTPLUG`, `ACPI_PCIHP`, `ACPI_APEI`, `GHES_CPER`, `ACPI_ERST`, `ACPI_CXL`, `ACPI_HW_REDUCED`.
- **Dependencies:** Uses `select` aggressively; hard deps include `PCI`, `PC`, and `MEM_DEVICE`.
- **Integration role:** Decides whether real implementations or `*-stub.c` fallbacks are compiled and linked.
- **Risks:** `select` can force-enable deep feature chains; easy to accidentally include unsupported paths if board assumptions differ.
- **Study notes:** Map each symbol to corresponding source pair (`foo.c` + `foo-stub.c`) to understand build matrix.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/acpi-cpu-hotplug-stub.c`
- **Purpose:** No-op fallback when ACPI CPU hotplug is disabled.
- **Important symbols/config:** Exports `vmstate_cpu_hotplug` declaration and empty callbacks (`acpi_cpu_plug_cb`, `acpi_cpu_unplug_*`, etc.).
- **Dependencies:** Includes `hw/acpi/cpu.h` + VMState headers to satisfy link/interface contracts.
- **Integration role:** Allows generic hotplug call sites to link regardless of ACPI feature set.
- **Risks:** Silent no-op behavior can hide misconfiguration during testing.
- **Study notes:** Compare against `cpu.c` to see full protocol/state semantics.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/acpi-mem-hotplug-stub.c`
- **Purpose:** Stubbed memory hotplug ACPI hooks.
- **Important symbols/config:** `vmstate_memory_hotplug`, `acpi_memory_hotplug_init`, OSPM status/reporting callbacks.
- **Dependencies:** `hw/acpi/memory_hotplug.h`, VMState types.
- **Integration role:** Keeps GED/board code callable without memory hotplug implementation.
- **Risks:** No explicit errors; guest-visible behavior simply absent.
- **Study notes:** Cross-read with real memory hotplug file for event bit semantics.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/acpi-nvdimm-stub.c`
- **Purpose:** Stub for NVDIMM ACPI plug callback.
- **Important symbols/config:** `nvdimm_acpi_plug_cb()` empty body.
- **Dependencies:** Hotplug and NVDIMM headers.
- **Integration role:** Keeps generic hotplug path type-safe when ACPI NVDIMM support is off.
- **Risks:** NVDIMM hotplug events can be dropped with no warning.
- **Study notes:** Check where GED routes `TYPE_NVDIMM` to this callback.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/acpi-pci-hotplug-stub.c`
- **Purpose:** Stub for ACPI PCI hotplug controller.
- **Important symbols/config:** `vmstate_acpi_pcihp_pci_status`, init/plug/unplug/reset functions; `acpi_pcihp_is_hotpluggable_bus()` returns `true`.
- **Dependencies:** `hw/acpi/pcihp.h`, VMState framework.
- **Integration role:** Preserves API surface for hotplug handler integration.
- **Risks:** Returning `true` for hotpluggable bus in stub may mask missing implementation.
- **Study notes:** Verify callers rely on behavior or only on symbol presence.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/acpi-qmp-cmds.c`
- **Purpose:** QMP endpoint for ACPI OSPM status (`query-acpi-ospm-status`).
- **Important symbols/config:** `qmp_query_acpi_ospm_status()`, `TYPE_ACPI_DEVICE_IF`.
- **Dependencies:** QOM path resolution, ACPI device interface class method `ospm_status`.
- **Integration role:** Bridges internal ACPI hotplug status to management plane.
- **Risks:** Uses first resolved ACPI device interface object; ambiguity handling is minimal.
- **Study notes:** Follow `ACPIOSTInfoList` producers in CPU/mem/GED implementations.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/acpi-stub.c`
- **Purpose:** Global ACPI fallback for non-ACPI platforms.
- **Important symbols/config:** global `acpi_tables`, `acpi_tables_len`; `acpi_builtin()` returns `false`; `acpi_table_add()` aborts.
- **Dependencies:** `hw/acpi/acpi.h`.
- **Integration role:** Distinguishes “ACPI unavailable” at runtime while preserving ABI.
- **Risks:** `g_assert_not_reached()` in `acpi_table_add` is hard-fail if mistakenly called.
- **Study notes:** Compare with `core.c` real globals/functions.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/acpi-x86-stub.c`
- **Purpose:** x86 ACPI helper stub.
- **Important symbols/config:** `acpi_get_i386_pci_host()` returns `NULL`.
- **Dependencies:** i386 ACPI build header.
- **Integration role:** Allows non-x86/disabled builds to compile against x86 ACPI hooks.
- **Risks:** Caller must null-check; otherwise null deref paths possible.
- **Study notes:** Find non-stub implementation in x86 ACPI build files.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/acpi_interface.c`
- **Purpose:** Registers ACPI QOM interfaces.
- **Important symbols/config:** `TYPE_ACPI_DEVICE_IF`, `TYPE_ACPI_DEV_AML_IF`, class sizes for interface vtables.
- **Dependencies:** QOM type system (`type_register_static`, `type_init`).
- **Integration role:** Enables polymorphic ACPI event/status and AML hooks across device types.
- **Risks:** Interface registration is foundational; wrong class sizing breaks runtime casts.
- **Study notes:** Track implementers in GED and device-specific ACPI code.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/aml-build-stub.c`
- **Purpose:** Stub AML builder API for non-ACPI builds.
- **Important symbols/config:** Large set of `aml_*` constructors return `NULL`; `aml_append()` no-op.
- **Dependencies:** `hw/acpi/aml-build.h`.
- **Integration role:** Keeps ACPI table construction call sites linkable without functional AML emission.
- **Risks:** If accidentally invoked in active ACPI path, behavior degrades silently.
- **Study notes:** Real semantics are entirely in `aml-build.c`.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/aml-build.c`
- **Purpose:** Core ACPI/AML construction library plus table emit helpers (RSDP/RSDT/XSDT/FADT/PPTT/SLIT/SRAT/SPCR/TPM2/CRS, etc.).
- **Important symbols/config:** `Aml` allocator lifecycle (`init_aml_allocator`/`free_aml_allocator`), `build_append_*` primitives, ACPI table helpers, large `aml_*` opcode/resource constructors.
- **Dependencies:** GLib arrays/ptr arrays, ACPI spec encodings, BIOS linker-loader, NUMA/machine topology, PCI topology, TPM optional path, AML interface callbacks.
- **Integration role:** Shared backend used by multiple machine types and feature modules (CPU hotplug AML, CXL tables, GHES/ERST table emission support paths).
- **Risks:** Heavy spec-coupled binary encoding with many `assert`s; allocator uses global `alloc_list` (not re-entrant/thread-safe); subtle off-by-one in package/range encoding can corrupt guest firmware view.
- **Study notes:** Best read in layers: byte-encoding primitives -> AML term constructors -> high-level ACPI table builders.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/bios-linker-loader.c`
- **Purpose:** Builds fw_cfg linker command stream so guest firmware can allocate ACPI blobs, patch pointers, and compute checksums.
- **Important symbols/config:** `BIOSLinkerLoaderEntry` commands (`ALLOCATE`, `ADD_POINTER`, `ADD_CHECKSUM`, `WRITE_POINTER`), `bios_linker_loader_*` API.
- **Dependencies:** fw_cfg availability and DMA capability for write-back pointer mode.
- **Integration role:** Decouples host-side table composition from final guest-physical placement.
- **Risks:** Relies on asserts for bounds/invariants; malformed sequencing or missing allocations is fatal in debug and undefined in release assumptions.
- **Study notes:** Follow call sites in `aml-build.c`, `ghes.c`, `erst.c` to see real command ordering expectations.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/core.c`
- **Purpose:** ACPI runtime core: custom table ingestion, PM/GPE register emulation, SCI signaling, wake/suspend interactions.
- **Important symbols/config:** global table store (`acpi_tables*`), `acpi_table_install/add`, PM1/PMTMR/GPE handlers, `acpi_update_sci`, wakeup notifier, S-state/shutdown handling.
- **Dependencies:** fw_cfg, QAPI events, runstate, memory regions, timers, ACPI device interface.
- **Integration role:** Central glue between ACPI firmware tables/options and live guest ACPI hardware behavior.
- **Risks:** Global mutable table storage; malformed `-acpitable` input can affect all tables; PM state transitions are timing-sensitive and guest-visible.
- **Study notes:** Pair with board code to see where PM IO regions are mapped and SCI IRQ is wired.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/cpu.c`
- **Purpose:** ACPI CPU hotplug backend (IO/MMIO protocol, migration state, AML generation for OSPM interaction).
- **Important symbols/config:** register offsets/commands (`CPHP_*`), VMState descriptions, callbacks (`acpi_cpu_*`), AML methods (`CSTA`, `CSCN`, `_EJ0`, `_OST`, etc.).
- **Dependencies:** machine `possible_cpu_arch_ids`, hotplug handler APIs, QAPI ACPI OST events, AML builder.
- **Integration role:** Connects runtime CPU add/remove events with guest AML control flow and OS notification model.
- **Risks:** Protocol is stateful and lock-dependent; selector/command misuse can desync events; AML batching logic assumes CPU ID ordering contract from machine class.
- **Study notes:** Understand both sides: register emulation (`cpu_hotplug_rd/wr`) and generated AML scanner method.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/cxl-stub.c`
- **Purpose:** Stub for CXL ACPI `_OSC` generation.
- **Important symbols/config:** `build_cxl_osc_method()` hard-fails via `g_assert_not_reached()`.
- **Dependencies:** CXL ACPI headers.
- **Integration role:** Prevents accidental CXL ACPI use when feature is disabled.
- **Risks:** Any call into this path is immediate abort.
- **Study notes:** Real implementation is in `cxl.c`.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/cxl.c`
- **Purpose:** CXL ACPI support: `_DSM` for QTG, `_OSC` negotiation, CEDT table generation (CHBS/CFMWS).
- **Important symbols/config:** `build_cxl_dsm_method`, `build_cxl_osc_method`, `cxl_build_cedt`, helper encodings for fixed windows/host bridges.
- **Dependencies:** CXL core state (`CXLState`, fixed windows), PXB CXL host bridges, AML builder, BIOS linker.
- **Integration role:** Exposes CXL platform capabilities/topology to guest OS through standard ACPI objects/tables.
- **Risks:** Several policy values are static/simplified (e.g., QTG recommendations, restrictions flags); mismatches with real hardware expectations may affect OS policy decisions.
- **Study notes:** Cross-reference CXL spec sections noted in comments; verify how host bridge UIDs map to bus numbers.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/erst.c`
- **Purpose:** Full ACPI ERST PCI device implementation with backend record store, ACPI table emission, and runtime action interpreter.
- **Important symbols/config:** ERST action/status/instruction enums, `ERSTDeviceState`, BAR0 regs + BAR1 exchange buffer, storage header/map format, `build_erst()`.
- **Dependencies:** PCI device model, host memory backend (`memdev`), migration VMState, AML/ACPI builder and BIOS linker.
- **Integration role:** Provides guest-visible persistent error record serialization path compliant with ACPI ERST model.
- **Risks:** Backend format/version assumptions are strict; record parsing trusts CPER offsets/length checks but still sensitive to malformed payloads; action semantics concentrated in one register write path.
- **Study notes:** Read in order: storage header validation -> read/write/clear ops -> register dispatcher -> ACPI table instruction generation.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/generic_event_device.c`
- **Purpose:** ACPI GED device implementation for hardware-reduced platforms; multiplexes hotplug/power/error events through one interrupt + selector register.
- **Important symbols/config:** `ged_supported_events`, `build_ged_aml`, event MMIO handlers, hotplug callbacks, AcpiDeviceIf hooks (`send_event`, `ospm_status`), VMState subsections.
- **Dependencies:** ACPI memory/CPU/PCI hotplug modules, NVDIMM hook, GHES state, SysBus IRQ/MMIO, runstate reset/shutdown APIs.
- **Integration role:** Main ACPI event concentrator on ARM/virt-style platforms; links runtime events to AML `_EVT`.
- **Risks:** Event bitmap misconfiguration causes abort; selector is OR-accumulated and cleared on read, so event coalescing/loss behavior matters under bursty events.
- **Study notes:** Track board wiring of GED MMIO/IRQ and `ged-event` property to understand enabled paths.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/ghes-stub.c`
- **Purpose:** Stub GHES runtime API when APEI/GHES is not compiled.
- **Important symbols/config:** `acpi_ghes_memory_errors()` aborts; `acpi_ghes_get_state()` returns `NULL`.
- **Dependencies:** `hw/acpi/ghes.h`.
- **Integration role:** Keeps call sites buildable; signals feature absence.
- **Risks:** Any non-guarded call to memory error injection aborts.
- **Study notes:** Ensure callers check `acpi_ghes_get_state()` before injection.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/ghes.c`
- **Purpose:** GHES/HEST table building and runtime CPER recording into guest memory via fw_cfg-published buffers.
- **Important symbols/config:** fw_cfg file names (`etc/hardware_errors*`, `etc/acpi_table_hest_addr`), `acpi_build_hest`, `ghes_record_cper_errors`, notifier list, source-offset resolution.
- **Dependencies:** AML/ACPI builders, BIOS linker loader, fw_cfg callbacks, physical memory read/write helpers, GED for state hosting.
- **Integration role:** Enables guest OS APEI error handling and host-initiated error signaling.
- **Risks:** Tight coupling to table layout offsets and source types (currently GHESv2-focused); read-ack protocol can block new injections if guest does not acknowledge previous error.
- **Study notes:** Use the documented memory map (`docs/specs/acpi_hest_ghes.rst` referenced in comments) while tracing offset math.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/ghes_cper.c`
- **Purpose:** QMP CPER injection entrypoint for GHESv2 using base64 payload.
- **Important symbols/config:** `qmp_inject_ghes_v2_error`, `qbase64_decode`, `ACPI_HEST_SRC_ID_QMP`.
- **Dependencies:** GHES state retrieval/recording, QAPI command surface for ACPI HEST.
- **Integration role:** Management-plane hook to push synthetic CPER errors into guest GHES path.
- **Risks:** If GHES state absent, function exits quietly; payload validity relies on downstream record checks.
- **Study notes:** Validate expected error propagation via `Error **errp` and QMP reply behavior.

## FILE: `sources/virtualization-containers/qemu/hw/acpi/ghes_cper_stub.c`
- **Purpose:** Stub QMP GHES CPER injection when feature not compiled.
- **Important symbols/config:** `qmp_inject_ghes_v2_error()` returns explicit error message.
- **Dependencies:** QAPI error API.
- **Integration role:** Clear runtime feedback for unavailable GHES QMP feature.
- **Risks:** None beyond feature unavailability.
- **Study notes:** Useful as compile-time capability signal in integration tests.

