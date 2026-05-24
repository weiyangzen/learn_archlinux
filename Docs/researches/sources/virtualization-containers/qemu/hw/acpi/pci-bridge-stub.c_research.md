# Research: sources/virtualization-containers/qemu/hw/acpi/pci-bridge-stub.c

Source group: `group-036209-31b86a6aa988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/acpi/hmat.c`
- **Purpose:** Emits ACPI HMAT table payloads (MPDA, latency/bandwidth, memory-side cache) from QEMU NUMA state.
- **Important symbols/config:** `build_hmat_mpda()`, `build_hmat_lb()`, `build_hmat_cache()`, `hmat_build_table_structs()`, `build_hmat()`, `HMAT_PROXIMITY_INITIATOR_VALID`, `HMAT_LB_*`, `MAX_NODES`.
- **Dependencies:** `system/numa.h` (NUMA topology + HMAT inputs), ACPI builders in `aml-build.h`, units (`MiB`), BIOS linker/table header flow.
- **Integration role:** Converts runtime NUMA/hmat options into spec-ordered HMAT subtables used by guest NUMA placement logic.
- **Risks:** LB entries are `uint16_t` ratios (`data/base`) and can truncate/overflow; assumes target proximity domains map to node index; node filtering is Linux-specific behavior coupling.
- **Study notes:** Compare field layout against ACPI 6.3 tables 5-145/146/147 and validate guest parser expectations for base-unit conversions.

### `sources/virtualization-containers/qemu/hw/acpi/hmat.h`
- **Purpose:** Public HMAT ACPI build interface and flag definition.
- **Important symbols/config:** `HMAT_PROXIMITY_INITIATOR_VALID`, `build_hmat(...)`.
- **Dependencies:** `bios-linker-loader.h`, `system/numa.h`.
- **Integration role:** Entry point used by ACPI table assembly paths when `CONFIG_ACPI_HMAT` is enabled.
- **Risks:** Minimal; correctness depends on callers passing coherent NUMA/HMAT structures.
- **Study notes:** Follow call sites in machine ACPI build paths to see when HMAT is conditionally emitted.

### `sources/virtualization-containers/qemu/hw/acpi/ich9.c`
- **Purpose:** ICH9 ACPI PM core: PM/GPE/SMI I/O handlers, reset/init, migration state, and device hotplug glue (PCI/CPU/memory/NVDIMM).
- **Important symbols/config:** `ich9_pm_init()`, `ich9_pm_iospace_update()`, `pm_reset()`, `vmstate_ich9_pm` plus subsections (`memhp`, `tco`, `cpuhp`, `pcihp`), property adders, hotplug callbacks.
- **Dependencies:** ACPI core helpers, `ich9_tco`, `ich9_timer`, PCI bus/device APIs, hotplug subsystems, migration VMState.
- **Integration role:** Central ACPI PM block for ICH9 LPC southbridge machine types; drives SCI/SMI behavior and forwards hotplug lifecycle to specialized modules.
- **Risks:** Firmware feature negotiation gates CPU hot(un)plug with SMI and can reject operations; PM I/O remap correctness is migration-critical; partial feature toggles (TCO/pcihp) alter VMState shape.
- **Study notes:** Trace interaction with AML regions exposed by board ACPI tables and verify SMI status/mask semantics against chipset docs.

### `sources/virtualization-containers/qemu/hw/acpi/ich9_tco.c`
- **Purpose:** Emulates ICH9 TCO watchdog registers, timer behavior, SMI signaling, and watchdog-triggered action.
- **Important symbols/config:** `tco_timer_reload()`, `tco_timer_expired()`, `can_start_tco_timer()`, `acpi_pm_tco_init()`, `vmstate_tco_io_sts`, `TCO_LOCK`, `ICH9_CC_GCS_NO_REBOOT`.
- **Dependencies:** QEMU virtual clock/timer API, watchdog action API, ICH9 PM/LPC config register access, tracepoints.
- **Integration role:** Mounted as I/O subregion of PM block; participates in SMI/TCO flow and migration.
- **Risks:** Timer semantics depend on virtual time and register ordering; second-timeout reboot behavior is strap/config dependent; TODO notes missing interrupt path for `TCO_DAT_OUT`.
- **Study notes:** Validate against expected two-stage timeout behavior and lock-bit write-once semantics.

