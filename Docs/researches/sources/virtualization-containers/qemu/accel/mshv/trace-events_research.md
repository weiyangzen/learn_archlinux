# Research: sources/virtualization-containers/qemu/accel/mshv/trace-events

Source group: `group-036061-e80c7e4a1168`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/accel/mshv/irq.c`
- **Purpose**: Implements MSHV interrupt plumbing for QEMU: MSI route lifecycle, irqfd registration/unregistration, route commit to kernel, and Hyper-V virtual interrupt injection.
- **Important symbols/config**
  - Global MSI state: `static MshvMsiControl *msi_control`, `msi_control_mutex`.
  - Route ops: `add_msi_routing`, `set_msi_routing`, `remove_msi_routing`, `commit_msi_routing_table`.
  - IRQFD ops: `irqfd`, `register_irqfd`, `register_irqfd_with_resample`, `unregister_irqfd`.
  - Public hooks: `mshv_irqchip_add_msi_route`, `mshv_irqchip_update_msi_route`, `mshv_irqchip_commit_routes`, notifier add/remove.
  - Reserved GSI policy: `mshv_reserve_ioapic_msi_routes()` reserves `0..IOAPIC_NUM_PINS-1` via dummy routes.
  - Flags/macros: `MSHV_IRQFD_RESAMPLE_FLAG`, `MSHV_IRQFD_BIT_DEASSIGN_FLAG`, `MSHV_MAX_MSI_ROUTES`.
- **Dependencies**
  - Kernel UAPI/ioctls: `MSHV_SET_MSI_ROUTING`, `MSHV_IRQFD`.
  - QEMU subsystems: PCI/MSI (`pci_get_msi_message`), eventfd notifier, IOAPIC constants, tracing/error reporting.
  - Global accelerator state: `mshv_state->vm`.
- **Integration role**: Core interrupt backend used by VM init and runtime device IRQ wiring; called from accelerator init flow (`mshv-all.c`) and device interrupt notifier paths.
- **Risks**
  - Hash-table iteration order is unspecified; route table order may vary (likely acceptable if kernel uses `gsi` field, but worth confirming).
  - `mshv_irqchip_commit_routes()` aborts process on commit failure (hard-fail behavior).
  - Mixed error conventions (`-1` vs `-errno`) across helpers.
  - Manual memory ownership around hash values relies on consistent remove/free discipline.
- **Study notes**
  - Tracepoints (`mshv_*msi*`, `mshv_register_irqfd`) are the fastest way to reconstruct IRQ lifecycle.
  - Validate route exhaustion behavior (`MSHV_MAX_MSI_ROUTES`) and interaction with IOAPIC pre-reservation under heavy MSI-X usage.

---

### `sources/virtualization-containers/qemu/accel/mshv/mem.c`
- **Purpose**: Manages guest memory map/unmap to MSHV and provides guest memory read/write helpers with decode-error behavior for unmapped MMIO.
- **Important symbols/config**
  - Kernel mapping wrapper: `set_guest_memory()` with `MSHV_SET_GUEST_MEMORY`.
  - Mapping logic: `map_or_unmap()`, uses `MSHV_SET_MEM_BIT_UNMAP`, `...EXECUTABLE`, `...WRITABLE`.
  - Address alignment: `align_section()` rounds to host page size/mask.
  - Memory listener path entry: `mshv_set_phys_mem()`.
  - Access helpers: `mshv_guest_mem_read`, `mshv_guest_mem_write`; decode errors are softened (read returns `0xFF`, write warns and ignores).
- **Dependencies**
  - QEMU memory core: `address_space_rw`, `MemoryRegionSection`, `memory_region_get_ram_ptr`.
  - Global VM handle: `mshv_state->vm`.
  - Kernel UAPI: `struct mshv_user_mem_region`, page shift constants.
- **Integration role**: Backing implementation for memory listener callbacks in `mshv-all.c`; defines how guest RAM/MMIO visibility is communicated to MSHV.
- **Risks**
  - `int128_get64(section->size)` assumes section size fits 64-bit.
  - Unmapped MMIO read emulation (`0xFF`) may hide mapping bugs if callers expect strict faults.
  - `abort()` on mapping failure in `mshv_set_phys_mem` makes mapping errors fatal.
- **Study notes**
  - Focus on ROM/ROMD/writable non-RAM branches in `mshv_set_phys_mem`; this controls trap-vs-map behavior for device regions.
  - Alignment math is critical for subtle subpage section issues.

---

### `sources/virtualization-containers/qemu/accel/mshv/meson.build`
- **Purpose**: Build-system registration of MSHV accelerator sources.
- **Important symbols/config**
  - Conditional inclusion: `system_ss.add(when: 'CONFIG_MSHV', if_true: files(...))`.
  - Compiled units: `irq.c`, `mem.c`, `msr.c`, `mshv-all.c`.
- **Dependencies**
  - Meson option/config symbol `CONFIG_MSHV`.
- **Integration role**: Gate controlling whether MSHV backend participates in system build.
- **Risks**
  - Missing source here silently drops runtime functionality from builds.
- **Study notes**
  - Keep this list synced with new backend files (and trace generation expectations).

---

### `sources/virtualization-containers/qemu/accel/mshv/mshv-all.c`
- **Purpose**: Main accelerator implementation: device open/init, partition creation/configuration, memory/ioeventfd listener registration, vCPU lifecycle/threading, execution loop, and accel class wiring.
- **Important symbols/config**
  - Globals: `bool mshv_allowed;`, `MshvState *mshv_state;`.
  - Device/partition init: `init_mshv`, `create_partition`, `set_synthetic_proc_features`, `initialize_vm`, `create_vm`.
  - Time freeze control via hvcall: `set_time_freeze`, `pause_vm`, `resume_vm`.
  - Memory listeners: `mshv_memory_listener` + callbacks `mem_region_add/del`, `mem_ioeventfd_add/del`.
  - IO eventfd path: `ioeventfd`, `register_ioevent`, `unregister_ioevent`, `Datamatch`.
  - Hypercall wrapper: `mshv_hvcall`.
  - vCPU flow: `mshv_init_vcpu`, `mshv_cpu_exec`, `mshv_vcpu_thread`, `mshv_start_vcpu_thread`.
  - CPU sync hooks: post-init/reset/pre-loadvm/state sync, `cpu->accel->dirty` protocol.
  - QOM registration: `mshv_accel_type`, `mshv_accel_ops_type`, `type_init`.
- **Dependencies**
  - `/dev/mshv`, MSHV ioctls (`MSHV_CREATE_PARTITION`, `MSHV_INITIALIZE_PARTITION`, `MSHV_IOEVENTFD`, `MSHV_ROOT_HVCALL`).
  - Hyper-V headers/types (`hv_input_set_partition_property`, feature bitfields).
  - Arch-specific extension points: `mshv_arch_*` functions.
  - QEMU core threading/runstate/BQL/memory listener/cpu event framework.
- **Integration role**: Central orchestrator linking kernel MSHV interface with QEMU accel, CPU, memory, and eventfd infrastructure.
- **Risks**
  - Multiple fatal paths use `abort()` (ioeventfd registration failure, vCPU run failure).
  - `pause_vm(*vm_fd)` return value ignored in `create_vm`; frozen-partition expectation may silently fail.
  - Signal handler notes TODO for immediate-exit ioctl; current kick-only behavior may have latency/semantics gaps.
  - Error code handling is mixed (`-1` vs `-errno`), complicating upstream callers.
- **Study notes**
  - Read alongside `system/mshv*.h` and arch-specific files to understand full vCPU register/exit model.
  - Tracepoints plus `mshv_cpu_exec` switch on `exit_reason` are key for runtime behavior analysis.

---

### `sources/virtualization-containers/qemu/accel/mshv/msr.c`
- **Purpose**: Filters and applies MSR writes by mapping guest MSR indices to Hyper-V register names and issuing generic register set operations.
- **Important symbols/config**
  - Allowlist: `supported_msrs[64]`, sorted at load time by constructor `init_sorted_msr_map`.
  - Lookup helpers: `mshv_is_supported_msr` (binary search), `mshv_msr_to_hv_reg_name` (large switch map).
  - Write path: `mshv_configure_msr` -> builds filtered `GList` -> `set_msrs` -> `mshv_set_generic_regs`.
- **Dependencies**
  - Hyper-V register enums/constants (`hvgdk_mini.h`), x86 MSR constants, QEMU `CPUState`.
  - Internal backend API: `mshv_set_generic_regs`.
- **Integration role**: Compatibility/security boundary limiting MSR programming to known supported subset before touching hypervisor register interface.
- **Risks**
  - Allowlist and mapping switch can drift out of sync as new MSRs are added.
  - Constructor-based sorting depends on startup ordering assumptions (usually fine in C runtime).
  - Unsupported MSRs are silently dropped by `mshv_configure_msr` (not reported), which may obscure guest expectations.
- **Study notes**
  - Review coverage gaps between `supported_msrs` and mapping cases (some mapping cases exist for MSRs not in current allowlist).
  - Track future feature enablement via explicit allowlist updates.

---

### `sources/virtualization-containers/qemu/accel/mshv/trace-events`
- **Purpose**: Declares static tracepoints for MSHV accelerator operations (vcpu thread start, memory map/unmap, ioeventfd, IRQ/MSI routing, hypercall args, MMIO/mem accesses).
- **Important symbols/config**
  - IRQ/MSI lifecycle events: `mshv_set_msi_routing`, `mshv_add_msi_routing`, `mshv_commit_msi_routing_table`, etc.
  - Memory/access events: `mshv_map_memory`, `mshv_unmap_memory`, `mshv_mem_read/write`, `mshv_insn_fetch`.
  - Hypercall argument trace: `mshv_hvcall_args`.
- **Dependencies**
  - QEMU trace generation pipeline; consumed through generated `trace/trace-accel_mshv.h`.
- **Integration role**: Observability surface for debugging accelerator behavior and regression triage.
- **Risks**
  - Format specifier mismatch risk if argument types change in callsites.
  - High-frequency memory traces can be noisy/perf-impactful when enabled broadly.
- **Study notes**
  - Enable selectively (IRQ or memory subsets) for focused diagnosis.
  - Use these names to map runtime events back to exact control paths quickly.

---

### `sources/virtualization-containers/qemu/accel/mshv/trace.h`
- **Purpose**: Thin include bridge to generated MSHV trace header.
- **Important symbols/config**
  - Includes `trace/trace-accel_mshv.h`.
- **Dependencies**
  - Generated artifacts from `trace-events`.
- **Integration role**: Standard local include used by backend C files for `trace_mshv_*` macros.
- **Risks**
  - Build break if trace generation naming/path changes.
- **Study notes**
  - No logic here; relevance is build/trace integration consistency.

