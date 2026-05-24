# Research: sources/virtualization-containers/qemu/accel/kvm/kvm-accel-ops.c

Source group: `group-036060-eeacf8e9e75f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/accel/kvm/kvm-accel-ops.c`

**Purpose**
- Wires KVM-specific CPU-thread/runtime behaviors into QEMU’s generic `AccelOps` class.
- Defines the vCPU thread loop lifecycle for KVM-backed CPUs.

**Important symbols/configuration**
- `kvm_vcpu_thread_fn`: vCPU thread main loop (`kvm_init_vcpu` → run loop with `kvm_cpu_exec` → `kvm_destroy_vcpu`).
- `kvm_start_vcpu_thread`: names and creates joinable vCPU thread.
- `kvm_vcpu_thread_is_idle`: idle policy tied to `kvm_halt_in_kernel()`.
- `kvm_cpus_are_resettable`: blocks reset when `guest_state_protected` is active.
- `kvm_accel_ops_class_init`: assigns function pointers (`synchronize_*`, interrupt handling, guest debug hooks).
- `kvm_accel_ops_type` + `type_init`: registers abstract accel-ops type `accel-ops-kvm`.

**Dependencies**
- Core CPU/thread/runstate: `CPUState`, BQL, RCU, CPU event processing.
- KVM execution/sync entry points from `kvm-all.c` / arch code (`kvm_cpu_exec`, `kvm_cpu_synchronize_*`).
- Optional guest debug support under `TARGET_KVM_HAVE_GUEST_DEBUG`.

**Integration role**
- Thin adapter between generic accelerator framework and concrete KVM execution primitives.
- Central place where KVM becomes “active” for per-vCPU threading semantics.

**Risks**
- Thread loop termination condition (`!cpu->unplug || cpu_can_run(cpu)`) is subtle; wrong assumptions can hang teardown.
- Relies on strict BQL/RCU ordering and side effects of helper calls.

**Study notes**
- Pair with `kvm_cpu_exec()` in `kvm-all.c` for full run-loop behavior.
- Compare with other accel backends’ `*-accel-ops.c` for framework expectations.

---

### `sources/virtualization-containers/qemu/accel/kvm/kvm-all.c`

**Purpose**
- Main KVM backend implementation: VM creation, vCPU lifecycle, memory slot management, dirty tracking, IRQ routing/injection, ioctl wrappers, signal handling, guest-debug integration, stats exposure, and accelerator object properties.

**Important symbols/configuration**
- Global/runtime state: `kvm_state`, capability flags (`kvm_kernel_irqchip`, `kvm_guest_memfd_supported`, `kvm_immediate_exit`, etc.), memslot limits (`nr_slots_max`, `kvm_max_slot_size`).
- vCPU lifecycle:
- `kvm_init_vcpu`, `kvm_create_vcpu`, `kvm_destroy_vcpu`, parked-vCPU helpers.
- `map_kvm_run`, `map_kvm_dirty_gfns`, `vcpu_unmap_regions`.
- VM lifecycle:
- `kvm_init` (opens `/dev/kvm`, checks API/caps, creates VM, registers listeners).
- `kvm_reset_vmfd` (rebuild path for VM fd change and vCPU rebind).
- `kvm_close`.
- Memory/memslots:
- `kvm_slots_grow`, `kvm_set_phys_mem`, `kvm_set_user_memory_region`.
- `kvm_mem_flags`, dirty bitmap allocation/sync/clear paths.
- Dirty tracking:
- Bitmap mode (`KVM_GET_DIRTY_LOG`, `KVM_CLEAR_DIRTY_LOG`).
- Dirty-ring mode (`kvm_dirty_ring_init`, reap/flush, background reaper thread).
- IRQ/IO:
- Kernel irqchip creation, GSI routing, MSI route add/update, irqfd/resamplefd handling.
- ioeventfd MMIO/PIO setup (`kvm_set_ioeventfd_mmio/pio`).
- Execution loop:
- `kvm_cpu_exec` handles KVM exits (`IO`, `MMIO`, `DIRTY_RING_FULL`, `SYSTEM_EVENT`, `MEMORY_FAULT`, etc.).
- Registration/object model:
- `kvm_accel_class_init`, properties (`kernel-irqchip`, `dirty-ring-size`, `device`, `rapl`).
- Stats:
- `KVM_GET_STATS_FD` plumbing, descriptor caching, schema/result callbacks.

**Dependencies**
- Linux KVM uAPI (`<linux/kvm.h>`, ioctls).
- QEMU memory listeners/address spaces, migration dirty tracking, runstate, threading/BQL/RCU, notifier infra, stats/QAPI.
- Heavy arch hooks (`kvm_arch_*`) for CPU/register/IRQ specifics.