### `sources/virtualization-containers/qemu/hw/acpi/ich9_timer.c`
- **Purpose:** Implements periodic SMI and software SMI timers for ICH9 PM.
- **Important symbols/config:** `ich9_pm_update_swsmi_timer()`, `ich9_pm_swsmi_timer_expired()`, `ich9_pm_update_periodic_timer()`, `ich9_pm_periodic_timer_expired()`, enable bits in `smi_en/smi_sts`.
- **Dependencies:** PCI config fields (`GEN_PMCON_1/3`) for rate selection, QEMU timers, `ich9_generate_smi()`.
- **Integration role:** Optional timing extensions activated by ICH9 PM feature flags and SMI mask writes.
- **Risks:** Status update in periodic expiry uses assignment (`=`) not OR, which can clobber other SMI status bits; rate interpretation tightly coupled to chipset encoding.
- **Study notes:** Cross-check timer interval formulas with Intel ICH9 docs and migration expectations of active timers.

### `sources/virtualization-containers/qemu/hw/acpi/ipmi-stub.c`
- **Purpose:** Stubbed IPMI AML builder when IPMI feature is not built.
- **Important symbols/config:** empty `build_ipmi_dev_aml(...)`.
- **Dependencies:** `hw/acpi/ipmi.h` interface contract.
- **Integration role:** Keeps linkage consistent for `CONFIG_IPMI=n`.
- **Risks:** Silent no-op; guest sees no IPMI ACPI node.
- **Study notes:** Compare with real `ipmi.c` output to understand feature delta.

### `sources/virtualization-containers/qemu/hw/acpi/ipmi.c`
- **Purpose:** Builds AML ACPI device for IPMI firmware interface and resources.
- **Important symbols/config:** `aml_ipmi_crs()`, `build_ipmi_dev_aml()`, `_HID "IPI0001"`, `_IFT`, `_SRV`, resource selection by `IPMIFwInfo.memspace`.
- **Dependencies:** IPMI interface class callback `get_fwinfo`, AML builders, ACPI device interface.
- **Integration role:** Advertises IPMI interface type/address/IRQ to OSPM through ACPI namespace.
- **Risks:** `default: abort()` on unknown memspace; assumes static/fixed base range handling; no PCI-specific IRQ/resource extensions yet.
- **Study notes:** Check `IPMIFwInfo` producers in IPMI backends for exact fields and guest-visible naming.

### `sources/virtualization-containers/qemu/hw/acpi/memory_hotplug.c`
- **Purpose:** Implements ACPI memory hotplug backend I/O protocol, VMState, OSPM status reporting, and AML generation for slot devices.
- **Important symbols/config:** MMIO field names (`MSEL`, `MES`, `MINS`, `MRMV`, `MEJ`, `MOEV`, `MOSC`), callbacks (`acpi_memory_plug_cb`, unplug req/cb), `build_memory_hotplug_aml()`.
- **Dependencies:** PC DIMM properties (`addr/size/node/slot`), hotplug handler API, ACPI event/QAPI event APIs, AML builder.
- **Integration role:** Bridges guest AML methods (`_STA/_CRS/_PXM/_OST/_EJ0`) with host-side memory device lifecycle.
- **Risks:** Several TODOs (OST handling and removal flow completeness); selector bounds must be correct or reads/writes degrade; eject path depends on backend unplug success and can emit guest error events.
- **Study notes:** Read alongside `docs/specs/acpi_mem_hotplug.rst`-style protocol docs and validate lock/scan method behavior under concurrent slot events.

### `sources/virtualization-containers/qemu/hw/acpi/meson.build`
- **Purpose:** Build-time feature wiring for ACPI sources and stubs.
- **Important symbols/config:** `acpi_ss.add(when: CONFIG_...)`, `stub_ss.add(...)`, grouped inclusion for `ich9.c/ich9_tco.c/ich9_timer.c`, `ipmi.c` vs `ipmi-stub.c`.
- **Dependencies:** Meson feature defines from QEMU config.
- **Integration role:** Determines which runtime ACPI capabilities are compiled and which no-op stubs satisfy interfaces.
- **Risks:** Misconfigured feature flags can silently change guest ACPI surface area.
- **Study notes:** Map each source file here to corresponding Kconfig/meson options for reproducible builds.

