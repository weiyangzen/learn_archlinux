# Research: sources/virtualization-containers/qemu/linux-headers/asm-loongarch/bitsperlong.h

Source group: `group-036475-3a549531976e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-headers/asm-loongarch/bitsperlong.h`
- **Purpose**: Thin arch wrapper that delegates bitness constants to generic Linux UAPI via `#include <asm-generic/bitsperlong.h>`.
- **Important symbols/config**: Indirectly provides `__BITS_PER_LONG` and related width-dependent macros.
- **Dependencies**: `asm-generic/bitsperlong.h`.
- **Integration role**: Foundation for arch-conditional headers (notably `unistd.h`) to choose 32-bit vs 64-bit syscall tables.
- **Risks**: If this include chain is broken or mismatched with toolchain/kernel headers, ABI selection can silently drift.
- **Study notes**: Treat as plumbing; actual behavior lives in the generic header.

### `sources/virtualization-containers/qemu/linux-headers/asm-loongarch/kvm.h`
- **Purpose**: LoongArch KVM UAPI definitions for register access, VM/VCPU feature controls, and device-group IDs.
- **Important symbols/config**:
  - Core flags/offsets: `__KVM_HAVE_IRQ_LINE`, `KVM_COALESCED_MMIO_PAGE_OFFSET`, `KVM_DIRTY_LOG_PAGE_OFFSET`, `KVM_GUESTDBG_USE_SW_BP`.
  - Register structs: `struct kvm_regs`, `struct kvm_fpu`, `struct kvm_iocsr_entry`.
  - One-reg namespace families: `KVM_REG_LOONGARCH_{GPR,CSR,KVM,FPSIMD,CPUCFG,LBT,...}` plus helpers `LOONGARCH_REG_64`, `KVM_IOC_CSRID`, `KVM_IOC_CPUCFG`.
  - Feature controls: `KVM_LOONGARCH_VM_FEAT_*` and `KVM_LOONGARCH_VCPU_*`.
  - IRQ/device topology constants: `KVM_NR_IRQCHIPS`, `KVM_IRQCHIP_NUM_PINS`, `KVM_MAX_CORES`, LoongArch device group IDs.
- **Dependencies**: `linux/types.h`; expects generic KVM constants/macros (`KVM_REG_LOONGARCH`, `KVM_REG_SIZE_U64`) from broader KVM headers.
- **Integration role**: Contract between userspace VMM (QEMU) and kernel KVM for LoongArch state migration, capability toggles, and emulated interrupt/controller device control.
- **Risks**:
  - ABI fragility: wrong register ID composition breaks `KVM_{GET,SET}_ONE_REG`.
  - Placeholder empty structs (`kvm_sync_regs`, `kvm_sregs`, debug arch structs) may hide unsupported/arch-specific behavior differences.
  - Feature bit assumptions can diverge across kernel versions.
- **Study notes**: Focus on register ID encoding (`bits[31..16]` set selectors) and VM/VCPU feature control enums; they are the practical interoperability surface.

### `sources/virtualization-containers/qemu/linux-headers/asm-loongarch/kvm_para.h`
- **Purpose**: Paravirtualization discovery/feature definitions for LoongArch KVM via CPUCFG emulation region.
- **Important symbols/config**:
  - CPUCFG region: `CPUCFG_KVM_BASE` (`0x40000000`), `CPUCFG_KVM_SIZE` (`0x100`).
  - Signature entry: `CPUCFG_KVM_SIG`, `KVM_SIGNATURE` (`"KVM\0"`).
  - Feature entry/flags: `CPUCFG_KVM_FEATURE`, `KVM_FEATURE_IPI`, `KVM_FEATURE_STEAL_TIME`, userspace-configurable bits `24-25` (`VIRT_EXTIOI`, `USER_HCALL`).
- **Dependencies**: `linux/types.h`.
- **Integration role**: Guest-side and VMM-side agreement point for detecting KVM and negotiated paravirt features.
- **Risks**:
  - Typo in comment (“hypervirsor”) is harmless but indicates copied maintenance surface.
  - Feature-bit interpretation must stay synchronized between guest kernel and VMM; misalignment causes silent capability mismatch.
- **Study notes**: The key is that this is a CPUID-like interface for LoongArch (`CPUCFG`) rather than x86 CPUID/MSR paths.

### `sources/virtualization-containers/qemu/linux-headers/asm-loongarch/mman.h`
- **Purpose**: LoongArch memory-management UAPI passthrough to generic definitions.
- **Important symbols/config**: No local macros; inherits `mmap`/`mprotect`/`MAP_*`/`PROT_*` related constants from generic header.
- **Dependencies**: `asm-generic/mman.h`.
- **Integration role**: Keeps arch include path stable while reusing generic Linux ABI constants.
- **Risks**: Any future arch-specific divergence would require replacing this thin include; current form assumes generic ABI is sufficient.
- **Study notes**: No arch logic here; inspect generic header for actual values.

### `sources/virtualization-containers/qemu/linux-headers/asm-loongarch/unistd.h`
- **Purpose**: Dispatcher header selecting 32-bit or 64-bit syscall number table based on compile-time word size.
- **Important symbols/config**:
  - Includes `<asm/bitsperlong.h>`.
  - Conditional: `#if __BITS_PER_LONG == 32` → `unistd_32.h`, else `unistd_64.h`.
- **Dependencies**: `asm/bitsperlong.h`, `asm/unistd_32.h`, `asm/unistd_64.h`.
- **Integration role**: Central ABI switch for syscall number macros used by libc shims, low-level runtime code, and emulator compatibility layers.
- **Risks**: Incorrect `__BITS_PER_LONG` resolution yields wrong syscall namespace and hard-to-debug runtime failures.
- **Study notes**: Validate build target bitness before trusting `__NR_*` values.

### `sources/virtualization-containers/qemu/linux-headers/asm-loongarch/unistd_64.h`
- **Purpose**: Defines LoongArch 64-bit syscall number macros (`__NR_*`) for Linux UAPI compatibility.
- **Important symbols/config**:
  - Dense syscall map starting at legacy low numbers (`__NR_io_setup 0`) through modern interfaces (`io_uring`, `openat2`, `landlock`, `futex_waitv`, `mseal`, `listns`, etc.).
  - Includes non-contiguous numbering with reserved gaps, matching kernel ABI allocation practice.
- **Dependencies**: No local includes; consumed via `unistd.h`.
- **Integration role**: Authoritative numeric syscall ABI for 64-bit LoongArch in this header set; used by userspace components that issue raw syscalls or build compatibility tables.
- **Risks**:
  - Staleness risk is high: newer kernels may add syscalls beyond the last defined value (`__NR_listns 470` here).
  - Any mismatch with running kernel/libc headers can break seccomp filters, syscall translation, or feature detection.
- **Study notes**: For compatibility work, compare this table against target kernel release; pay attention to recently added security/fs syscalls and futex split (`futex_wake/wait/requeue`).

