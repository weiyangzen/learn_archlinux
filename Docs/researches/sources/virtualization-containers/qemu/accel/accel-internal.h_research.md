# Research: sources/virtualization-containers/qemu/accel/accel-internal.h

Source group: `group-036058-0af9a070232f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/accel/Kconfig`
- **Purpose:** Declares accelerator feature toggles (`WHPX`, `NVMM`, `HVF`, `TCG`, `KVM`, `MSHV`, `NITRO`, `XEN`) for build/config selection.
- **Important config:** `XEN` additionally `select`s `FSDEV_9P` (if `VIRTFS`), `PCI_EXPRESS_GENERIC_BRIDGE`, and `XEN_BUS`, encoding transitive requirements.
- **Dependencies:** Kconfig symbol graph; downstream C compilation and Meson feature gating depend on these booleans.
- **Integration role:** Central capability map for accel backends; enables conditional compilation and module availability.
- **Risks/study notes:** Hidden dependency fan-out for `XEN` can pull in subsystems unexpectedly; verify symbol interactions with Meson and per-backend `CONFIG_*_IS_POSSIBLE` guards.

### `sources/virtualization-containers/qemu/accel/accel-blocker.c`
- **Purpose:** Provides synchronization to temporarily inhibit accelerator ioctls and wait for in-flight ioctls to drain.
- **Important symbols:** `accel_in_ioctl_lock` (`QemuLockCnt`), `accel_in_ioctl_event` (`QemuEvent`), `accel_ioctl_*`, `accel_cpu_ioctl_*`, `accel_ioctl_inhibit_begin/end`.
- **Dependencies:** BQL state (`bql_locked()`), `CPU_FOREACH`, per-CPU `cpu->in_ioctl_lock`, `qemu_cpu_kick`, QEMU lock/event primitives.
- **Integration role:** Used by accel subsystems (notably KVM-like paths) to create a safe quiescent point before operations that must not race with ioctls.
- **Risks/study notes:** Correctness relies on all ioctl paths calling begin/end helpers; missing instrumentation can break inhibition guarantees. The wait loop handles missed wakeups, but hangs are possible if a thread never decrements lock counts.

### `sources/virtualization-containers/qemu/accel/accel-common.c`
- **Purpose:** Shared accelerator framework logic for system and user modes (lookup, interface init, CPU realize/unrealize flow, type registration).
- **Important symbols:** `accel_find`, `current_accel_name`, `accel_init_interfaces`, `accel_cpu_instance_init`, `accel_cpu_common_realize`, `accel_supported_gdbstub_sstep_flags`, `TYPE_ACCEL`.
- **Dependencies:** QOM class lookup (`module_object_class_by_name`, `object_class_by_name`), target CPU type resolution (`target_cpu_type()`), accel ops/cpu interfaces.
- **Integration role:** Binds generic `AccelClass` with accel-CPU and target hooks; orchestrates realize sequence across target-specific and generic layers.
- **Risks/study notes:** Realize ordering is significant (target hook before generic hooks); changing order can regress backend init assumptions. `current_accel()` must be valid before many call sites.

### `sources/virtualization-containers/qemu/accel/accel-internal.h`
- **Purpose:** Internal header exposing `accel_init_ops_interfaces(AccelClass *ac)` to accel internals.
- **Important symbols:** Single internal API declaration.
- **Dependencies:** `qemu/accel.h`.
- **Integration role:** Lets `accel-common.c` call mode-specific implementation (`accel-system.c` vs `accel-user.c`).
- **Risks/study notes:** Header guard trailer comment says `ACCEL_SYSTEM_H` while macro is `ACCEL_INTERNAL_H` (comment typo only, but can confuse readers).

### `sources/virtualization-containers/qemu/accel/accel-irq.c`
- **Purpose:** Unified irqchip wrapper for accelerator-specific MSI/irqfd route operations.
- **Important symbols:** `accel_irqchip_add_msi_route`, `accel_irqchip_update_msi_route`, `accel_irqchip_commit_*`, `accel_irqchip_release_virq`, `accel_irqchip_*_irqfd_notifier_gsi`.
- **Dependencies:** KVM (`system/kvm.h`, `kvm_enabled()`, `kvm_state`) and optional MSHV (`CONFIG_MSHV_IS_POSSIBLE`, `mshv_msi_via_irqfd_enabled()`).
- **Integration role:** Dispatch layer: prefer MSHV irqfd path when enabled; otherwise use KVM; otherwise return `-ENOSYS` for unsupported operations.
- **Risks/study notes:** Dual-dispatch behavior must remain consistent across all wrappers; mixed enable states can produce subtle backend divergence. Error propagation is mostly passthrough.