### `sources/virtualization-containers/qemu/hw/acpi/nvdimm.c`
- **Purpose:** Full ACPI/NFIT/NVDIMM DSM implementation: table generation, label/FIT access protocol, AML methods, and hotplug signaling.
- **Important symbols/config:** NFIT builders (`nvdimm_build_structure_*`, `nvdimm_build_nfit()`), DSM structs (`NvdimmDsmIn/Out`), function handlers (`read_fit`, label size/read/write), AML methods (`NCAL`, `_FIT`, `_DSM`, `_LSI/_LSR/_LSW`).
- **Dependencies:** NVDIMM device list/utilities, fw_cfg + BIOS linker loader pointer patching, CPU physical memory read/write helpers, AML/ACPI builders.
- **Integration role:** Exposes NVDIMM topology and management operations to OSPM per ACPI + DSM specs; integrates with hotplug and SRAT memory affinity.
- **Risks:** Complex ABI-sensitive packing/offsets; FIT dirty/restart logic must stay consistent; error handling mixes graceful status returns with hard assumptions/asserts; security-sensitive DSM shared-page copy logic is crucial.
- **Study notes:** Study with `docs/specs/acpi_nvdimm.rst` and DSM spec revision notes; verify endian conversions and fw_cfg pointer patch lifecycle.

### `sources/virtualization-containers/qemu/hw/acpi/pci-bridge-stub.c`
- **Purpose:** Stub bridge AML generator when PCI bridge ACPI feature is disabled.
- **Important symbols/config:** empty `build_pci_bridge_aml(...)`.
- **Dependencies:** `hw/acpi/pci.h`.
- **Integration role:** Build-time compatibility for `CONFIG_ACPI_PCI_BRIDGE=n`.
- **Risks:** No bridge-specific AML/hotplug descriptors emitted in stub builds.
- **Study notes:** Compare with real `pci-bridge.c` behavior for feature expectations.

### `sources/virtualization-containers/qemu/hw/acpi/pci-bridge.c`
- **Purpose:** Emits AML for cold-plugged PCI bridges and defines `EDSM` helper for static endpoint naming DSM function.
- **Important symbols/config:** `build_pci_bridge_aml()`, `build_pci_bridge_edsm()`, function 7 support in `EDSM`.
- **Dependencies:** PCI bridge APIs, `build_append_pci_bus_devices()`, `build_append_pcihp_slots()`.
- **Integration role:** Extends PCI namespace generation for secondary buses and optional ACPI hotplug slot descriptors.
- **Risks:** Skips hotplugged bridges intentionally, so runtime-added bridges rely on other paths; DSM function coverage is minimal.
- **Study notes:** Follow callers in ACPI PCI namespace builders to see where `EDSM` is installed and used.

### `sources/virtualization-containers/qemu/hw/acpi/pci.c`
- **Purpose:** Core PCI ACPI table/method helpers: MCFG table, generic initiator/port affinity objects, and host bridge `_OSC`.
- **Important symbols/config:** `build_mcfg()`, `TYPE_ACPI_GENERIC_INITIATOR`, `TYPE_ACPI_GENERIC_PORT`, `build_srat_generic_affinity_structures()`, `build_pci_host_bridge_osc_method()`.
- **Dependencies:** QOM object model/user-creatable objects, NUMA machine state, SRAT helper emitters, PCI host/bridge device props.
- **Integration role:** Supplies PCI config-space discovery (MCFG), NUMA affinity attachments for GI/GP objects, and OS control negotiation policy.
- **Risks:** Misconfigured GI/GP objects call `exit(1)` (hard fail); `_OSC` capability masking changes native hotplug behavior; object path resolution errors are runtime-fatal.
- **Study notes:** Review command-line object creation semantics for GI/GP and guest expectations of `_OSC` capability bits.

