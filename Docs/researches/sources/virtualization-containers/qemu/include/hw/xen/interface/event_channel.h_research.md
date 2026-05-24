# Research: sources/virtualization-containers/qemu/include/hw/xen/interface/event_channel.h

Source group: `group-036433-222495d8aaa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/arch-arm.h`
- **Purpose:** ARM-specific Xen guest ABI contract (hypercall calling convention, guest-visible register/context structs, ARM platform layout constants).
- **Important symbols/config:** `XEN_HYPERCALL_TAG`, `XEN_GUEST_HANDLE*` macros (ARM pointer-size/alignment behavior), `vcpu_guest_core_regs`, `vcpu_guest_context`, `xen_arch_domainconfig`, `PSR_*`, `PSR_GUEST{32,64}_INIT`, `GUEST_*` memory/IRQ map constants.
- **Dependencies:** Pulled via `xen.h` on `__arm__`/`__aarch64__`; conditional surfaces under `__XEN__` / `__XEN_TOOLS__`.
- **Integration role:** Defines how ARM guests/tooling invoke hypercalls and interpret vCPU/domain context; provides shared layout constants used by toolstack/hypervisor code generation and guest bootstrap assumptions.
- **Risks:** ABI breakage if struct layout/alignment changes; misuse of `XEN_GUEST_HANDLE_PARAM` vs `XEN_GUEST_HANDLE`; stale reliance on hardcoded `GUEST_*` map despite note to prefer DT/FDT; incorrect shared-memory cache attributes can cause coherency bugs.
- **Study notes:** Cross-read with `memory.h` (`XENMEM_add_to_physmap`) and `vcpu.h`; track versioned support notes in comments (supported hypercall subset on ARM).

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/event_channel.h`
- **Purpose:** Defines Xen event channel operations, arguments, and ABI variants (2-level and FIFO).
- **Important symbols/config:** `EVTCHNOP_*` opcodes; per-op structs (`evtchn_bind_interdomain`, `evtchn_send`, `evtchn_unmask`, etc.); status enums `EVTCHNSTAT_*`; FIFO constants (`EVTCHN_FIFO_*`, `evtchn_fifo_control_block`).
- **Dependencies:** Includes `xen.h` for `domid_t`, guest handles, base types.
- **Integration role:** Core async notification primitive for guests, interdomain comms, PIRQs/VIRQs binding, and scheduler wakeups.
- **Risks:** Lost-edge behavior if unmask/pending handling is wrong; `reset`/`init_control` can drop events; privilege constraints on cross-domain status/reset; ABI mode mismatches (2-level vs FIFO).
- **Study notes:** Validate lifecycle patterns: allocate/bind/send/unmask/reset; map with `shared_info` event bitfields in `xen.h`.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/features.h`
- **Purpose:** Feature-bit index registry returned by `XENVER_get_features` and matched to ELF note feature negotiation.
- **Important symbols/config:** `XENFEAT_*` bits (memory model, HVM extras, ARM SMCCC support, direct-mapped vs not-direct-mapped), `XENFEAT_NR_SUBMAPS`.
- **Dependencies:** Included by `version.h`.
- **Integration role:** Guest/tooling capability negotiation at boot/runtime to choose safe code paths.
- **Risks:** Treating unset bits as hard “no” on older Xen without fallback logic; arch-specific bits misapplied cross-arch.
- **Study notes:** Build a feature-probing matrix keyed by interface version and architecture.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/grant_table.h`
- **Purpose:** ABI for interdomain memory sharing and transfer via grant tables.
- **Important symbols/config:** grant entry formats (`grant_entry_v1`, `grant_entry_v2`), flags `GTF_*`, hypercall ops `GNTTABOP_*`, mapping flags `GNTMAP_*`, status codes `GNTST_*`.
- **Dependencies:** Includes `xen.h`; behavior ties to `XENFEAT_gnttab_map_avail_bits` and interface-version guards.
- **Integration role:** Foundation for split drivers/backend-frontend shared rings, grant-mapped I/O buffers, and cross-domain copy/transfer.
- **Risks:** Concurrency ordering/barrier mistakes (commented WMB/CMPXCHG rules); wrong grant version assumptions; leaked/stale mappings if map/unmap handle lifecycle is incorrect; privilege/domain-id misuse.
- **Study notes:** Track v1/v2 structural differences and when status frames (`get_status_frames`) are required.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/memory.h`
- **Purpose:** Xen memory-management hypercall ABI (reservation changes, physmap mappings, memory maps, sharing/access/paging extensions, resource acquisition, vNUMA info).
- **Important symbols/config:** `XENMEM_*` subops; `xen_memory_reservation`, `xen_memory_exchange`, `xen_add_to_physmap{,_batch}`, `xen_mem_access_op`, `xen_mem_sharing_op`, `xen_mem_acquire_resource`, `xen_vnuma_topology_info`.
- **Dependencies:** Includes `xen.h` and `physdev.h`; heavy `__XEN_INTERFACE_VERSION__` conditional fields.
- **Integration role:** Main memory control surface for guests and toolstack, including mapping shared info/grant tables and advanced control (PoD, sharing, resource export).
- **Risks:** GPFN/GMFN/MFN confusion; partial-success semantics in batch/exchange ops; required zeroed padding/union fields for ABI safety; privileged-only operations returning permission failures.
- **Study notes:** Build per-subop call contracts (IN/OUT/partial update behavior) before implementation.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/physdev.h`
- **Purpose:** Physical-device and interrupt control hypercall ABI.
- **Important symbols/config:** `PHYSDEVOP_*` commands (EOI, IRQ query, PIRQ map/unmap, PCI device add/remove, MSI restore, debug port ops), structs `physdev_map_pirq`, `physdev_pci_device_add`, flags `XENIRQSTAT_*`, legacy aliases.
- **Dependencies:** Includes `xen.h`; version aliases gate older naming/behavior.
- **Integration role:** Used mainly by privileged/hardware domains to broker physical IRQ/PCI resources into Xen domain model.
- **Risks:** Using obsolete/compat operations across interface versions; incorrect PIRQ/MSI type handling; privilege assumptions in non-dom0 domains.
- **Study notes:** Separate modern `physdev_op` path from compat macros when auditing call sites.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/sched.h`
- **Purpose:** Guest scheduler interaction ABI (yield/block/shutdown/poll/watchdog/pin override).
- **Important symbols/config:** `SCHEDOP_*`, `sched_*` argument structs, shutdown reasons `SHUTDOWN_*`.
- **Dependencies:** Includes `event_channel.h` for poll port typing.
- **Integration role:** Guest control path for cooperative scheduling and lifecycle signaling to control stack.
- **Risks:** Suspend-specific calling requirements (extra register context for some guests); misunderstood async semantics around blocking and remote shutdown.
- **Study notes:** Correlate with arch notes (e.g., ARM comments elsewhere about `SCHEDOP_block` preference).

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/trace.h`
- **Purpose:** Event ID taxonomy and record/buffer layout for Xen tracing.
- **Important symbols/config:** class/subclass macros `TRC_*`, scheduler ID encoding macros, format flags (`TRC_64_FLAG`), record/container structs `t_rec`, `t_buf`, `t_info`.
- **Dependencies:** Standalone header; consumed by tracing producers/consumers.
- **Integration role:** Shared contract for hypervisor trace emission and dom0/tooling ingestion/decoding.
- **Risks:** Mis-decoding packed bitfields/extra words; confusion between class/subclass/event composition macros; 32/64-bit record interpretation mismatches.
- **Study notes:** Document decoder logic for `TRC_HD_EXTRA`, `cycles_included`, and per-event format variants.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/vcpu.h`
- **Purpose:** vCPU lifecycle and telemetry ABI (init/up/down, runstate, timers, per-vCPU shared registrations).
- **Important symbols/config:** `VCPUOP_*`, `vcpu_runstate_info`, `RUNSTATE_*`, registration structs for runstate/vcpu info/time memory areas, timer flags `VCPU_SSHOTTMR_future`.
- **Dependencies:** Includes `xen.h`.
- **Integration role:** Used by guest kernels/tooling for CPU bringup, observability, timing, and interrupt/control interactions.
- **Risks:** `VCPUOP_down` asynchronous behavior causing racey teardown assumptions; one-time registration semantics; architecture-specific meaning for address unions.
- **Study notes:** Validate all “called only once” contracts and host-side expectations before retries/fallbacks.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/version.h`
- **Purpose:** ABI for querying Xen version/build/capabilities/features and guest handle metadata.
- **Important symbols/config:** `XENVER_*` ops; `xen_compile_info`, `xen_feature_info`, `xen_build_id`.
- **Dependencies:** Includes `xen.h` and then `features.h`.
- **Integration role:** Early discovery API used by guests/toolstack to branch on Xen capabilities and interface support.
- **Risks:** Mixed return conventions (`version/pagesize/build_id` differ from normal 0/-errno style); variable-length `build_id` handling must size-probe correctly.
- **Study notes:** Standardize helper wrappers per op to avoid repeated call-contract mistakes.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/xen-compat.h`
- **Purpose:** Interface-version selection and compatibility guardrail header.
- **Important symbols/config:** `__XEN_LATEST_INTERFACE_VERSION__`, defaulting of `__XEN_INTERFACE_VERSION__`, compile-time upper-bound check, `COMPAT_FLEX_ARRAY_DIM`.
- **Dependencies:** Upstream root include for `xen.h`.
- **Integration role:** Controls conditional ABI shape across all Xen public headers.
- **Risks:** Silent fallback to legacy `0x00000000` for guests not defining interface version can expose old compatibility paths unexpectedly.
- **Study notes:** Pin explicit `__XEN_INTERFACE_VERSION__` in consumers to avoid accidental legacy ABI.

## FILE: `sources/virtualization-containers/qemu/include/hw/xen/interface/xen.h`
- **Purpose:** Central Xen public ABI umbrella: architecture dispatch, core types, hypercall numbers, MMU/MMUEXT contracts, DOMID/VIRQ constants, shared structures (`vcpu_info`, `shared_info`, `start_info`).
- **Important symbols/config:** `__HYPERVISOR_*` numbers and compatibility remaps; `DOMID_*`; `VIRQ_*`; `mmu_update/mmuext_op`; `UVMF_*`; `vcpu_time_info`; `shared_info`; `start_info`; guest-handle and flex-array helpers.
- **Dependencies:** Includes `xen-compat.h`, then `arch-x86/xen.h` or `arch-arm.h`; many other headers depend on this.
- **Integration role:** Canonical contract surface tying guest OS, toolstack, and hypervisor ABI together.
- **Risks:** High ABI fragility from conditional compilation/version remapping; strict page-table update rules easy to violate; time-info seqlock protocol misuse can yield inconsistent clocks.
- **Study notes:** Treat as primary reference map; read together with arch header and operation-specific headers (`memory.h`, `event_channel.h`, `grant_table.h`) when tracing call flows.

