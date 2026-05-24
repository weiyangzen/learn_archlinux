# Research: sources/virtualization-containers/qemu/hw/ppc/spapr_rtas_ddw.c

Source group: `group-036309-bcf637e0a8d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/ppc/spapr_nested.c`
- **Purpose:** Implements sPAPR nested virtualization support for two APIs: `NESTED_API_KVM_HV` and `NESTED_API_PAPR` (under `CONFIG_TCG`), including hypercall registration, guest/vCPU lifecycle, state marshaling, L1↔L2 transitions, and nested exit handling.
- **Important symbols/config:**
  - Capability gates: `SPAPR_CAP_NESTED_KVM_HV`, `SPAPR_CAP_NESTED_PAPR`.
  - API/reset entrypoints: `spapr_nested_reset()`, `spapr_nested_api()`, `spapr_exit_nested()`.
  - HV path hypercalls: `h_set_ptbl`, `h_enter_nested`, `h_tlb_invalidate`, `h_copy_tofrom_guest`.
  - PAPR path hypercalls: `H_GUEST_*` handlers (`create`, `delete`, `create_vcpu`, `get/set_state`, `run_vcpu`).
  - State conversion table: `guest_state_element_types[]` with per-element copy helpers and flags.
- **Dependencies:**
  - PPC CPU internals (`CPUPPCState`, SPR accessors, CR/XER helpers, TLB helpers).
  - Address-space mapping (`address_space_map/unmap`) for guest-provided buffers.
  - GLib containers/allocators (`GHashTable`, `g_try_new*`, `g_hash_table_*`).
  - sPAPR hypercall registration APIs.
- **Integration role:** Bridges architectural nested guest semantics to QEMU’s CPU state model and dispatch path; it is the central nested run/exit state machine for TCG on pseries.
- **Risks / notable issues:**
  - Heavy reliance on `assert()` for guest-controlled data paths (risk: debug-only checks vs robust error paths).
  - Very large manual save/load SPR lists are drift-prone.
  - Potential typo in load path: `env->spr[SPR_SPURR] = load->purr;` (likely intended `load->spurr`).
  - `getset_state()` reserved-bit validation condition appears suspicious (`!~(type->mask)`), likely weakening intended mask enforcement.
  - Complex map/unmap length/permission sequencing is fragile and easy to regress.
- **Study notes:** Trace the two run paths separately (`h_enter_nested` for HV and `h_guest_run_vcpu` for PAPR). Then study `guest_state_request_check()` + `guest_state_element_types[]` as the contract layer for PAPR state I/O.

---

### `sources/virtualization-containers/qemu/hw/ppc/spapr_numa.c`
- **Purpose:** Builds pseries NUMA associativity data (FORM1/FORM2), validates topology constraints, writes NUMA-related DT/RTAS properties, and implements `H_HOME_NODE_ASSOCIATIVITY`.
- **Important symbols/config:**
  - Mode switch via CAS bit: `OV5_FORM2_AFFINITY`.
  - FORM1/FORM2 constants (`*_DIST_REF_POINTS`, `*_NUMA_ASSOC_SIZE`).
  - Writers: `spapr_numa_write_associativity_dt()`, `spapr_numa_write_assoc_lookup_arrays()`, `spapr_numa_write_rtas_dt()`.
  - Hypercall: `h_home_node_associativity()`.
- **Dependencies:**
  - `MachineState->numa_state` distance/node data.
  - Option vector helpers (`spapr_ovec_test`).
  - FDT property APIs.
- **Integration role:** Supplies guest-visible NUMA topology encoding consistent with pseries firmware contracts, affecting CPU/resource placement logic in guests.
- **Risks / notable issues:**
  - `spapr_numa_get_numa_level()` range checks (`> 11`, `> 31`, `> 61`) leave boundary values (11/31/61) uncovered.
  - Loop `for (i = nb_numa_nodes; i < nb_numa_nodes; i++)` is a no-op; likely dead/incorrect legacy code.
  - FORM1 assumes non-sparse node-id/index mapping; comment already flags future sparse-NUMA fragility.
- **Study notes:** Compare FORM1 (derived hierarchy) vs FORM2 (direct tables). Verify generated RTAS properties alongside guest kernel expectations for each mode.

---

### `sources/virtualization-containers/qemu/hw/ppc/spapr_nvdimm.c`
- **Purpose:** Implements pseries NVDIMM/SCM integration: validation, DT population, PMEM hotplug attach, SCM hypercalls (metadata, bind/unbind, health, flush), and migration state for async flush operations.
- **Important symbols/config:**
  - Device type: `TYPE_SPAPR_NVDIMM`.
  - Alignment constraints: `SPAPR_MINIMUM_SCM_BLOCK_SIZE`.
  - SCM hypercalls: `H_SCM_READ_METADATA`, `WRITE_METADATA`, `BIND_MEM`, `UNBIND_MEM`, `UNBIND_ALL`, `HEALTH`, `FLUSH`.
  - Async flush state objects and VMState (`vmstate_spapr_nvdimm_states`).
  - Property: `pmem-override` (when `CONFIG_LIBPMEM`).
