# Research: sources/virtualization-containers/qemu/accel/hvf/entitlements.plist

Source group: `group-036059-2be326a6bde4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/accel/hvf/entitlements.plist`

- **Purpose**: macOS code-signing entitlement enabling Hypervisor.framework access.
- **Important config**: `com.apple.security.hypervisor = true`.
- **Dependencies**: Apple code-signing + Hypervisor.framework runtime checks.
- **Integration role**: Required by HVF init path; `hvf-all.c` explicitly reports `HV_DENIED` and points to this entitlement when VM creation fails.
- **Risks**: Missing/incorrect signing causes hard startup failure for HVF acceleration.
- **Study notes**: This is deployment/runtime packaging-critical, not a build-time C dependency.

---

### `sources/virtualization-containers/qemu/accel/hvf/hvf-accel-ops.c`

- **Purpose**: Implements HVF-facing `AccelOps` for vCPU lifecycle, CPU thread loop, state sync, breakpoints, and vCPU stats.
- **Important symbols/configuration**:
  - Global `HVFState *hvf_state`.
  - CPU sync hooks: `hvf_cpu_synchronize_state`, `*_post_reset`, `*_post_init`, `*_pre_loadvm`.
  - vCPU lifecycle: `hvf_init_vcpu`, `hvf_vcpu_destroy`, `hvf_cpu_thread_fn`, `hvf_start_vcpu_thread`.
  - Debug/breakpoints: `hvf_insert_breakpoint`, `hvf_remove_breakpoint`, `hvf_remove_all_breakpoints`, `hvf_update_guest_debug`, SW BP list via `QTAILQ`.
  - Stats: `hvf_get_vcpu_stats` using `hv_vcpu_get_exec_time` + `mach_timebase_info`.
  - Registration: `hvf_accel_ops_class_init`, `type_init(...)`.
- **Dependencies**:
  - QEMU core threading/event APIs (`run_on_cpu`, `CPU_FOREACH`, `qemu_thread_create`, BQL/RCU helpers).
  - HVF arch-specific hooks (`hvf_arch_*`) from `system/hvf_int.h`.
  - Apple HV API (`hv_vcpu_create`, `hv_vcpu_destroy`, `hv_vcpu_get_exec_time`).
  - GDB breakpoint enums and guest debug flow.
- **Integration role**: Bridges generic accelerator operation callbacks to HVF + arch backends; this is the per-vCPU execution/control plane.
- **Risks**:
  - Concurrency correctness around `vcpu_dirty` and `run_on_cpu` ordering.
  - Breakpoint consistency across CPUs and mixed SW/HW paths.
  - Signal handler setup (`SIG_IPI`) and thread lifecycle edge cases.
  - Assert/abort behavior on HVF API failures (fail-fast, little recovery).
- **Study notes**:
  - Read alongside arch backends (`hvf_arch_*`) to understand register sync/debug semantics.
  - `cpu->vcpu_dirty` is key: governs when register state is pulled/pushed between QEMU and HVF.
  - Breakpoint use-counting avoids duplicate SW BP insertion at same PC.

---

### `sources/virtualization-containers/qemu/accel/hvf/hvf-all.c`

- **Purpose**: HVF accelerator initialization and VM memory mapping/protection integration with QEMU memory listeners.
- **Important symbols/configuration**:
  - Globals: `hvf_allowed`, `hvf_kernel_irqchip`, `hvf_nested_virt`, `hvf_kernel_irqchip_override`.
  - Error helpers: `hvf_return_string`, `assert_hvf_ok_impl`.
  - Memory mapping/protection: `hvf_set_phys_mem`, `do_hv_vm_protect`, `hvf_protect_clean_range`, `hvf_unprotect_dirty_range`.
  - Dirty logging hooks: `hvf_log_start`, `hvf_log_stop`, `hvf_log_clear`.
  - Accel init/class: `hvf_accel_init`, `hvf_accel_class_init`, property `kernel-irqchip`.
- **Dependencies**:
  - QEMU memory subsystem (`MemoryListener`, `MemoryRegionSection`, `address_space_memory`).
  - HVF VM APIs (`hv_vm_map`, `hv_vm_unmap`, `hv_vm_protect`) and arch init (`hvf_arch_vm_create`, `hvf_arch_init`).
  - Machine-class callbacks (`get_physical_address_range`, `get_kernel_irqchip_default`).
  - Tracepoints (`trace_hvf_vm_map/unmap/protect`).
- **Integration role**: Entry point that creates HVF VM, registers memory listener, configures accelerator capabilities/properties, and links machine memory events to HVF mappings.
- **Risks**:
  - Page-alignment constraints can force unmap/trap behavior for unaligned sections.
  - Misconfigured `kernel-irqchip` path (especially x86 currently unsupported ON mode).
  - `HV_DENIED` due to missing entitlement is fatal.
  - Dirty logging protection toggles must stay consistent to avoid stale permissions.
- **Study notes**:
  - Memory listener behavior is central to understanding guest RAM visibility in HVF.
  - Physical address range negotiation with machine class can affect guest compatibility.
  - Failures are mostly assert/exit oriented rather than recoverable.

---

### `sources/virtualization-containers/qemu/accel/hvf/meson.build`

- **Purpose**: Build-system wiring for HVF accelerator sources.
- **Important config**: Adds `hvf-all.c` and `hvf-accel-ops.c` when `CONFIG_HVF` is enabled.
- **Dependencies**: Meson `system_ss` source set and QEMU config option `CONFIG_HVF`.
- **Integration role**: Compile-time gate; no HVF object code is built without config enablement.
- **Risks**: Mis-set config can silently exclude HVF support from binary.
- **Study notes**: Minimal file, but authoritative for whether these sources participate in system build.

---

### `sources/virtualization-containers/qemu/accel/hvf/trace-events`

- **Purpose**: Declares HVF tracing events for VM map/unmap/protect operations.
- **Important symbols/configuration**:
  - `hvf_vm_map(...)`
  - `hvf_vm_unmap(...)`
  - `hvf_vm_protect(...)`
  - Format strings include paddr/size/flags and `R/W/X` view.
- **Dependencies**: QEMU tracing generator and runtime trace backend.
- **Integration role**: Observability for memory mapping/protection transitions in `hvf-all.c`.
- **Risks**: Limited event scope; does not directly cover vCPU execution/debug paths.
- **Study notes**: Useful first stop for diagnosing mapping/protection bugs and dirty-log transitions.

---

### `sources/virtualization-containers/qemu/accel/hvf/trace.h`

- **Purpose**: Local include bridge to generated HVF trace header.
- **Important symbols/configuration**: Includes `trace/trace-accel_hvf.h`.
- **Dependencies**: Generated trace header from trace-events build pipeline.
- **Integration role**: Enables C files in this directory to call trace macros consistently.
- **Risks**: Build breaks if trace generation/inclusion paths are inconsistent.
- **Study notes**: Tiny but required glue between trace declarations and instrumentation call sites.

