# Research: sources/virtualization-containers/qemu/include/hw/ppc/pnv_nest_pervasive.h

Source group: `group-036410-843faf3dd5a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/fdt.h`
- **Purpose:** PPC helper interface for building device-tree data.
- **Important symbols/config:** `_FDT(exp)` wrapper hard-fails (`error_report` + `exit(1)`) on libfdt errors; `ppc_create_page_sizes_prop()` builds CPU page-size property payload.
- **Dependencies:** `qemu/error-report.h`, `target/ppc/cpu-qom.h`, libfdt error strings (`fdt_strerror`).
- **Integration role:** Used by PowerPC machine builders during FDT generation.
- **Risks/study notes:** `_FDT` is process-terminating; callers must only use for unrecoverable DT build failures.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/mac_dbdma.h`
- **Purpose:** Descriptor-based DMA (DBDMA) model API/types for old Mac/PPC devices.
- **Important symbols/config:** Register map constants, command bitfields (`COMMAND_MASK`, `KEY_*`, `INTR_*`, `BR_*`, `WAIT_*`), `dbdma_cmd`, `DBDMA_channel`, `DBDMAState`, `DBDMA_register_channel()`, `DBDMA_kick()`.
- **Dependencies:** Memory/DMA/sysbus/QOM headers; callback hooks (`DBDMA_rw`, `DBDMA_flush`, `DBDMA_end`).
- **Integration role:** Provides reusable DMA engine channels devices can plug into with per-channel callbacks.
- **Risks/study notes:** Endianness is explicitly little-endian; async `processing` guard implies reentrancy concerns and ordering bugs if callbacks mis-handle completion.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/openpic.h`
- **Purpose:** OpenPIC/MPIC interrupt controller core model definitions.
- **Important symbols/config:** Model IDs (`FSL_MPIC_*`, `KEYLARGO`), source/destination/timer/MSI limits, `IRQSource`, `IRQDest`, `OpenPICState`, register bit macros (`IVPR_*`, `IDR_*`).
- **Dependencies:** SysBus + CPU + QOM.
- **Integration role:** Central data layout for emulating both Freescale MPIC and KeyLargo-like variants.
- **Risks/study notes:** Many hardware variants under one struct; careful with model-specific limits/masks to avoid out-of-range IRQ behavior.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/openpic_kvm.h`
- **Purpose:** KVM-specific OpenPIC bridge declaration.
- **Important symbols/config:** `TYPE_KVM_OPENPIC`, `kvm_openpic_connect_vcpu()`.
- **Dependencies:** `DeviceState`, `CPUState` (from broader QEMU headers).
- **Integration role:** Hooks userspace OpenPIC object to KVM vCPU IRQ routing.
- **Risks/study notes:** Minimal header; semantics live in implementation, especially lifecycle ordering of vCPU connect/disconnect.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv.h`
- **Purpose:** Top-level PowerNV machine/chip definitions and shared constants/helpers.
- **Important symbols/config:** Machine/chip type names (P8/P9/P10/P11), `PnvMachineClass/State`, BMC helpers, MPIPL hooks, extensive per-generation MMIO base/size macros.
- **Dependencies:** PPC CPU, board/sysbus, IPMI, PNOR, MPIPL headers.
- **Integration role:** Backbone contract between PowerNV machine, chips, firmware DT generation, and per-chip subdevices.
- **Risks/study notes:** Address macro correctness is critical; generation-specific stride/base mismatches can silently break MMIO maps.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_adu.h`
- **Purpose:** PowerNV ADU (access/debug-like) device model declaration.
- **Important symbols/config:** `PnvADU` with LPC master-controller registers and XSCOM register region.
- **Dependencies:** `pnv.h`, `pnv_lpc.h`, `qdev`.
- **Integration role:** Bridges XSCOM-visible ADU operations to LPC controller accesses.
- **Risks/study notes:** ADU-LPC coupling means ordering and register side effects likely subtle in implementation.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_chip.h`
- **Purpose:** PowerNV chip object hierarchy and per-generation chip composition.
- **Important symbols/config:** Base `PnvChip`, derived `Pnv8Chip/Pnv9Chip/Pnv10Chip` (+ alias for P11), per-chip embedded subdevices (XIVE/XIVE2, LPC, PSI, OCC, SBE, HOMER, ADU, NMMU, I2C, PECs), class vtable hooks (`intc_*`, `dt_populate`, `xscom_*`).
- **Dependencies:** Many PPC subsystem headers + sysbus.
- **Integration role:** Defines how each chip generation aggregates functional blocks and exposes polymorphic hooks to machine code.
- **Risks/study notes:** Large embedded composition with generation-specific max counts; easy to introduce mismatch between class metadata and instance arrays.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_chiptod.h`
- **Purpose:** CHIPTOD device model interface (time-of-day distribution/state machine).
- **Important symbols/config:** TOD state enum, `PnvChipTOD` runtime fields (`primary/secondary`, error/status regs, target core), class hooks (`broadcast_ttype`, `tx_ttype_target`, `xscom_size`).
- **Dependencies:** QOM; forward refs to chip/core.
- **Integration role:** Coordinates TOD signaling among cores/chips via XSCOM-visible registers.
- **Risks/study notes:** TOD sequencing/state transitions are firmware-sensitive; wrong state emulation can deadlock boot-time timebase sync.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_core.h`
- **Purpose:** PowerNV CPU core and quad model declarations.
- **Important symbols/config:** `PnvCore` (threads, PIR/HRMOR/scratch/TOD state), `PnvCoreTODState` async flags/timers, `PnvCPUState` machine_data bridge, `PnvQuad` + class ops/sizes.
- **Dependencies:** CPU core framework, PPC CPU, `pnv.h`, QOM.
- **Integration role:** Represents chip-internal CPU topology and XSCOM-facing per-core registers.
- **Risks/study notes:** Big-core quirks and TOD timers indicate timing-sensitive firmware workarounds; migration/reset behavior deserves close review.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_homer.h`
- **Purpose:** HOMER memory/register model interface.
- **Important symbols/config:** `PnvHomer` with PBA regs + memory region + base; class provides `get_base`, size, and PBA ops.
- **Dependencies:** `pnv.h`, QOM.
- **Integration role:** Exposes per-chip HOMER area used by OCC/firmware shared structures.
- **Risks/study notes:** Base/size must align with generation macros in `pnv.h`; mismatch impacts OCC and firmware metadata placement.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_i2c.h`
- **Purpose:** PowerNV processor I2C engine model declaration.
- **Important symbols/config:** `PnvI2C` registers array, engine index, dynamic bus list, PSI IRQ, FIFO.
- **Dependencies:** `pnv.h`, generic I2C API, `fifo8`.
- **Integration role:** Chip-local I2C engines exposed via XSCOM and interrupting through PSI.
- **Risks/study notes:** Multi-bus ownership and FIFO handling are common bug points (overflow/underflow, interrupt edge cases).

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_lpc.h`
- **Purpose:** PowerNV LPC controller model and helpers.
- **Important symbols/config:** `PnvLpcController` memory windows (OPB, ISA IO/MEM/FW aliases), IRQ route/mask/polarity registers, P8 vs P9 SERIRQ behavior flag, helper APIs for OPB read/write, ISA bus creation, DT population.
- **Dependencies:** Memory, `pnv.h`, qdev, ISA.
- **Integration role:** Connects firmware storage/legacy ISA and interrupt routing into PowerNV chip infrastructure.
- **Risks/study notes:** Complex IRQ routing paths (LPCHC vs SERIRQ lines) are generation dependent; regression-prone during refactors.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_mpipl.h`
- **Purpose:** MPIPL/fadump preserved-state layout definitions for PowerNV.
- **Important symbols/config:** Fixed offsets/sizes (SPIRAH/PROCIN/MDST/MDDT/MDRT), packed table structs, max-entry macros with static asserts, preserved CPU register structures.
- **Dependencies:** basic types, `hwaddr`, compiler packing helpers.
- **Integration role:** Shared ABI contract between QEMU and firmware consumers for memory-preserving reboot dumps.
- **Risks/study notes:** Offsets are copied from skiboot and version-sensitive; stale constants break dump interoperability.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_n1_chiplet.h`
- **Purpose:** POWER10+ N1 chiplet model declaration.
- **Important symbols/config:** Per-chiplet PB SCOM arrays (`eq`, `es`), two XSCOM regions, embedded `PnvNestChipletPervasive`.
- **Dependencies:** `pnv_nest_pervasive.h`.
- **Integration role:** Models N1 chiplet register blocks mapped in chip XSCOM space.
- **Risks/study notes:** Array sizes are fixed macros; must match register decode logic.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_nest_pervasive.h`
- **Purpose:** Common nest pervasive chiplet control block.
- **Important symbols/config:** `PnvPervasiveCtrlRegs` control/config/status/lock registers; device contains XSCOM memory region and register state.
- **Dependencies:** Device/QOM macros via included environment.
- **Integration role:** Reusable pervasive control subcomponent embedded by chiplets.
- **Risks/study notes:** Lock/protect semantics likely significant for firmware flows; watch for incomplete emulation affecting boot code.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_nmmu.h`
- **Purpose:** Nest MMU device declaration.
- **Important symbols/config:** `PnvNMMU` with chip pointer, XSCOM region, `nmmu_id`, `ptcr`.
- **Dependencies:** Device/QOM context.
- **Integration role:** Exposes nest MMU control registers for POWER10-era chips.
- **Risks/study notes:** Newly introduced model (2025 copyright) likely evolving; compatibility and migration semantics may still be immature.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_occ.h`
- **Purpose:** OCC register/memory model interface.
- **Important symbols/config:** OCC flags/misc interrupt, state machine timer, PSI IRQ, HOMER linkage, sensor block macros and class-specific shared-memory metadata/version.
- **Dependencies:** memory/qdev; uses `PnvHomer`.
- **Integration role:** Emulates OCC-visible control and sensor areas firmware expects.
- **Risks/study notes:** Timer-driven “dynamic model” implies temporal behavior; simplistic timing can diverge from firmware expectations.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_pnor.h`
- **Purpose:** Simple PNOR storage model on PowerNV.
- **Important symbols/config:** `PNOR_SPI_OFFSET` note about skiboot bug; `PnvPnor` backing block device, in-memory storage, LPC FW offset, MMIO.
- **Dependencies:** sysbus.
- **Integration role:** Firmware flash backing for PowerNV boot paths.
- **Risks/study notes:** Explicit firmware bug workaround encoded in API contract; changing offset behavior can break older skiboot flows.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_psi.h`
- **Purpose:** Processor Service Interface model declarations (P8/P9/P10 classes).
- **Important symbols/config:** Base `PnvPsi` register/bar fields, IRQ arrays, `PnvPsiClass` config (`xscom_pcba`, bar mask, compat), IRQ enumerations (`PnvPsiIrq`, P9 IRQ indices), `pnv_psi_pic_print_info`.
- **Dependencies:** sysbus, XICS, XIVE, qdev.
- **Integration role:** Chip bridge for service interrupts and PSI host bridge register model.
- **Risks/study notes:** Different interrupt backends (ICS vs XiveSource) per generation complicate migration and backend switching.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_sbe.h`
- **Purpose:** SBE behavior model (mailbox/doorbells).
- **Important symbols/config:** mailbox regs, doorbells, PSI IRQ, timer, separate XSCOM mbox/control regions, class ops/sizes.
- **Dependencies:** memory + qdev.
- **Integration role:** Emulates host/SBE communication used during boot/service flows.
- **Risks/study notes:** Timer/doorbell sequencing critical; partial emulation can cause subtle firmware hangs.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_xive.h`
- **Purpose:** PowerNV chip-level XIVE/XIVE2 controller object definitions.
- **Important symbols/config:** `PnvXive` (P9) and `PnvXive2` (P10+) with XSCOM/MMIO regions, address-space segmentation, tables/register arrays, source objects, print helpers.
- **Dependencies:** `pnv.h`, `xive.h`, `xive2.h`, QOM.
- **Integration role:** Chip-integrated interrupt controller implementation behind PowerNV machine interfaces.
- **Risks/study notes:** Large state tables and many MMIO windows increase migration and reset consistency risk.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/pnv_xscom.h`
- **Purpose:** XSCOM bus/interface definitions and per-generation address maps.
- **Important symbols/config:** `PnvXScomInterfaceClass::dt_xscom`, dozens of base/size macros for P8/P9/P10/P11 regions, helpers to init/add regions and write DT.
- **Dependencies:** memory subsystem.
- **Integration role:** Canonical map from chip components to XSCOM PCB addresses and DT representation.
- **Risks/study notes:** This header is a key source of truth; any address macro drift breaks device discoverability and firmware access.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/ppc.h`
- **Purpose:** Core PPC machine/hardware helper declarations (IRQs, timers, DCR, resets, firmware cfg IDs).
- **Important symbols/config:** `ppc_tb_t`, timer flag macros, IRQ init APIs (user-only stubs vs system builds), DCR callbacks/registering, FW_CFG constants, machine enum.
- **Dependencies:** PPC CPU headers.
- **Integration role:** Shared base API used across many PPC machine models.
- **Risks/study notes:** Conditional compilation changes behavior surface between user/system builds; consumers must not assume IRQ APIs exist in user-only mode.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/ppc4xx.h`
- **Purpose:** Shared definitions for PPC4xx SoC components.
- **Important symbols/config:** Generic DCR device base, MAL/PLB/EBC/SDRAM DDR/DDR2 state structs, helper realize/register/enable functions.
- **Dependencies:** `ppc.h`, memory, sysbus.
- **Integration role:** Provides reusable building blocks for 4xx board/SoC emulation.
- **Risks/study notes:** DCR wiring correctness is central; mis-registered DCR numbers produce hard-to-debug firmware issues.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/ppc_e500.h`
- **Purpose:** Small e500-specific control hook.
- **Important symbols/config:** `ppce500_set_mpic_proxy(bool enabled)`.
- **Dependencies:** implicit e500 interrupt model implementation.
- **Integration role:** Toggles MPIC proxy behavior globally or per-machine context (implementation-dependent).
- **Risks/study notes:** Single global-looking toggle can create test interference if not reset carefully.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr.h`
- **Purpose:** Primary sPAPR/pSeries machine contract: machine state, hcalls/RTAS constants, memory/IRQ/hotplug/DT APIs.
- **Important symbols/config:** Massive `SpaprMachineState`, `SpaprMachineClass`, capability IDs/values (`SPAPR_CAP_*`), hcall opcode list, RTAS token list, TCE/IOMMU structures, hotplug and NUMA-related helpers, watchdog/fadump/nested support.
- **Dependencies:** board core, DMA, IRQ, DR connectors, option vectors, XICS/XIVE, TPM proxy, nested/fadump headers.
- **Integration role:** Central integration header tying CPU, memory, interrupt, firmware ABI, hotplug, migration for pSeries.
- **Risks/study notes:** ABI-heavy constants (hcalls, RTAS tokens, return codes) must remain stable; changes can break guest compatibility and migration.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_common.h`
- **Purpose:** Minimal shared sPAPR constants.
- **Important symbols/config:** `SPAPR_MAX_RAM_SLOTS` = 32.
- **Dependencies:** none beyond include guard context.
- **Integration role:** Common cap for DIMM slot handling across sPAPR code.
- **Risks/study notes:** Constant reflects practical kernel defaults, not spec mandate; changing it has tooling/compat implications.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_cpu_core.h`
- **Purpose:** sPAPR CPU core device model and per-vCPU machine data.
- **Important symbols/config:** `SpaprCpuCore` (thread array, NUMA node), class `cpu_type`, helper `spapr_cpu_set_entry_state`, `SpaprCpuState` (VPA/SLB/DTL, ICP/XiveTCTX, nested fields).
- **Dependencies:** CPU core framework, PPC CPU QOM/object headers.
- **Integration role:** Bridges machine-level CPU topology and per-thread runtime state used by hypercalls/interrupt backend.
- **Risks/study notes:** `machine_data` casting contract is shared with other PPC machine types; misuse causes hard crashes.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_drc.h`
- **Purpose:** Dynamic Reconfiguration Connector (hotplug) framework for sPAPR.
- **Important symbols/config:** DRC type enums/shifts, state enums (migration-exposed), isolation/allocation/indicator semantics, `SpaprDrc`/`SpaprDrcClass`, APIs for attach/unplug/reset/DT export.
- **Dependencies:** libfdt, runstate, qdev, QAPI errors.
- **Integration role:** Standard hotplug state machine for CPU/PCI/PHB/LMB/PMEM entities.
- **Risks/study notes:** State values are migration ABI; cannot be renumbered. Attach/unattach APIs intentionally assert on misuse.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_fadump.h`
- **Purpose:** Firmware Assisted Dump (pSeries) structures/constants.
- **Important symbols/config:** command IDs, section IDs/flags, packed headers/section entries, per-CPU register dump format, APIs `do_fadump_register()` and `trigger_fadump_boot()`.
- **Dependencies:** PPC CPU types.
- **Integration role:** Guest-visible RTAS dump registration and crash-dump handoff format.
- **Risks/study notes:** Endianness is explicitly big-endian in structures; mixed-endian bugs are a major hazard.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_irq.h`
- **Purpose:** sPAPR IRQ backend abstraction over XICS/XIVE and IRQ space layout.
- **Important symbols/config:** IRQ ranges (`SPAPR_IRQ_*`), `SpaprInterruptControllerClass` methods, MSI alloc/free APIs, backend selector `SpaprIrq`.
- **Dependencies:** PPC CPU QOM, object system.
- **Integration role:** Lets machine switch/coordinate active interrupt controller while keeping common IRQ allocation paths.
- **Risks/study notes:** Shared IRQ namespace and backend transitions can cause double-claim/free bugs if backend lifecycle is wrong.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_nested.h`
- **Purpose:** Nested virtualization state/ABI definitions for sPAPR (KVM-HV and nested PAPR API).
- **Important symbols/config:** Large GSB element ID space, nested machine/guest/vCPU structs, masks/flags, guest-state element descriptors, `kvmppc_hv_guest_state`, copy/mask helper macros.
- **Dependencies:** PPC CPU types and vector types.
- **Integration role:** Defines serialization and register mapping for nested guest creation/state operations.
- **Risks/study notes:** Very ABI-sensitive; IDs/masks/order must remain stable across migration and userspace-kernel contracts.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_numa.h`
- **Purpose:** sPAPR NUMA associativity helpers.
- **Important symbols/config:** APIs for init/check, RTAS DT writing, per-node DT fixups, assoc lookup arrays, initial NVGPU NUMA ID.
- **Dependencies:** boards + `spapr.h`.
- **Integration role:** Encodes pSeries NUMA associativity forms into guest DT/RTAS-visible data.
- **Risks/study notes:** Firmware compatibility flags in machine class imply versioned behavior; wrong form selection affects guest NUMA topology interpretation.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_nvdimm.h`
- **Purpose:** sPAPR persistent memory/NVDIMM integration API.
- **Important symbols/config:** DT population, validation, add/flush helpers for NVDIMM devices.
- **Dependencies:** generic `hw/mem/nvdimm.h`, DRC + machine forward declarations.
- **Integration role:** Bridges NVDIMM hotplug/persistence features to sPAPR firmware/device-tree model.
- **Risks/study notes:** Validation and flush completion semantics are critical for correctness and migration safety.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_ovec.h`
- **Purpose:** Option vector encoding/management for CAS negotiation.
- **Important symbols/config:** Bit mapping macros (`OV_BIT`), selected OV1/OV5 feature bits (XIVE/MMU/hotplug/etc.), vector API (set/test/intersect/DT export), migration state object.
- **Dependencies:** target-long definitions.
- **Integration role:** Encodes guest/firmware negotiated capabilities in LoPAPR format.
- **Risks/study notes:** Header documents nontrivial bit/byte ordering; easy to encode wrong without helper API.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_tpm_proxy.h`
- **Purpose:** TPM proxy device for sPAPR hypercall path.
- **Important symbols/config:** `SpaprTpmProxy` with host path and fd.
- **Dependencies:** QOM + qdev.
- **Integration role:** Simple bridge from guest TPM operations to host-side TPM endpoint.
- **Risks/study notes:** Host file descriptor/resource lifecycle and security of `host_path` handling are key implementation concerns.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_vio.h`
- **Purpose:** sPAPR VIO bus/device abstraction and DMA/CRQ helpers.
- **Important symbols/config:** `SpaprVioDevice/Class`, `SpaprVioBus`, DMA helper inlines (`spapr_vio_dma_*`), CRQ send path, creation helpers (vty/vlan/vscsi), DT helpers.
- **Dependencies:** `spapr.h`, DMA, IRQ, object system.
- **Integration role:** Core paravirtual I/O bus used by pSeries guests.
- **Risks/study notes:** CRQ queue management and TCE translation path are frequent failure points; return codes map to PAPR error semantics.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/spapr_xive.h`
- **Purpose:** sPAPR-side XIVE interrupt controller object.
- **Important symbols/config:** `SpaprXive` state (sources, ENDs, tables, TIMA MMIO, KVM mappings), mapping/hcall helpers, KVM sync/config APIs.
- **Dependencies:** `spapr_irq.h`, core `xive.h`.
- **Integration role:** Implements pSeries interrupt controller when using XIVE backend, including KVM passthrough coordination.
- **Risks/study notes:** Hybrid emulated/KVM paths increase state synchronization complexity at migration boundaries.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/vof.h`
- **Purpose:** Virtual Open Firmware support structures and interface.
- **Important symbols/config:** `Vof` claimed-memory tracking, client-call API, claim/init/cleanup/build-DT helpers, machine interface callbacks (`client_architecture_support`, `quiesce`, `setprop`), stack size constant.
- **Dependencies:** object/memory/address-space/cpu-defs.
- **Integration role:** Provides firmware-like runtime services for guest boot paths (notably on sPAPR).
- **Risks/study notes:** Claimed-memory bookkeeping and host-memory access macros are correctness-critical for firmware client calls.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/xics.h`
- **Purpose:** Core XICS interrupt framework (ICP + ICS + fabric interface).
- **Important symbols/config:** `ICPState`, `ICSState`, IRQ status/flag bits, fabric interface methods, internal operations (`icp_*`, `ics_*`), KVM sync helpers.
- **Dependencies:** memory/qdev/QOM.
- **Integration role:** Legacy POWER interrupt subsystem used by pSeries and PowerNV paths.
- **Risks/study notes:** IRQ state machine has many flags (asserted/sent/rejected/etc.); subtle ordering bugs can cause lost/duplicated interrupts.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/xics_spapr.h`
- **Purpose:** sPAPR-specific XICS variant/KVM glue declarations.
- **Important symbols/config:** `TYPE_ICS_SPAPR`, KVM connect/disconnect probes.
- **Dependencies:** `spapr.h`, QOM.
- **Integration role:** Specializes generic XICS for pSeries machine integration and KVM behavior quirks.
- **Risks/study notes:** `xics_kvm_has_broken_disconnect()` indicates platform/kernel-specific caveats to handle explicitly.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/xive.h`
- **Purpose:** Generic XIVE architecture/model interfaces (source, router, presenter, fabric, TM context) with extensive design documentation.
- **Important symbols/config:** `XiveSource`, ESB semantics/macros, PQ state machine, `XiveTCTX`, router/presenter/fabric classes, END source, priority/IPB helpers, KVM helper APIs.
- **Dependencies:** KVM, sysbus, `xive_regs.h`, object system.
- **Integration role:** Foundational interrupt virtualization engine APIs used by both PowerNV and sPAPR XIVE implementations.
- **Risks/study notes:** Multiple cooperating interfaces + atomic PQ semantics make concurrency/order correctness central.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/xive2.h`
- **Purpose:** POWER10 XIVE2 router/presenter/END-source APIs.
- **Important symbols/config:** `Xive2Router` class table accessors (`get_eas/get_end/get_nvp/get_nvgc/...`), config flags (`XIVE2_*`), TM manipulation APIs.
- **Dependencies:** `xive.h`, `xive2_regs.h`, sysbus.
- **Integration role:** Gen2 interrupt controller abstraction layered over generic XIVE concepts.
- **Risks/study notes:** Gen1 compatibility flags and dual-mode behavior add complexity; must align with register definitions in `xive2_regs.h`.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/xive2_regs.h`
- **Purpose:** Packed register/table field definitions for XIVE2 internals.
- **Important symbols/config:** TIMA word2 bits, structs and field masks for EAS/END/NVP/NVGC, helper predicates/accessors (`xive2_*_is_*`, `xive2_end_qaddr`), backlog op masks.
- **Dependencies:** byte-swap helpers.
- **Integration role:** Bitfield source of truth for XIVE2 table decode/encode and debug output.
- **Risks/study notes:** Endian + bitmask correctness is critical; any mask drift causes misrouted interrupts.

### FILE: `sources/virtualization-containers/qemu/include/hw/ppc/xive_regs.h`
- **Purpose:** Packed register/table field definitions for XIVE (gen1) internals plus common helpers.
- **Important symbols/config:** Trigger payload bits, TIMA offsets/special ops, NSR semantics, `XiveEAS/END/NVT` layouts, endian field helpers (`xive_get_field*`, `xive_set_field*`), queue address extraction.
- **Dependencies:** byte-swap + host bit helpers.
- **Integration role:** Canonical low-level encoding layer for generic XIVE source/router/presenter implementations.
- **Risks/study notes:** Contains architected formats and magic offsets; changes require strict compatibility review and extensive interrupt regression testing.

