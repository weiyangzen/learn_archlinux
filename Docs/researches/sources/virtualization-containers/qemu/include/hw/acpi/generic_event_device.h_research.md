# Research: sources/virtualization-containers/qemu/include/hw/acpi/generic_event_device.h

Source group: `group-036371-f4ba99b56538`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/acpi-defs.h`
- **Purpose:** Shared ACPI table data-model definitions used when composing RSDP/FADT/SPCR and related structures.
- **Important symbols/config:** `ACPI_FADT_F_*` enum (bit positions for FADT flags), `AcpiRsdpData`, `AcpiGenericAddress`, `AcpiFadtData`, `AcpiGas`, `AcpiSpcrData`, `ACPI_FADT_ARM_PSCI_*`.
- **Dependencies:** Plain C types; consumed heavily by AML/table builder code.
- **Integration role:** Carries machine/platform values into ACPI binary table construction and BIOS linker patching offsets.
- **Risks:** `ACPI_FADT_F_*` are positions, not masks; mixing them up causes invalid FADT flags. Pointer-offset fields (`*_tbl_offset`) require precise linker patch flow.
- **Study notes:** Track where each field is serialized (`build_fadt`, `build_spcr`, `build_rsdp`) and confirm spec revision-dependent fields (`rev`, `minor_ver`) are consistent.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/acpi.h`
- **Purpose:** Core ACPI PM register model + public ACPI helper API for event delivery, SCI handling, and ACPI table list management.
- **Important symbols/config:** `ACPIREGS`, `ACPIPMTimer`, `ACPIPM1EVT`, `ACPIPM1CNT`, `ACPIGPE`; bitmasks like `ACPI_BITMASK_*`; properties `ACPI_PM_PROP_*`; `PM_TIMER_FREQUENCY`.
- **Dependencies:** `MemoryRegion`, `QEMUTimer`, `Notifier`, `qemu_irq`, `AcpiEventStatusBits` from device interface.
- **Integration role:** Shared by PIIX4/ICH9/GED paths to emulate PM1/GPE/PM timer and trigger SCI/power actions.
- **Risks:** Fixed-register bit semantics are guest-visible ABI; regressions can break suspend/resume or hotplug signaling.
- **Study notes:** Map callers of `acpi_update_sci`, `acpi_pm1_cnt_update`, and `acpi_send_event` to understand interrupt/event propagation.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/acpi_aml_interface.h`
- **Purpose:** QOM interface for devices that contribute device-specific AML into ACPI scopes.
- **Important symbols/config:** `TYPE_ACPI_DEV_AML_IF`, `AcpiDevAmlIfClass::build_dev_aml`, inline helpers `get_dev_aml_func`, `call_dev_aml_func`, `qbus_build_aml`.
- **Dependencies:** QOM (`object_dynamic_cast`), `Aml` builder API, `DeviceState`/`BusState`.
- **Integration role:** Enables generic ACPI assembly code to call per-device AML generation without hardcoding device internals.
- **Risks:** Missing/NULL interface implementation silently skips AML for that device.
- **Study notes:** Audit devices implementing this interface and where `qbus_build_aml` iterates buses.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/acpi_dev_interface.h`
- **Purpose:** Generic ACPI runtime device interface for OSPM status reporting and guest event injection.
- **Important symbols/config:** `AcpiEventStatusBits` (guest ABI values), `TYPE_ACPI_DEVICE_IF`, `AcpiDeviceIfClass::{ospm_status, send_event}`.
- **Dependencies:** QAPI ACPI types (`ACPIOSTInfoList`), QOM/qdev.
- **Integration role:** Uniform contract for PM/hotplug-capable devices (PIIX4/ICH9/GED etc.) to expose _OST and event behavior.
- **Risks:** Enum values explicitly ABI-stable; any change breaks guest firmware/OS expectations.
- **Study notes:** Trace implementations of `ospm_status` and `send_event` to correlate with AML methods and QMP hotplug flows.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/aml-build.h`
- **Purpose:** Main AML and ACPI table construction API (DSL-like object builders plus table serialization helpers).
- **Important symbols/config:** `Aml`/`AmlBlockFlags`; extensive AML enums; `AcpiBuildTables`, `AcpiTable`; table filenames (`ACPI_BUILD_*`); builders (`build_fadt`, `build_spcr`, `build_rsdt/xsdt`, `build_*` for SRAT/SLIT/PPTT/TPM2).
- **Dependencies:** `acpi-defs.h`, `bios-linker-loader.h`, CPU topology types, GLib containers.
- **Integration role:** Central point where machine/device state becomes ACPI AML and table blobs exported via fw_cfg/loader.
- **Risks:** High coupling to ACPI binary format; length/checksum/offset mistakes are catastrophic and hard to debug.
- **Study notes:** Follow lifecycle: `acpi_build_tables_init` → `acpi_table_begin/end` → linker commands; inspect how `build_append_gas_from_struct` bridges data structs to bytes.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/bios-linker-loader.h`
- **Purpose:** Interface for BIOS linker-loader command generation (allocation, checksums, pointer patching).
- **Important symbols/config:** `BIOSLinker {cmd_blob,file_list}`, `bios_linker_loader_add_pointer`, `write_pointer`, `add_checksum`, `alloc`.
- **Dependencies:** GLib arrays; consumed by ACPI/table builders.
- **Integration role:** Defers final pointer/address fixups to firmware-loader stage so tables can reference each other correctly.
- **Risks:** Wrong patch sizes/offsets can corrupt table references; distinction between `add_pointer` and immediate `write_pointer` matters.
- **Study notes:** Inspect loader command encoding and when `can_write_pointer()` is false to understand fallback behavior.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/cpu.h`
- **Purpose:** Modern ACPI CPU hotplug state model, callbacks, AML generation hooks, and migration glue.
- **Important symbols/config:** `CPUHotplugState`, `AcpiCpuStatus`, `ACPI_CPU_HOTPLUG_REG_LEN`, `CPUHotplugFeatures`, `build_cpus_aml`, VMState macro.
- **Dependencies:** `acpi.h`, `aml-build.h`, board/hotplug core, QAPI ACPI types.
- **Integration role:** Handles CPU add/remove orchestration between QMP/hotplug handlers, ACPI control register, and guest AML methods.
- **Risks:** Hotplug state transitions (`is_inserting`, `is_removing`, `fw_remove`) and _OST values must stay synchronized with guest actions.
- **Study notes:** Compare with legacy CPU hotplug path (`cpu_hotplug.h`) and inspect migration fields for compatibility constraints.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/cpu_hotplug.h`
- **Purpose:** Legacy ACPI CPU hotplug interface (GPE-based) and bridge to modern CPU hotplug model.
- **Important symbols/config:** `AcpiCpuHotplug` with `sts[ACPI_GPE_PROC_LEN]`, `legacy_acpi_cpu_plug_cb`, `acpi_switch_to_modern_cphp`, `build_legacy_cpu_hotplug_aml`.
- **Dependencies:** `pc-hotplug.h`, `cpu.h`, `acpi.h`, `aml-build.h`.
- **Integration role:** Supports older firmware/guest models while enabling migration toward modern CPU hotplug register interface.
- **Risks:** Dual-path support can introduce divergent behavior between legacy and modern AML/event delivery.
- **Study notes:** Identify machine types still using legacy flow and when `acpi_switch_to_modern_cphp` is invoked.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/cxl.h`
- **Purpose:** ACPI hooks for CXL platform description and control methods.
- **Important symbols/config:** `cxl_build_cedt`, `build_cxl_osc_method`, `build_cxl_dsm_method`.
- **Dependencies:** BIOS linker and CXL core state (`CXLState`).
- **Integration role:** Adds CEDT plus `_OSC`/`_DSM` AML pieces so guest OS can discover/manage CXL fabric features.
- **Risks:** ACPI/CXL spec drift can break OS enablement if method semantics/tables mismatch expected revisions.
- **Study notes:** Read implementation with CXL host-bridge AML generation to see namespace placement and negotiation flags.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/erst.h`
- **Purpose:** ERST table build entry point and helper to locate `acpi-erst` device.
- **Important symbols/config:** `build_erst(...)`, `TYPE_ACPI_ERST`, `find_erst_dev()`.
- **Dependencies:** BIOS linker, QOM object resolution.
- **Integration role:** Connects optional ERST device presence to ACPI ERST publication.
- **Risks:** `find_erst_dev()` returns non-NULL only for exactly one matching device; multi-instance/missing-device scenarios can silently disable ERST.
- **Study notes:** Verify caller logic handles NULL and multi-device ambiguity explicitly.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/generic_event_device.h`
- **Purpose:** Defines ACPI GED device model (hardware-reduced event aggregator) and AML builder hooks.
- **Important symbols/config:** `AcpiGedState`, GED MMIO offsets, sleep/reset register constants, event bitmap bits (`ACPI_GED_*_EVT`), AML names (`GED`, `EREG`, `ESEL`).
- **Dependencies:** SysBus, memory/cpu/pci hotplug, GHES, QOM.
- **Integration role:** Single interrupt + selector register multiplexes many platform events into `_EVT` AML handling.
- **Risks:** Event bitmap/method mismatch can drop or mis-handle hotplug/power/error notifications.
- **Study notes:** Trace `build_ged_aml` and runtime MMIO writes to confirm event bit-to-method dispatch alignment.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/ghes.h`
- **Purpose:** APEI/GHES interfaces for building HEST and recording CPER errors for guests.
- **Important symbols/config:** `AcpiGhesNotifyType`, `AcpiGhesSourceID`, `AcpiGhesState` (`hest_addr_le`, `hw_error_le`, `use_hest_addr`), APIs for HEST/fw_cfg/error injection.
- **Dependencies:** BIOS linker, notifier list, error/QAPI plumbing.
- **Integration role:** Publishes hardware error interfaces and stores guest-consumable error records.
- **Risks:** Versioned behavior (`use_hest_addr` default changes noted for QEMU 9.x vs 10.x) can affect migration/backward compatibility.
- **Study notes:** Check machine-type compatibility code and where source IDs are allocated for sync/QMP paths.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/ich9.h`
- **Purpose:** ICH9 LPC PM/ACPI emulation state and lifecycle hooks.
- **Important symbols/config:** `ICH9LPCPMRegs` (ACPI regs, SMI regs, timers, hotplug states, TCO state), `ACPI_PCIHP_ADDR_ICH9`, property `ACPI_PM_PROP_TCO_ENABLED`, init/hotplug callbacks.
- **Dependencies:** ACPI core, CPU/memory/PCI hotplug modules, TCO module.
- **Integration role:** Main ACPI PM backend for Q35/ICH9-style machines.
- **Risks:** Complex combined state (SCI/SMI/timers/hotplug) increases regression surface; duplicate include of `cpu.h` is benign but indicates header hygiene issue.
- **Study notes:** Focus on I/O space update path and SMM compatibility toggles (`smm_enabled`, `smm_compat`).

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/ich9_tco.h`
- **Purpose:** ICH9 TCO watchdog/timer register model and APIs.
- **Important symbols/config:** TCO register offsets/bit masks (`TCO_*`), `TCO_TICK_NSEC`, `TCOIORegs`, `acpi_pm_tco_init`, VMState descriptor.
- **Dependencies:** `MemoryRegion`, migration VMState, `QEMUTimer`.
- **Integration role:** Optional watchdog functionality integrated into ICH9 PM block.
- **Risks:** Timer emulation accuracy and status-bit write masks are guest-visible; lock/halt semantics must match hardware behavior.
- **Study notes:** Review read/write handlers to confirm mask enforcement and timeout counter behavior.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/ich9_timer.h`
- **Purpose:** API for additional ICH9 PM timers (SW SMI and periodic).
- **Important symbols/config:** `ich9_pm_update_swsmi_timer`, `ich9_pm_swsmi_timer_init`, `ich9_pm_update_periodic_timer`, `ich9_pm_periodic_timer_init`.
- **Dependencies:** `ICH9LPCPMRegs` from `ich9.h`.
- **Integration role:** Splits timer-specific logic out of main ICH9 PM module for cleaner organization.
- **Risks:** Enable/disable race or reset-order issues can cause extra SMIs or missing periodic events.
- **Study notes:** Correlate with `swsmi_timer_enabled`/`periodic_timer_enabled` fields in `ICH9LPCPMRegs`.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/ipmi.h`
- **Purpose:** Declares ACPI AML builder callback for IPMI device exposure.
- **Important symbols/config:** `build_ipmi_dev_aml(AcpiDevAmlIf *adev, Aml *scope)`.
- **Dependencies:** ACPI AML interface types.
- **Integration role:** IPMI device plugs into generic AML interface framework to emit namespace objects/methods.
- **Risks:** Minimal header-level risk; correctness depends entirely on implementation and interface hookup.
- **Study notes:** Verify IPMI device class registers `AcpiDevAmlIf` and calls this builder.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/memory_hotplug.h`
- **Purpose:** ACPI memory hotplug state model, callbacks, AML generation entry points.
- **Important symbols/config:** `MemStatus`, `MemHotplugState`, constants (`MEMORY_SLOT_SCAN_METHOD`, `MEMORY_DEVICES_CONTAINER`, `MEMORY_HOTPLUG_IO_LEN`), VMState macro.
- **Dependencies:** QAPI ACPI types, qdev/hotplug, ACPI core, AML builder.
- **Integration role:** Bridges DIMM lifecycle events to ACPI register protocol and guest AML scanning/OST reporting.
- **Risks:** Slot indexing/count and `is_enabled`/`is_removing` transitions are critical for guest consistency and migration.
- **Study notes:** Inspect AML methods generated by `build_memory_hotplug_aml` and callbacks used by machine hotplug handlers.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/pc-hotplug.h`
- **Purpose:** Shared constant definitions for ACPI hotplug, intentionally C+ASL compatible.
- **Important symbols/config:** `ACPI_CPU_HOTPLUG_ID_LIMIT`, `ACPI_GPE_PROC_LEN`, I/O base constants (`ICH9_CPU_HOTPLUG_IO_BASE`, `PIIX4_CPU_HOTPLUG_IO_BASE`, `ACPI_MEMORY_HOTPLUG_BASE`), `CPU_HOTPLUG_RESOURCE_DEVICE`.
- **Dependencies:** None beyond preprocessor.
- **Integration role:** Common ABI/control-region constants used by both firmware AML and QEMU C code.
- **Risks:** Header note is strict; adding non-`#define` constructs can break ASL include flow.
- **Study notes:** Validate constant usage across AML templates and MMIO/IO handlers.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/pci.h`
- **Purpose:** PCI-focused ACPI table/AML builder declarations.
- **Important symbols/config:** `AcpiMcfgInfo`, `build_mcfg`, `build_pci_bridge_aml`, `build_srat_generic_affinity_structures`, `_OSC` and EDSM AML helpers.
- **Dependencies:** BIOS linker, ACPI AML interface.
- **Integration role:** Publishes PCI config space mapping (MCFG) and policy/control methods for PCIe features.
- **Risks:** `_OSC` behavior directly influences native vs firmware PCIe control; wrong flags can break hotplug/AER ownership.
- **Study notes:** Compare `_OSC` method output with machine option `enable_native_pcie_hotplug`.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/pcihp.h`
- **Purpose:** ACPI PCI hotplug runtime state + callbacks + AML construction API.
- **Important symbols/config:** Register layout constants (`ACPI_PCIHP_SEJ_BASE`, `BNMR_BASE`, `ACPI_PCIHP_SIZE`), `AcpiPciHpState`, bus limits/defaults, VMState macro.
- **Dependencies:** ACPI core, AML builder, hotplug core.
- **Integration role:** Implements QEMU↔firmware PCI hotplug protocol described in project docs.
- **Risks:** Bus indexing (`ACPI_PCIHP_MAX_HOTPLUG_BUS`) and bridge/root-hotplug mode flags must match generated AML namespace.
- **Study notes:** Inspect docs/specs/acpi_pci_hotplug.rst and ensure callbacks are wired in machine hotplug handler chain.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/piix4.h`
- **Purpose:** PIIX4 PM/ACPI device state definition.
- **Important symbols/config:** `PIIX4PMState` with ACPI regs (`ar`), APM/SMBus integration, SMI/SCI lines, CPU/memory/PCI hotplug state, S3/S4 config.
- **Dependencies:** PCI core, ACPI core/hotplug modules, PM SMBus, APM.
- **Integration role:** Legacy PC chipset ACPI backend (i440fx/PIIX4 machine family).
- **Risks:** Coexistence of APM, SMM compatibility, and ACPI pathways can produce subtle power-management behavior differences vs ICH9.
- **Study notes:** Compare with `ICH9LPCPMRegs` to understand legacy-vs-modern machine differences.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/tpm.h`
- **Purpose:** TPM ACPI-related register/bitfield constants for TIS/CRB/I2C interfaces and PPI AML integration.
- **Important symbols/config:** Extensive `TPM_TIS_*`, `TPM_CRB_*`, `TPM_PPI_*`, `REG32/FIELD` definitions, `tpm_build_ppi_acpi`.
- **Dependencies:** Registerfield macros, AML builder, TPM core (`TPMIf`), hwaddr; gated by `#ifdef CONFIG_TPM`.
- **Integration role:** Provides shared canonical constants used by TPM device emulation and ACPI table/AML generation.
- **Risks:** Constant mismatch with TCG specs or guest kernel expectations causes TPM driver incompatibility; compile-time gating can hide missing coverage.
- **Study notes:** Track which constants are consumed by emulator logic vs AML/table emitters; validate TPM 1.2 vs 2.0 capability flags.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/utils.h`
- **Purpose:** Utility declaration for adding ACPI-related ROM/fw_cfg blobs.
- **Important symbols/config:** `acpi_add_rom_blob(FWCfgCallback, opaque, GArray *blob, const char *name)`.
- **Dependencies:** `FWCfgState`/fw_cfg and `MemoryRegion`.
- **Integration role:** Helper used by ACPI producers to register generated binary blobs for firmware consumption.
- **Risks:** Blob lifetime/update callback correctness affects guest-visible ACPI data consistency.
- **Study notes:** Check ownership semantics of returned `MemoryRegion*` in implementations/callers.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/vmclock.h`
- **Purpose:** VMClock ACPI-exposed device definition and table build API.
- **Important symbols/config:** `TYPE_VMCLOCK`, fixed MMIO region (`VMCLOCK_ADDR`, `VMCLOCK_SIZE`), `VmclockState`, `find_vmclock_dev`, `vmclock_build_acpi`.
- **Dependencies:** BIOS linker, qdev/QOM, UUID types.
- **Integration role:** Optional paravirtual clock page device with corresponding ACPI description.
- **Risks:** Fixed address assumptions can conflict with platform maps if not coordinated.
- **Study notes:** Inspect AML/table artifacts produced by `vmclock_build_acpi` and whether device is machine-optional.

### FILE: `sources/virtualization-containers/qemu/include/hw/acpi/vmgenid.h`
- **Purpose:** VM Generation ID device definitions, fw_cfg file names, and ACPI integration APIs.
- **Important symbols/config:** `TYPE_VMGENID`, fw_cfg filenames, `VMGENID_FW_CFG_SIZE`, `VMGENID_GUID_OFFSET`, `VmGenIdState`, `vmgenid_build_acpi`, `vmgenid_add_fw_cfg`.
- **Dependencies:** BIOS linker, qdev/QOM, UUID, fw_cfg.
- **Integration role:** Exposes guest-visible VM generation GUID for snapshot/clone detection workflows.
- **Risks:** GUID/address packing (`vmgenid_addr_le`) and offset conventions are guest ABI-sensitive.
- **Study notes:** Verify how GUID updates propagate to fw_cfg and AML/SDT consumers across reset/migration.

