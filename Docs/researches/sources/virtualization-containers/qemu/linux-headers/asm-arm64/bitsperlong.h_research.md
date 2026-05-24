# Research: sources/virtualization-containers/qemu/linux-headers/asm-arm64/bitsperlong.h

Source group: `group-036473-498de70520bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/qemu/linux-headers/asm-arm64/bitsperlong.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-arm64/bitsperlong.h)
- Purpose: Defines ARM64 userspace ABI constant `__BITS_PER_LONG` as `64` and then defers generic helpers to `asm-generic/bitsperlong.h`.
- Important symbols/configuration: `__BITS_PER_LONG 64`; include guard `__ASM_BITSPERLONG_H`.
- Dependencies: `asm-generic/bitsperlong.h`.
- Integration role: Baseline type-width contract for other UAPI headers and any code doing word-size dependent bit math.
- Risks: If mixed with non-ARM64 headers, word-size assumptions can silently break structure/layout logic.
- Study notes: Tiny but foundational; treat as architecture identity header.

## [sources/virtualization-containers/qemu/linux-headers/asm-arm64/kvm.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-arm64/kvm.h)
- Purpose: ARM64 KVM userspace ABI surface for VM/VCPU ioctls, register encoding, interrupt controller config, feature flags, and exit semantics.
- Important symbols/configuration: 
- `struct kvm_regs`, `struct kvm_vcpu_init`, `struct kvm_guest_debug_arch`, `struct kvm_vcpu_events`, `struct kvm_pmu_event_filter`, `struct kvm_smccc_filter`, `struct reg_mask_range`.
- Feature bits: `KVM_ARM_VCPU_*` (PSCI, PMU, SVE, PAuth, nested virt), device IRQ bits, hypercall/SMCCC flags.
- Register encoding macros: `KVM_REG_ARM_*`, `ARM64_SYS_REG(...)`, SVE register selectors, firmware pseudo-registers.
- VGIC/ITS device control groups: `KVM_DEV_ARM_VGIC_GRP_*`, control ops, address type constants and size constants.
- PSCI and system-event mappings: `KVM_PSCI_FN_*`, `KVM_SYSTEM_EVENT_*`.
- Dependencies: `linux/psci.h`, `linux/types.h`, `asm/ptrace.h`, `asm/sve_context.h`; also relies on KVM core macro namespace from broader linux UAPI.
- Integration role: Central contract QEMU/KVM userspace uses to configure ARM guests and exchange VM/VCPU state with kernel KVM.
- Risks:
- ABI stability traps: comments note legacy quirks (notably swapped timer register definitions) that must be preserved.
- Bitfield/mask misuse can target wrong register/device subgroup.
- `kvm_arm_copy_mte_tags` carries a userspace pointer (`void *addr`), which is ABI-sensitive across compat paths.
- Empty placeholder structs (`kvm_sregs`, `kvm_fpu`) can mislead assumptions about available state APIs.
- Study notes: Highest-value header in this set; map macros by functional domain (VCPU init, register IDs, VGIC, PMU, SVE, SMCCC) before deep use.

## [sources/virtualization-containers/qemu/linux-headers/asm-arm64/mman.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-arm64/mman.h)
- Purpose: ARM64-specific memory protection and pkey UAPI overrides on top of generic `mman`.
- Important symbols/configuration: `PROT_BTI`, `PROT_MTE`, `PKEY_DISABLE_EXECUTE`, `PKEY_DISABLE_READ`, redefined `PKEY_ACCESS_MASK`.
- Dependencies: `asm-generic/mman.h`.
- Integration role: Enables userspace to request BTI-guarded mappings and MTE-tagged mappings; adjusts pkey permission mask semantics for arm64.
- Risks: Using generic pkey masks without this override can cause incorrect permission handling.
- Study notes: Short header but security-relevant for modern ARM hardening features.

## [sources/virtualization-containers/qemu/linux-headers/asm-arm64/sve_context.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-arm64/sve_context.h)
- Purpose: Shared UAPI constants/macros describing SVE vector-length bounds and register context layout math.
- Important symbols/configuration: `__SVE_VQ_MIN/MAX`, `__SVE_VL_MIN/MAX`, `__SVE_NUM_ZREGS`, `__SVE_NUM_PREGS`, validation/convert macros, offsets/sizes for Z/P/FFR storage.
- Dependencies: `linux/types.h`.
- Integration role: Consumed by other UAPI headers (including ARM64 KVM header here) to compute SVE state layout consistently.
- Risks:
- `__SVE_VQ_MAX` is intentionally very large; static allocation based on max is memory-expensive.
- Invalid VL/VQ assumptions can corrupt serialized register buffers.
- Study notes: Focus on layout macros (`OFFSET/SIZE`) and valid VL checks; these are key for buffer packing/unpacking correctness.

## [sources/virtualization-containers/qemu/linux-headers/asm-arm64/unistd.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-arm64/unistd.h)
- Purpose: Thin indirection header for ARM64 syscall numbers.
- Important symbols/configuration: Only includes `asm/unistd_64.h`.
- Dependencies: `asm/unistd_64.h`.
- Integration role: Stable include target so consumers use one path while actual table lives in `unistd_64.h`.
- Risks: Minimal locally; correctness depends entirely on included table version.
- Study notes: Treat as wrapper/alias layer.

## [sources/virtualization-containers/qemu/linux-headers/asm-arm64/unistd_64.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-arm64/unistd_64.h)
- Purpose: ARM64 syscall number table (`__NR_*`) for Linux userspace ABI.
- Important symbols/configuration: Dense numeric mapping from legacy syscalls through newer ones (e.g., `io_uring`, `openat2`, `landlock`, `mseal`, `listns`).
- Dependencies: None in-file; consumed by syscall wrappers/emulators needing raw NR constants.
- Integration role: Critical for emulation/virtualization layers that marshal syscalls by number rather than libc wrappers.
- Risks:
- ABI drift risk if table lags kernel: missing/new syscall IDs lead to feature gaps or wrong dispatch.
- Sparse numbering (intentional holes) means code must not assume contiguous ranges.
- Study notes: Verify against target kernel ABI when adding syscall support; prefer generated/update workflows over manual edits for long tables.