### `sources/virtualization-containers/qemu/hw/acpi/pcihp.c`
- **Purpose:** Implements ACPI PCI hotplug runtime protocol, bus/slot status bookkeeping, MMIO interface, and AML generation helpers.
- **Important symbols/config:** BSEL assignment (`acpi_set_pci_info`), hotplug callbacks, status fields (`up/down/hotplug_enable/acpi_index`), MMIO regs (`PCI_UP/DOWN/EJ/SEL/AIDX`), AML methods (`PCEJ`, `AIDX`, `PDSM`, `DVNT`, per-slot `_EJ0/_DSM`).
- **Dependencies:** PCI bus traversal APIs, ACPI event signaling, migration VMState, AML builders, bridge/root hotplug feature flags.
- **Integration role:** Host-side engine behind guest ACPI slot notifications/eject requests across root and bridge buses.
- **Risks:** Global static `bsel_is_set` can create cross-instance assumptions; compatibility fallbacks for BSEL=0 are subtle; pending-delete timeout workaround is timing-sensitive for failover/migration.
- **Study notes:** Study with `docs/specs/acpi_pci_hotplug.rst`; validate bridge vs root hotplug policy and pcie slot power-on interactions.

### `sources/virtualization-containers/qemu/hw/acpi/piix4.c`
- **Purpose:** PIIX4 PM/ACPI device emulation: PM/GPE/SMBus spaces, SCI/SMI behavior, hotplug integration, migration, and device properties.
- **Important symbols/config:** `piix4_pm_realize/reset`, `pm_write_config`, `piix4_acpi_system_hot_add_init`, VMState with compatibility tests, properties like `memory-hotplug-support`, `smm-enabled`, `acpi-pcihp`.
- **Dependencies:** APM, PM SMBus, ACPI core helpers, pcihp/cpuhp/memhp/nvdimm modules, Xen mode handling, machine-ready notifier.
- **Integration role:** Legacy southbridge ACPI backend for i440fx/piix-style machines.
- **Risks:** Multiple compatibility branches in VMState can be fragile across machine types; SMM-related behavior diverges with KVM limits; hotplug enablement varies under Xen.
- **Study notes:** Compare behavior with `ich9.c` to understand machine-type differences in ACPI hotplug and PM register models.

### `sources/virtualization-containers/qemu/hw/acpi/tpm.c`
- **Purpose:** Generates TPM ACPI PPI/_DSM AML logic for physical presence and reset-attack mitigation interfaces.
- **Important symbols/config:** `tpm_build_ppi_acpi()`, operation regions `TPP1/2/3`, methods `TPFN`, `_DSM`, UUID branches for PPI and mitigation spec.
- **Dependencies:** TPM capability helpers (`tpm_ppi_enabled`, function flags), AML builder, platform memory region layout.
- **Integration role:** Exposes firmware-mediated TPM operations and status channels to guest OS via ACPI standard DSM contracts.
- **Risks:** Behavior depends on correct function-flag tables in memory; Windows AML quirks require workarounds (package globals, dynamic opregion).
- **Study notes:** Validate UUID/function semantics against TPM PPI and reset-attack mitigation specs; test rev1/rev2 argument handling.

### `sources/virtualization-containers/qemu/hw/acpi/trace-events`
- **Purpose:** Tracepoint definitions for ACPI subsystems (memory hotplug, core GPE, CPU hotplug, PCI hotplug, TCO, ERST, NVDIMM).
- **Important symbols/config:** `mhp_*`, `acpi_pci_*`, `tco_*`, `acpi_nvdimm_*` events and formatted payloads.
- **Dependencies:** QEMU tracing backend generation (`trace/trace-hw_acpi.h`).
- **Integration role:** Runtime observability for ACPI protocol/debug paths without changing behavior.
- **Risks:** Missing or sparse traces in some code paths can hinder diagnosis; trace overhead if heavily enabled.
- **Study notes:** Use these names to instrument reproductions of hotplug/DSM issues.

