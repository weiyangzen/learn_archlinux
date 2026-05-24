# Research: sources/virtualization-containers/qemu/linux-headers/asm-s390/bitsperlong.h

Source group: `group-036479-3997c4b283b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-headers/asm-s390/bitsperlong.h`
- **Purpose:** Declares s390 word size for UAPI consumers.
- **Important symbols/config:** `__BITS_PER_LONG 64`; include guard `__ASM_S390_BITSPERLONG_H`.
- **Dependencies:** Includes `asm-generic/bitsperlong.h` for generic follow-on definitions/macros.
- **Integration role:** Ensures userspace code (including QEMU/linux-headers consumers) compiles with correct 64-bit assumptions on s390.
- **Risks:** If this diverges from kernel ABI expectations, type-size assumptions in ioctl structs/macros break subtly.
- **Study notes:** Verify all s390 UAPI structs in adjacent headers assume 64-bit `long` consistently.

### `sources/virtualization-containers/qemu/linux-headers/asm-s390/kvm.h`
- **Purpose:** Primary s390-specific KVM UAPI header: VM/vCPU control structs, interrupt formats, memory ops, migration, PV (Protected Virtualization), CPU feature modeling, and sync-reg state exchange.
- **Important symbols/config:**
  - Marker: `__KVM_S390`.
  - Memory ops: `struct kvm_s390_mem_op`, `KVM_S390_MEMOP_*`, `KVM_S390_MEMOP_F_*`.
  - Interrupt model: `KVM_S390_*` interrupt type constants, `KVM_S390_INT_IO(...)`, `struct kvm_s390_irq`.
  - Device/FLIC controls: `KVM_DEV_FLIC_*`, `KVM_S390_MAX_FLOAT_IRQS`, `KVM_S390_FLIC_MAX_BUFFER`.
  - VM attributes: groups `KVM_S390_VM_*` and per-group attribute IDs (mem/TOD/crypto/CPU model/migration/topology).
  - CPU feature/subfunction surfaces: `kvm_s390_vm_cpu_*` structs, `KVM_S390_VM_CPU_FEAT_*`.
  - PV commands/info: `enum pv_cmd_id`, `struct kvm_pv_cmd`, dump/info structs.
  - vCPU register sync: `KVM_SYNC_*`, `KVM_SYNC_S390_VALID_FIELDS`, `struct kvm_sync_regs`, `SDNXC/SDNXL`.
  - Register IDs: `KVM_REG_S390_*`.
- **Dependencies:** Includes `<linux/types.h>`; relies on core KVM UAPI constants/types from other KVM headers.
- **Integration role:** Contract between userspace VMM (QEMU) and kernel KVM on s390 for ioctls, register sync, interrupt injection, migration and PV lifecycle.
- **Risks:**
  - **ABI sensitivity:** many structs include unions, bitfields, and reserved padding; incorrect packing/initialization can cause kernel rejection or silent misbehavior.
  - **Forward-compat:** reserved fields are explicitly for compatibility; nonzero values may break on newer kernels.
  - **Capability-gated behavior:** features (e.g., memop extensions, PV, subfunctions) require capability checks before use.
  - **Large buffer sizing:** FLIC/IRQ state APIs can involve large buffers; mis-sizing risks truncation or E2BIG-style failures.
- **Study notes:** Cross-read with `linux/kvm.h` ioctl numbers/capability IDs to map each struct to exact command path and required feature probing sequence.

### `sources/virtualization-containers/qemu/linux-headers/asm-s390/mman.h`
- **Purpose:** s390 mmap/mprotect UAPI shim.
- **Important symbols/config:** No local macros; full surface delegated to generic header.
- **Dependencies:** Includes `asm-generic/mman.h`.
- **Integration role:** Keeps arch include tree complete while reusing generic memory-management constants.
- **Risks:** Minimal locally; risk is inherited from generic header version skew.
- **Study notes:** If behavior questions arise, inspect `asm-generic/mman.h` rather than this wrapper.

### `sources/virtualization-containers/qemu/linux-headers/asm-s390/unistd.h`
- **Purpose:** Top-level s390 syscall-number include selector.
- **Important symbols/config:** Includes `asm/unistd_64.h`; guarded by `_ASM_S390_UNISTD_H_`.
- **Dependencies:** `asm/unistd_64.h`.
- **Integration role:** Provides canonical `__NR_*` set used in this header bundle’s default s390 path.
- **Risks:** Selection hardwires 64-bit table; mixed 31/32-bit compatibility consumers must include the correct table explicitly.
- **Study notes:** Confirm where build system selects `unistd_32.h` vs `unistd_64.h` for compat paths.

### `sources/virtualization-containers/qemu/linux-headers/asm-s390/unistd_32.h`
- **Purpose:** s390 32-bit syscall number table (`__NR_*`) for userspace/kernel ABI.
- **Important symbols/config:** Dense list from legacy syscalls through newer interfaces (`io_uring`, `landlock`, `futex_waitv`, `mseal`, etc.) including time64 variants (`*_time64`).
- **Dependencies:** Standalone macro table (no includes in snippet).
- **Integration role:** Used by compat/32-bit code paths that need stable syscall numbering on s390.
- **Risks:**
  - **Number correctness is critical:** one off-by-one or stale mapping causes wrong syscall dispatch.
  - **Sparse numbering/gaps:** intentional gaps exist; generators/parsers must not assume contiguous values.
  - **Legacy aliases:** older and newer syscall forms coexist; code must choose the right ABI entry.
- **Study notes:** Compare against upstream kernel `arch/s390/include/uapi/asm/unistd_32.h` when updating to avoid drift.

### `sources/virtualization-containers/qemu/linux-headers/asm-s390/unistd_64.h`
- **Purpose:** s390 64-bit syscall number table (`__NR_*`).
- **Important symbols/config:** 64-bit mappings including modern syscalls (`openat2`, `pidfd_*`, `mount_setattr`, `futex_waitv`, `mseal`, `listns`).
- **Dependencies:** Standalone macro table.
- **Integration role:** Default syscall-number source for s390 in this repo (via `unistd.h`).
- **Risks:**
  - **ABI drift risk:** kernel additions (e.g., newly assigned syscall IDs) require synchronized header refresh.
  - **32/64 divergence:** values and availability can differ from 32-bit table; code sharing must branch correctly.
- **Study notes:** Track newest tail entries (here up to `__NR_listns 470`) during kernel header syncs; these are common drift points.