- **Dependencies:**
  - Generic NVDIMM/PCDIMM backends and label I/O.
  - sPAPR DRC/hotplug infrastructure.
  - Thread pool + AIO polling for background flush.
  - PMEM library path (`pmem_persist`) vs fdatasync fallback.
- **Integration role:** Exposes PAPR Storage Class Memory semantics to guests and links them to host-backed NVDIMM behavior, including migration continuity for in-flight flushes.
- **Risks / notable issues:**
  - Async flush token/state bookkeeping must remain consistent across reset/migration.
  - Migration enforces source/destination backend flush semantics; mismatch causes load failure.
  - Multiple input-parameter checks are strict and easy to break via spec drift.
- **Study notes:** Follow flush lifecycle end-to-end (`h_scm_flush` → worker → completion queues → migration post-load replay). Also review DT property differences for pmem vs non-pmem backends.

---

### `sources/virtualization-containers/qemu/hw/ppc/spapr_ovec.c`
- **Purpose:** Helper module for sPAPR option vectors (bitmaps), including allocation, set/test/clear, subset/intersection, guest-memory parsing, and DT encoding.
- **Important symbols/config:**
  - Limits: `OV_MAXBYTES` (256 bytes), `OV_MAXBITS`.
  - Data structure: `SpaprOptionVector` with private bitmap.
  - Parsing/encoding: `spapr_ovec_parse_vector()`, `spapr_dt_ovec()`.
- **Dependencies:**
  - QEMU bitmap utilities.
  - Physical-memory read helpers (`ldub_phys`).
  - FDT setprop.
  - VMState bitmap migration.
- **Integration role:** Common utility used by CAS/feature-negotiation paths in pseries machine setup.
- **Risks / notable issues:**
  - Bit ordering is guest-endian protocol specific; conversion helpers are correctness-critical.
  - `vector_addr()` walks guest-provided vector table; malformed data handling depends on implicit bounds assumptions.
- **Study notes:** Keep mental model of “guest byte bit order” vs internal bitmap indexing; this prevents subtle capability-negotiation bugs.

---

### `sources/virtualization-containers/qemu/hw/ppc/spapr_pci.c`
- **Purpose:** Core sPAPR PCI host bridge implementation: PHB realize/unrealize/reset, RTAS PCI config + MSI + EEH handlers, DRC-based hotplug/unplug, IOMMU/DMA window setup, MSI window emulation, and PCI/FDT node generation.
- **Important symbols/config:**
  - Lookup helpers: `spapr_pci_find_phb()`, `spapr_pci_find_dev()`.
  - RTAS handlers: read/write config, `ibm,change-msi`, `ibm,query-interrupt-source-number`, EEH-related calls.
  - PHB lifecycle: `spapr_phb_realize()`, `spapr_phb_unrealize()`, `spapr_phb_reset()`.
  - DT emitters: `spapr_dt_phb()`, `spapr_dt_pci_bus()`, `spapr_dt_pci_device()`.
  - Hotplug callbacks via `HotplugHandlerClass`.
- **Dependencies:**
  - PCI core/MSI/MSI-X subsystems.
  - sPAPR IRQ allocator/claim APIs.
  - sPAPR DRC and RTAS registration frameworks.
  - TCE/IOMMU infrastructure.
  - Optional EEH backend hooks from `spapr_pci_vfio.c`.
- **Integration role:** Main pseries PCI plumbing layer connecting guest firmware ABI (RTAS + DT) to QEMU PCI and host interrupt/IOMMU backends.
- **Risks / notable issues:**
  - Large surface area with many stateful interactions (MSI allocation, hotplug sequencing, DRC mapping).
  - Multifunction hotplug/unplug ordering is subtle and failure-prone.
  - DT synthesis must track firmware ABI exactly; minor schema mistakes can break guest boot/hotplug.
- **Study notes:** Read in three passes: (1) RTAS path, (2) PHB lifecycle/memory regions, (3) DT generation/hotplug DRC model.

---

### `sources/virtualization-containers/qemu/hw/ppc/spapr_pci_vfio.c`
- **Purpose:** Provides VFIO-backed EEH (Enhanced Error Handling) operations for sPAPR PHBs.
- **Important symbols/config:**
  - Enabled only under `CONFIG_VFIO_PCI`; otherwise stubs return not-supported.
  - Container checks: `vfio_eeh_container_ok()`.
  - EEH operations wrappers: `spapr_phb_vfio_eeh_set_option/get_state/reset/configure`.
  - Reset preparation clears VFIO device MSI-X enable/cached state.
- **Dependencies:**
  - VFIO legacy container/address-space APIs.
  - Linux `VFIO_EEH_PE_OP` ioctls.
  - PCI walk helpers for vfio-pci device detection.
- **Integration role:** Back-end for EEH RTAS operations invoked from `spapr_pci.c`.
- **Risks / notable issues:**
  - Hard dependency on strict container topology (effectively one group/container); multi-group handling is explicitly unsupported.
  - Host-kernel behavior/version assumptions strongly affect correctness.
