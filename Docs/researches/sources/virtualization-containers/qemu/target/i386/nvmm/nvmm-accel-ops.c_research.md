# Research: sources/virtualization-containers/qemu/target/i386/nvmm/nvmm-accel-ops.c

Source group: `group-036716-c6310513b91b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/i386/nvmm/meson.build`
- **Purpose:** Wires NVMM accelerator sources into the i386 system build when `CONFIG_NVMM` is enabled.
- **Important symbols/configuration:** `i386_system_ss.add(when: 'CONFIG_NVMM', if_true: files(...))` adds `nvmm-all.c` and `nvmm-accel-ops.c`; second `add` includes `nvmm` object/dep (defined elsewhere).
- **Dependencies:** Meson target set `i386_system_ss`; build-time config flag `CONFIG_NVMM`.
- **Integration role:** Build gate for all runtime NVMM logic in this directory.
- **Risks:** If `nvmm` dep/object is misdefined upstream, link failures occur only under `CONFIG_NVMM`.
- **Study notes:** Confirm where `nvmm` is declared in the global Meson tree and how `CONFIG_NVMM` is detected per host OS.

## `sources/virtualization-containers/qemu/target/i386/nvmm/nvmm-accel-ops.c`
- **Purpose:** Implements QEMU `AccelOps` glue for NVMM vCPU threading, kick/interrupt behavior, and accelerator ops type registration.
- **Important symbols/configuration:**  
  - `qemu_nvmm_cpu_thread_fn`: per-vCPU thread main loop (`nvmm_init_vcpu` -> run loop -> `nvmm_destroy_vcpu`).  
  - `nvmm_start_vcpu_thread`, `nvmm_kick_vcpu_thread`.  
  - `nvmm_accel_ops_class_init`: assigns `create_vcpu_thread`, `kick_vcpu_thread`, interrupt handler, and synchronize hooks.
  - `type_init(nvmm_accel_ops_register_types)`.
- **Dependencies:** QEMU CPU threading (`system/cpus.h`), BQL/RCU, guest random seeding, `nvmm-accel-ops.h` sync/init/exec APIs, `system/nvmm.h`.
- **Integration role:** Entry point that connects generic accelerator framework to NVMM-specific execution and state sync functions (implemented in `nvmm-all.c`).
- **Risks:** Thread exits on init failure via `exit(1)` (hard process termination); shared-state correctness depends on BQL + atomic exit request semantics.
- **Study notes:** Follow call chain from `AccelOpsClass` hooks into `nvmm_vcpu_exec` and verify kick/stop behavior under heavy interrupt/unplug events.

## `sources/virtualization-containers/qemu/target/i386/nvmm/nvmm-accel-ops.h`
- **Purpose:** Public interface between NVMM ops glue and NVMM core implementation.
- **Important symbols/configuration:** Declares vCPU lifecycle (`nvmm_init_vcpu`, `nvmm_vcpu_exec`, `nvmm_destroy_vcpu`) and state sync hooks (`nvmm_cpu_synchronize_*`).
- **Dependencies:** `CPUState` from `system/cpus.h`.
- **Integration role:** Contract used by `nvmm-accel-ops.c` while implementations live in `nvmm-all.c`.
- **Risks:** Header exposes no error-domain detail beyond integer returns; callers must interpret negatives consistently.
- **Study notes:** Keep this header aligned with implementations; mismatches will silently break accelerator wiring.

## `sources/virtualization-containers/qemu/target/i386/nvmm/nvmm-all.c`
- **Purpose:** Full NVMM accelerator backend for x86 in QEMU: CPU state sync, vCPU run loop/exit handling, event injection, memory mapping, machine init, and type registration.
- **Important symbols/configuration:**  
  - Core structs: `AccelCPUState` (per-vCPU NVMM state + interrupt window tracking), `qemu_machine` (global capability + machine handle).  
  - Register sync: `nvmm_set_registers`, `nvmm_get_registers`, segment converters, CR/MSR/FPU transfer.  
  - Run control: `nvmm_vcpu_pre_run`, `nvmm_vcpu_post_run`, `nvmm_vcpu_loop`, `nvmm_vcpu_exec`.  
  - Exit handlers: memory/IO assists, RDMSR/WRMSR emulation, HALT, MONITOR/MWAIT -> `#UD`.  
  - Lifecycle: `nvmm_init_vcpu`, `nvmm_destroy_vcpu`, migration blocker setup.  
  - Memory integration: `MemoryListener` region add/del/log sync; RAM block notifier; GPA/HVA mapping helpers.  
  - Init/type wiring: `nvmm_accel_init`, `nvmm_accel_class_init`, `nvmm_type_init`.
- **Dependencies:** Heavy coupling to QEMU x86 internals (APIC, interrupt bits, runstate, memory API, migration blockers), NVMM userspace API (`<nvmm.h>`), host signal handling (`SIG_IPI`), and target feature macros (`TARGET_X86_64`, `NVMM_USER_VERSION`).
- **Integration role:** Main NVMM backend implementation behind `-accel nvmm`, bridging QEMU CPU/memory/event models to NVMM kernel/user interfaces.
- **Risks:**  
  - Unknown MSRs are mostly logged/ignored; guest behavior may diverge for workloads needing broader MSR fidelity.  
  - Global/async pieces (`current_cpu`, signal-driven stop) are concurrency-sensitive.  
  - Several NVMM API failures only log and continue, risking partial state divergence.  
  - Migration explicitly blocked (`"NVMM: Migration not supported"`).  
  - SMI is dropped intentionally; guests expecting SMI semantics may misbehave.
- **Study notes:**  
  - Best reading order: `nvmm_accel_init` -> `nvmm_init_vcpu` -> `nvmm_vcpu_exec`/`nvmm_vcpu_loop` -> exit handlers -> sync hooks -> memory listener.  
  - Cross-check with QEMU’s KVM/HVF backends for feature parity gaps (especially MSRs, interrupt windows, and stop/kick race handling).