### `sources/virtualization-containers/qemu/accel/accel-qmp.c`
- **Purpose:** Implements QMP command `x-accel-stats` for human-readable accelerator and per-vCPU stats.
- **Important symbols:** `qmp_x_accel_stats`, `acc->get_stats`, `acc->ops->get_vcpu_stats`, `human_readable_text_from_str`.
- **Dependencies:** QAPI accelerator command schema, current accel object, CPU iteration.
- **Integration role:** Monitoring/debug interface surfaced to QMP/HMP (`accel-system.c` registers HMP info).
- **Risks/study notes:** Assumes `acc->ops` is initialized (true in system path after `accel_init_ops_interfaces`); if called too early or in unexpected mode, null deref risk exists.

### `sources/virtualization-containers/qemu/accel/accel-system.c`
- **Purpose:** System-emulation-specific accelerator lifecycle and ops-class wiring.
- **Important symbols:** `accel_init_machine`, `current_accel`, `accel_setup_post`, `accel_pre_resume`, `accel_init_ops_interfaces`, `TYPE_ACCEL_OPS`.
- **Dependencies:** Machine state (`current_machine`), compat properties, monitor registration, CPU subsystem (`cpus_register_accel`), dynamic class loading (`module_object_class_by_name`).
- **Integration role:** Core bootstrap path: attaches accel to machine, enforces allowed flag, loads accel ops class, initializes ops, registers CPU threading model, exposes `info accel`.
- **Risks/study notes:** `accel_init_ops_interfaces` hard-exits on missing ops module (`exit(1)`), so module naming/registration must be exact. `accel_init_machine` failure cleanup is explicit; verify refcount behavior when extending.

### `sources/virtualization-containers/qemu/accel/accel-target.c`
- **Purpose:** Registers abstract `TYPE_ACCEL_CPU` QOM type for accel-specific CPU class extensions.
- **Important symbols:** `accel_cpu_type`, `register_accel_types`, `type_init`.
- **Dependencies:** `accel/accel-cpu-target.h`, QOM type system.
- **Integration role:** Foundational type registration used by target/backend-specific `AccelCPUClass` implementations.
- **Risks/study notes:** Minimal file; correctness mostly depends on downstream subclasses and naming conventions used in `accel-common.c`.

### `sources/virtualization-containers/qemu/accel/accel-user.c`
- **Purpose:** User-mode accelerator glue; provides trivial ops init and lazy singleton `current_accel()` (TCG).
- **Important symbols:** `accel_init_ops_interfaces` (no-op), `current_accel` static cache, `accel_find("tcg")`.
- **Dependencies:** QOM object creation, TCG class availability.
- **Integration role:** Distinct from system mode: no accel ops interface registration, always resolves to TCG in user emulation.
- **Risks/study notes:** Singleton initialization is unsynchronized (likely acceptable during early init); relies on TCG class presence (`g_assert(ac != NULL)` fatal if absent).

### `sources/virtualization-containers/qemu/accel/dummy-cpus.c`
- **Purpose:** Implements dummy vCPU thread loop (used by qtest/system test contexts).
- **Important symbols:** `dummy_cpu_thread_fn`, `dummy_start_vcpu_thread`, `cpu_thread_signal_created`, `qemu_process_cpu_events`, platform-specific wait (`sigwait` vs semaphore).
- **Dependencies:** BQL, RCU thread registration, guest random seeding, CPU event/signaling infrastructure.
- **Integration role:** Provides a lightweight CPU-thread backend where full hardware accel thread model is unnecessary.
- **Risks/study notes:** Signal/semaphore wake paths are platform-divergent; ensure wakeup sources align with notifier behavior. Loop exits on `cpu->unplug`, so teardown ordering matters.

### `sources/virtualization-containers/qemu/accel/dummy-cpus.h`
- **Purpose:** Public declaration for dummy vCPU thread starter.
- **Important symbols:** `dummy_start_vcpu_thread(CPUState *cpu)`.
- **Dependencies:** Implicit `CPUState` type from including translation units.
- **Integration role:** Small interface boundary consumed by qtest/system CPU setup code.
- **Risks/study notes:** Header is intentionally minimal; include-order assumptions for `CPUState` should be validated where used.

### `sources/virtualization-containers/qemu/accel/meson.build`
- **Purpose:** Build composition for accel sources by scope (`common_ss`, `specific_ss`, `system_ss`, `user_ss`) and backend subdirs.
- **Important config:** Always builds `accel-common.c` + `accel-target.c`; system-only includes blocker/QMP/IRQ/system files; user-only includes `accel-user.c`; `dummy-cpus.c` added to `system_ss`.
- **Dependencies:** `have_system` gate controls backend subdirectories (`hvf`, `whpx`, `kvm`, `xen`, `mshv`, `nitro`, etc.).
- **Integration role:** Connects configuration to compilation units and backend module availability.
- **Risks/study notes:** Scope placement is critical; moving files between `system_ss`/`user_ss` can break symbol availability or introduce mode-specific link errors.