- **Study notes:** Map each RTAS EEH verb to VFIO EEH op code to understand guest-visible outcomes.

---

### `sources/virtualization-containers/qemu/hw/ppc/spapr_rng.c`
- **Purpose:** Implements sPAPR RNG device/hypercall (`H_RANDOM`) with either in-kernel KVM RNG path or userspace backend fallback.
- **Important symbols/config:**
  - Device type: `TYPE_SPAPR_RNG`.
  - Properties: `use-kvm`, `rng` backend link.
  - Hypercall handler: `h_random()` retrieves 8 bytes using async entropy callback + semaphore loop.
- **Dependencies:**
  - RNG backend API (`rng_backend_request_entropy`).
  - KVM PPC helper (`kvmppc_enable_hwrng`).
  - Global object lookup (`object_resolve_path_type`).
- **Integration role:** Exposes firmware-level random source for pseries guest hypercalls.
- **Risks / notable issues:**
  - Blocking loop in hypercall path depends on backend responsiveness.
  - Singleton enforcement is runtime-only (`instance_init` warning path).
- **Study notes:** Verify behavior matrix: `use-kvm` success, `use-kvm` fallback to backend, and no-backend failure path.

---

### `sources/virtualization-containers/qemu/hw/ppc/spapr_rtas.c`
- **Purpose:** Core RTAS dispatch and built-in handlers (power control, CPU start/stop, suspend, system parameter access, FWNMI, fadump hooks, OS terminate, etc.).
- **Important symbols/config:**
  - Memory helpers: `rtas_ld`, `rtas_ldq`, `rtas_st`.
  - Dispatch table: `rtas_table[]`, `spapr_rtas_call()`, `spapr_rtas_register()`.
  - DT export: `spapr_dt_rtas_tokens()`.
  - FWNMI-related state updates and migration blocker handling.
- **Dependencies:**
  - Global machine/CPU state and runstate controls.
  - Device tree parsing (`spapr_get_rtas_addr()` reads `/rtas/linux,rtas-base`).
  - KVM hooks for some RTAS features.
- **Integration role:** Central RTAS ABI multiplexer used by multiple sPAPR subsystems; other modules register their RTAS handlers here.
- **Risks / notable issues:**
  - Many handlers rely on strict nargs/nret checks; guest ABI mismatches fail hard.
  - Some compatibility behaviors are intentionally non-strict (e.g., token `0xa` hack, NMI interlock leniency).
  - CPU lifecycle operations touch low-level state (LPCR/MSR/timebase), so regressions are high impact.
- **Study notes:** Treat this as control-plane glue. Cross-reference token registrations from other files (`spapr_pci`, `spapr_rtc`, `spapr_rtas_ddw`).

---

### `sources/virtualization-containers/qemu/hw/ppc/spapr_rtas_ddw.c`
- **Purpose:** Implements RTAS for Dynamic DMA Windows (DDW): query/create/remove/reset PE DMA windows.
- **Important symbols/config:**
  - Window/accounting helpers: active window count, free LIOBN search.
  - Page-mask translation: `spapr_page_mask_to_query_mask()`.
  - RTAS handlers: `ibm,query/create/remove/reset-pe-dma-window`.
- **Dependencies:**
  - PHB lookup from `buid`.
  - TCE table enable/disable operations.
  - DDW capability flag on PHB (`ddw_enabled`).
- **Integration role:** Guest-controlled DMA aperture management on sPAPR PCI PHBs.
- **Risks / notable issues:**
  - Limited window count (`SPAPR_PCI_DMA_MAX_WINDOWS`) and strict parameter checks.
  - Default-window restoration semantics on last-window removal are subtle but required by spec.
- **Study notes:** Follow state transitions of `SpaprTceTable` (`nb_table`, `def_win`) to reason about correctness.

---

### `sources/virtualization-containers/qemu/hw/ppc/spapr_rtc.c`
- **Purpose:** Implements RTAS real-time clock services (`get-time-of-day`, `set-time-of-day`) via a guest-visible offset from host monotonic RTC clock.
- **Important symbols/config:**
  - State: `SpaprRtcState::ns_offset`.
  - Helpers: `spapr_rtc_read()`, `spapr_rtc_import_offset()`.
  - RTAS handlers: `rtas_get_time_of_day()`, `rtas_set_time_of_day()`.
  - VMState migration: saves/restores `ns_offset`.
- **Dependencies:**
  - QEMU clocks/timedate utilities and RTC change QAPI event.
  - RTAS registration framework.
- **Integration role:** Provides pseries firmware RTC ABI while keeping migration-safe guest time continuity.
- **Risks / notable issues:**
  - Time correctness depends on offset arithmetic against host clock; invalid guest input returns parameter errors.
  - `ns` return value in `get-time-of-day` is sourced from full `guest_ns` cast/truncation path, worth careful ABI review.
- **Study notes:** Distinguish “host time now” from “guest RTC time” (host time + persistent offset).

