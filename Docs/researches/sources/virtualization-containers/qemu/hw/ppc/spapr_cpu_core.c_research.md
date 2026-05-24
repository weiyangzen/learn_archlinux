# Research: sources/virtualization-containers/qemu/hw/ppc/spapr_cpu_core.c

Source group: `group-036308-fb60faf118f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/spapr_caps.c`
- **Purpose:** Central capability framework for pSeries machine features (`cap-*`), including CLI/QOM property parsing, defaulting, runtime validation, per-CPU application, and migration compatibility checks.
- **Important symbols/config:** `SpaprCapPossible`, `SpaprCapabilityInfo`, `capability_table[SPAPR_CAP_NUM]`, getters/setters (`spapr_cap_get/set_*`), `default_caps_with_cpu()`, `spapr_caps_*()` lifecycle, `SPAPR_CAP_MIG_STATE` macro-generated VMState fragments.
- **Dependencies:** CPU feature flags (`CPUPPCState`), KVM probes/setters (`kvmppc_*`), TCG/KVM mode checks, page-size helpers, migration vmstate, machine compat/PVR checks.
- **Integration role:** Exposes machine properties (`cap-htm`, `cap-ibs`, `cap-hpt-max-page-size`, etc.), gates boot/runtime behavior, and feeds other paths (e.g., CPU LPCR config and hypercall-visible characteristics).
- **Risks:** Ordered enum-string mappings are ABI-sensitive (must remain supersets); several checks depend on `first_cpu`; many apply paths are fatal (`error_fatal`); migration rejects incoming streams with higher source capability level.
- **Study notes:** Trace `spapr_caps_init()` → `spapr_caps_apply()` → `spapr_caps_cpu_apply()` and compare with `h_get_cpu_characteristics()` in `spapr_hcall.c` for guest-visible effects.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/spapr_cpu_core.c`
- **Purpose:** Implements sPAPR CPU core device as container of per-thread `PowerPCCPU` objects, with realize/unrealize/reset/hotplug behavior.
- **Important symbols/config:** `spapr_reset_vcpu()`, `spapr_cpu_set_entry_state()`, `spapr_create_vcpu()`, `spapr_realize_vcpu()`, VMState subsections for VPA/SLB shadow/DTL, core type registration macros (`DEFINE_SPAPR_CPU_CORE_TYPE`).
- **Dependencies:** QOM/qdev lifecycle, PPC SPR/MSR/LPCR handling, TB init/reset/free, KVM register hooks, interrupt-controller hooks (`spapr_irq_cpu_intc_*`), capability per-CPU apply.
- **Integration role:** Owns guest-visible vCPU reset semantics and boot/hotplug bring-up; ties CPU thread objects to machine topology (`core_id`, `node_id`, `vcpu_id`).
- **Risks:** Error-path complexity in realize/unrealize can leak/misorder cleanup if modified carelessly; resets alter low-level state assumptions (MSR/LPCR/PSSCR) that affect guest boot and stop/start behavior.
- **Study notes:** Follow hotplug path: `spapr_cpu_core_realize()` → per-thread create/realize → reset handler registration; then compare with machine reset flow.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/spapr_drc.c`
- **Purpose:** Dynamic Reconfiguration Connector (DRC) framework for CPU/PCI/LMB/PHB/PMEM hotplug state machines plus RTAS control surface.
- **Important symbols/config:** DRC index encoding (`DRC_INDEX_TYPE_SHIFT`), state transition handlers (`drc_isolate/unisolate_*`, `drc_set_usable/unusable`), `spapr_drc_attach()`, `spapr_drc_unplug_request()`, `spapr_dt_drc()`, RTAS handlers (`set-indicator`, `get-sensor-state`, `ibm,configure-connector`).
- **Dependencies:** QOM alias container (`dr-connector`), libfdt traversal/building, RTAS return codes, hotplug callbacks (`spapr_core_release`, `spapr_phb_remove_pci_device_cb`, memory rollback for LMB).
- **Integration role:** Canonical registry/lookup for hotpluggable entities (`spapr_drc_by_index/id`), migration/reset persistence of unplug/state, and device-tree exposure of DRC topology.
- **Risks:** Strict state machine invariants; iterator invalidation during reset/unplug is handled by restart logic and easy to break; FDT streaming in configure-connector depends on maintained cursor/depth state.
- **Study notes:** Map DRC transitions against guest RTAS call sequences; correlate with hotplug event generation in `spapr_events.c`.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/spapr_events.c`
- **Purpose:** RTAS event infrastructure: event-source IRQ DT wiring, event queueing/dequeueing, EPOW/hotplug/machine-check log construction, and RTAS delivery APIs.
- **Important symbols/config:** RTAS log format constants/packed structs, `SpaprEventSource`, queue helpers (`rtas_event_log_queue/dequeue/contains`), `spapr_hotplug_req_*`, FWNMI machine-check path (`spapr_mce_req_event()`, interlock, migration blocker), RTAS handlers (`check-exception`, `event-scan`).
- **Dependencies:** IRQ subsystem (`spapr_qirq`), option vectors (`OV5_HP_EVT`), DRC types, RTC for timestamps, migration blocker API.
- **Integration role:** Bridges internal state changes (powerdown, hotplug, MCE) into guest-consumable RTAS logs and interrupts.
- **Risks:** FWNMI interlock correctness is critical (nested/interrupted delivery paths can panic guest); migration blocker is best-effort; many protocol constants are fixed-format and fragile.
- **Study notes:** Track how event masks map to event classes and IRQs; verify legacy-vs-modern hotplug interrupt routing logic.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/spapr_fadump.c`
- **Purpose:** Implements firmware-assisted dump (fadump) registration and crash-time memory/register preservation for pSeries.
- **Important symbols/config:** `do_fadump_register()`, `fadump_preserve_mem()`, `do_preserve_region()`, CPU register serialization (`populate_cpu_reg_entries()`, `get_cpu_state_data()`), `trigger_fadump_boot()`.
- **Dependencies:** RTAS arg memory access, `AddressSpace` read/write with `MemTxAttrs`, CPU iteration/synchronization, reboot/panic paths.
- **Integration role:** Persists registered dump layout in machine state, populates dump sections at crash trigger, and marks next boot as dump-active via status flags.
- **Risks:** Assumed interpretation of dump status bits is documented but not strongly standardized; partial region failures are non-fatal by design and rely on per-section flags; register entry count must stay in sync with `FADUMP_PER_CPU_REG_ENTRIES`.
- **Study notes:** Validate endian conversions and region-type handling first; then compare emitted register IDs with PAPR table expectations.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/spapr_hcall.c`
- **Purpose:** Main pSeries hypercall implementation/dispatch layer (PAPR/KVM/SVM opcode spaces) covering MMU, CPU control, RTAS bridge, CAS negotiation, and misc service hcalls.
- **Important symbols/config:** Dispatch tables (`papr_hypercall_table`, `kvmppc_hypercall_table`, `svm_hypercall_table`), registration APIs, key hcalls: `h_register_vpa`, `h_cede/confer/prod/join`, `h_register_process_table`, `h_resize_hpt_*`, `h_client_architecture_support`, `h_get_cpu_characteristics`, `h_update_dt`.
- **Dependencies:** KVM/TCG bifurcation, MMU/hash-radix helpers, option vectors, DRC reset/event cleanup, CPU run-state APIs, FDT build/update.
- **Integration role:** Core guest↔hypervisor ABI surface for pseries; coordinates machine-mode negotiation (CAS), interrupt/MMU mode switching, and runtime control paths.
- **Risks:** Some invalid negotiation paths call `exit()` (hard process termination); many flag/parameter contracts are subtle and architecture-specific; direct physical-memory operations can fail silently if caller assumptions change.
- **Study notes:** Read CAS flow end-to-end (`do_client_architecture_support`) before touching related features; it is a convergence point for MMU/IRQ/hotplug/FDT behavior.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/spapr_iommu.c`
- **Purpose:** sPAPR TCE (IOMMU) table device: allocation, translation, hypercall updates, migration, and DT export of DMA windows.
- **Important symbols/config:** `SpaprTceTable`, global `spapr_tce_tables`, translation (`spapr_tce_translate_iommu`), mutators (`h_put_tce`, `h_put_tce_indirect`, `h_stuff_tce`, `h_get_tce`), VFIO toggle (`spapr_tce_set_need_vfio`), vmstate descriptors.
- **Dependencies:** KVM PPC TCE ioctls, IOMMU notifier APIs, memory-region IOMMU backend, migration hooks, libfdt property emitters.
- **Integration role:** Backing implementation for VIO/PCI DMA remapping and guest TCE hypercalls; provides `MemoryRegion` roots for devices.
- **Risks:** LIOBN uniqueness/global list lifecycle must remain consistent; replay over large windows can be expensive; dev-IOTLB unmap notifier is explicitly unsupported.
- **Study notes:** Follow enable/disable/post-load paths to understand when backing tables move between userspace and KVM-managed allocations.

## FILE: `sources/virtualization-containers/qemu/hw/ppc/spapr_irq.c`
- **Purpose:** sPAPR interrupt frontend managing XICS/XIVE/dual modes, MSI allocation, IRQ claim/free, and active-controller switching.
- **Important symbols/config:** backend descriptors (`spapr_irq_xics/xive/dual`), `spapr_irq_check()`, `spapr_irq_init()`, `spapr_irq_update_active_intc()`, MSI bitmap allocator (`spapr_irq_msi_alloc/free`), CPU intc fanout helpers.
- **Dependencies:** KVM irqchip mode checks, XICS/XIVE device classes, OV5 negotiation bits (`OV5_XIVE_EXPLOIT`), VFIO notification (`kvm_irqchip_change_notify`).
- **Integration role:** Provides unified IRQ API to devices while abstracting selected interrupt controller mode and CAS-driven mode transitions.
- **Risks:** Compatibility matrix is strict (CPU generation, KVM nested/old XICS disconnect behavior, split irqchip unsupported); incorrect active-intc switching can desync guest IRQ delivery.
- **Study notes:** Study initialization and CAS transition sequence together, especially dual-mode machines where active controller can change after negotiation.