**Integration role**
- Acts as the backend “engine room” behind KVM acceleration.
- Bridges kernel KVM facilities with QEMU subsystems (CPU loop, memory core, devices, migration, debug, stats).

**Risks**
- Concurrency-sensitive sections: memslot locks, BQL assumptions, dirty-ring synchronization, signal paths.
- Error policy is mixed: many hard-fail paths (`abort()`, `exit(1)`), which can turn recoverable host failures into process termination.
- VMFD reset/rebind flow is complex and notifier-heavy; ordering bugs could desync RAM/vCPU/irqchip state.
- Dirty-log clear alignment requirements are strict; mistakes can lose dirty-bit accounting (migration correctness risk).
- Split irqchip + resamplefd userspace emulation is performance-oriented but subtle.

**Study notes**
- Trace control flow from `kvm_init` → memory listener callbacks → `kvm_cpu_exec`.
- Read paired headers/arch backends (`system/kvm_int.h`, target-specific `kvm_arch_*` implementations).
- For migration correctness, focus on dirty-ring vs bitmap transitions and lock expectations.
- For confidential computing, follow `guest_memfd` + `KVM_SET_MEMORY_ATTRIBUTES` + `KVM_EXIT_MEMORY_FAULT` flow.

---

### `sources/virtualization-containers/qemu/accel/kvm/kvm-cpus.h`

**Purpose**
- Public internal header for KVM CPU-side entry points used by accel ops and other KVM code.

**Important symbols/configuration**
- Declares lifecycle and execution APIs: `kvm_init_vcpu`, `kvm_cpu_exec`, `kvm_destroy_vcpu`.
- Declares CPU synchronization hooks: `kvm_cpu_synchronize_post_reset/post_init/pre_loadvm`.
- Declares guest debug/breakpoint APIs.

**Dependencies**
- `CPUState`, `Error`, `vaddr`, breakpoint type constants from broader QEMU headers.

**Integration role**
- Contract layer between KVM backend implementation (`kvm-all.c`) and callers (`kvm-accel-ops.c`, debug/migration code).

**Risks**
- Header is minimal; misuse risk comes from call-order/locking assumptions that are not expressed in prototypes.

**Study notes**
- Cross-reference each declaration in `kvm-all.c` to learn required calling context.

---

### `sources/virtualization-containers/qemu/accel/kvm/meson.build`

**Purpose**
- Build-system wiring for KVM accel sources.

**Important symbols/configuration**
- `kvm_ss` source set includes:
- `kvm-all.c`
- `kvm-accel-ops.c`
- Included only when `CONFIG_KVM` is enabled (`specific_ss.add_all`).

**Dependencies**
- Meson source-set mechanism and global QEMU build configuration.

**Integration role**
- Ensures KVM backend compiles into target binaries only for KVM-enabled builds.

**Risks**
- Omissions/additions here directly affect link-time symbol availability for KVM paths.

**Study notes**
- If adding new KVM C units, this file is the first place to update.

---

### `sources/virtualization-containers/qemu/accel/kvm/trace-events`

**Purpose**
- Declares tracepoints for KVM backend observability.

**Important symbols/configuration**
- Covers ioctl calls, vCPU lifecycle, run exits, dirty ring activity, memslot updates, irq routing, memory conversion/faults.
- Examples: `kvm_run_exit`, `kvm_set_user_memory`, `kvm_dirty_ring_reap`, `kvm_memory_fault`.

**Dependencies**
- QEMU tracing generator (`trace/trace-accel_kvm.h` output) and enabled trace backend.

**Integration role**
- Primary low-overhead introspection surface for debugging performance/correctness issues in KVM paths.

**Risks**
- Format string typos or mismatched argument types can break trace generation/build.
- Trace coverage gaps can make race/perf issues hard to diagnose.

**Study notes**
- Map each tracepoint to call sites in `kvm-all.c` when debugging exit storms or migration dirtiness anomalies.

---

### `sources/virtualization-containers/qemu/accel/kvm/trace.h`

**Purpose**
- Local include shim to pull generated KVM trace header.

**Important symbols/configuration**
- `#include "trace/trace-accel_kvm.h"` only.

**Dependencies**
- Generated tracing header from `trace-events`.

**Integration role**
- Standard pattern letting KVM source files call `trace_*` functions/macros.

**Risks**
- Build/generation ordering issues will surface here first as missing include/symbol errors.

**Study notes**
- No logic; treat as trace system glue.