### `sources/virtualization-containers/qemu/hw/acpi/trace.h`
- **Purpose:** Local trace include shim for ACPI code.
- **Important symbols/config:** includes generated `trace/trace-hw_acpi.h`.
- **Dependencies:** Build-generated trace headers.
- **Integration role:** Central include used by ACPI C files emitting tracepoints.
- **Risks:** Build break if trace generation/paths mismatch.
- **Study notes:** Standard QEMU trace include pattern; no logic here.

### `sources/virtualization-containers/qemu/hw/acpi/utils.c`
- **Purpose:** Utility for placing ACPI blobs into guest ROM via fw_cfg/loader path with size caps.
- **Important symbols/config:** `acpi_add_rom_blob()`, size limits per blob name (`TABLE`, `LOADER`, `RSDP`), `rom_add_blob`.
- **Dependencies:** ACPI data length helper, loader/ROM APIs.
- **Integration role:** Shared helper used by ACPI build pipeline when exporting composed tables.
- **Risks:** Hardcoded max sizes; unknown blob names assert-fail.
- **Study notes:** Check callers for expected blob growth, especially large-table scenarios.

### `sources/virtualization-containers/qemu/hw/acpi/viot.c`
- **Purpose:** Builds ACPI VIOT table for virtio-iommu and managed PCI endpoint ranges.
- **Important symbols/config:** `build_viot()`, `build_pci_host_range()`, `enumerate_pci_host_bridges()`, sort comparator by `min_bus`.
- **Dependencies:** Machine object traversal, PCI host bridge/bus APIs, iommu bypass checks.
- **Integration role:** Advertises translation topology so guests can route DMA via virtio-iommu.
- **Risks:** Assumes single segment (`0`) and one viommu output-node model; incorrect bus range discovery would misdescribe DMA domain.
- **Study notes:** Validate against current ACPI VIOT revision expectations and multi-host/multi-segment scenarios.

### `sources/virtualization-containers/qemu/hw/acpi/viot.h`
- **Purpose:** Header declaration for VIOT table builder.
- **Important symbols/config:** `build_viot(...)`.
- **Dependencies:** `MachineState`, ACPI table buffers/linker types from included users.
- **Integration role:** Public interface used by machine ACPI generation code.
- **Risks:** None beyond signature consistency.
- **Study notes:** Track call sites to see feature gating and virtio-iommu prerequisites.

### `sources/virtualization-containers/qemu/hw/acpi/vmclock.c`
- **Purpose:** Implements virtual clock device state + SSDT exposure and disruption notification semantics.
- **Important symbols/config:** `vmclock_build_acpi()`, `vmclock_update_guest()`, `vmclock_post_load()`, `vmclock_realize()`, reserved physical page at `VMCLOCK_ADDR`.
- **Dependencies:** E820 reservation, RAM `MemoryRegion`, migration VMState, reset hooks, Linux vmclock ABI header.
- **Integration role:** Publishes a guest-readable shared page and ACPI device (`VCLK`) for clock/disruption awareness.
- **Risks:** Single-device constraint enforced; mapping/reset ordering matters; seq/disruption markers rely on memory barriers for guest consistency.
- **Study notes:** Pair with guest driver ABI expectations for `seq_count` protocol and migration/reset transitions.

### `sources/virtualization-containers/qemu/hw/acpi/vmgenid.c`
- **Purpose:** Implements VM Generation ID ACPI/firmware plumbing, guest GUID injection, and change notification via GPE.
- **Important symbols/config:** `vmgenid_build_acpi()`, `vmgenid_add_fw_cfg()`, `vmgenid_update_guest()`, `_SB.VGEN`, `_GPE._E05`, fw_cfg files `VMGENID_*`.
- **Dependencies:** BIOS linker loader pointer patching, fw_cfg callbacks, physical memory write API, ACPI event interface.
- **Integration role:** Exposes generation counter GUID to guest for cloning/restore detection and triggers ACPI notify on updates.
- **Risks:** Requires DMA write-pointer support; assumes GUID address patched by firmware before runtime update; endianness conversion must stay correct.
- **Study notes:** Review `docs/specs/vmgenid.rst` details on GUID offset/probe suppressor and migration-triggered update flow.

