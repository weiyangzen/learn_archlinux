# Research: sources/virtualization-containers/qemu/target/riscv/kvm/kvm_riscv.h

Source group: `group-036760-0ba7f98fff9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/riscv/kvm/kvm-cpu.c`

**Purpose**
Implements most RISC-V KVM backend glue in QEMU: CPU feature discovery, register sync, VM/VCPU lifecycle hooks, SBI/CSR exit handling, IRQ/AIA integration, and debug breakpoint plumbing.

**Important symbols and configuration**
- `KVMCPUConfig` and arrays:
  - `kvm_misa_ext_cfgs`: base MISA bits (`A/C/D/F/H/I/M/V`) exposed as user properties.
  - `kvm_multi_ext_cfgs`: many named ISA extensions (`z*`, `sv*`, `sm*`, etc.) with host support tracking.
  - `kvm_csr_cfgs`: CSR sync map (`sstatus`, `sie`, `stvec`, `satp`, etc.).
- Register-ID builders/macros:
  - `KVM_RISCV_REG_ID_*`, `RISCV_CORE_REG`, `RISCV_CSR_REG`, `RISCV_VECTOR_CSR_REG`, timer/fp helpers.
- Scratch-vCPU probing path:
  - `kvm_riscv_create_scratch_vcpu()` + `KVM_GET_REG_LIST`/`KVM_GET_ONE_REG` to discover host-supported regs/features.
  - Legacy fallback when `KVM_GET_REG_LIST` unsupported.
- Runtime sync paths:
  - `kvm_arch_get_registers()` / `kvm_arch_put_registers()` call core/csr/fp/vector sync helpers.
  - Timer state lazy-cached via `env->kvm_timer_dirty`.
- Exit handling:
  - `kvm_arch_handle_exit()` handles `KVM_EXIT_RISCV_SBI`, `KVM_EXIT_RISCV_CSR`, `KVM_EXIT_DEBUG`.
  - SBI DBCN console ops bridge guest buffers to QEMU chardev.
- AIA integration:
  - `kvm_riscv_aia_create()` configures in-kernel RISC-V AIA device (mode, IRQ sources, IMSIC/APLIC addresses, routing).
- CPU accel/type integration:
  - `kvm_cpu_instance_init`, `kvm_cpu_realize`, `riscv_kvm_cpu_finalize_features`, type registrations for KVM CPU accel + `TYPE_RISCV_CPU_HOST`.

**Dependencies**
- Linux KVM ioctls (`<linux/kvm.h>`, `/dev/kvm`, `KVM_GET_ONE_REG`, `KVM_GET_REG_LIST`, device control APIs).
- QEMU core/KVM subsystems (`system/kvm*.h`, runstate/migration/chardev/address space, RISC-V CPU/env/types).
- SBI constants (`sbi_ecall_interface.h`) and RISC-V interrupt/AIA definitions.

**Integration role**
This file is the architecture-specific implementation that plugs into generic QEMU KVM flow: feature/property initialization before realize, register transfers around run/migration/reset, and handling RISC-V-specific KVM exits and interrupt-controller setup.

**Risks / sharp edges**
- Many fatal paths (`abort()`, `exit(EXIT_FAILURE)`) on host/KVM mismatch can terminate QEMU instead of degrading gracefully.
- Heavy reliance on global/static config state (`kvm_*_cfgs`, `kvm_v_vlenb`, `kvm_sbi_dbcn`, `aia_mode`) may be brittle in multi-machine or reinit scenarios.
- DBCN console handlers assume `serial_hd(0)->fe` availability; missing/invalid chardev could fail hard.
- Timer migration check reports frequency mismatch but doesn’t show recovery path.
- One user-facing error string appears inconsistent (`"does not support disabling extension"` in enable-path check), which may confuse operators.

**Study notes**
- Follow call chain from `riscv_cpu_realize()` into KVM accel hooks to understand when properties become immutable.
- Compare with ARM KVM scratch-vCPU probing for intended patterns and error policy.
- Cross-check how `riscv_cpu_option_set()` and extension property registration interact with CLI CPU options.
- Validate AIA behavior with split irqchip vs non-split modes and multi-socket IMSIC layout logic.

---

### `sources/virtualization-containers/qemu/target/riscv/kvm/kvm_riscv.h`

**Purpose**
Public RISC-V KVM interface header for other QEMU RISC-V/KVM components.

**Important symbols**
Function declarations for:
- VCPU reset/IRQ/timer freq: `kvm_riscv_reset_vcpu`, `kvm_riscv_set_irq`, `kvm_riscv_get_timebase_frequency`.
- AIA setup and APLIC IRQ callback: `kvm_riscv_aia_create`, `riscv_kvm_aplic_request`.
- MP state sync and feature finalization: `kvm_riscv_sync_mpstate_to_kvm`, `riscv_kvm_cpu_finalize_features`.

**Dependencies**
- Includes `target/riscv/cpu-qom.h`; relies on `RISCVCPU`, `MachineState`, `Error`.

**Integration role**
Defines the API boundary between `kvm-cpu.c` and other RISC-V machine/interrupt/CPU code.

**Risks**
- Thin header; main risk is API drift if implementations/signatures diverge without compile-time users updated.

**Study notes**
- Track each declaration’s callsites to map machine init order and CPU lifecycle dependencies.

---

### `sources/virtualization-containers/qemu/target/riscv/kvm/meson.build`

**Purpose**
Build-system hook to include RISC-V KVM source when KVM is enabled.

**Important configuration**
- `riscv_ss.add(when: 'CONFIG_KVM', if_true: files('kvm-cpu.c'))`

**Dependencies**
- Meson variable `riscv_ss` and global `CONFIG_KVM` option.

**Integration role**
Controls compilation linkage of the RISC-V KVM backend into QEMU targets.

**Risks**
- If future RISC-V KVM code splits into additional files, this single-file list must be kept in sync.

**Study notes**
- Check sibling `meson.build` files for consistent conditional wiring of non-KVM RISC-V accel code.

