# Research: sources/virtualization-containers/qemu/linux-headers/asm-powerpc/bitsperlong.h

Source group: `group-036477-9846b46229c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-headers/asm-powerpc/bitsperlong.h`
- **Purpose:** Defines `__BITS_PER_LONG` for PowerPC userspace ABI headers (`64` on `__powerpc64__`, else `32`), then defers to generic logic via `asm-generic/bitsperlong.h`.
- **Important symbols/config:** `__BITS_PER_LONG`, compile-time gate `__powerpc64__`.
- **Dependencies:** `asm-generic/bitsperlong.h`.
- **Integration role:** Fundamental width selection used by downstream Linux UAPI macros/types that depend on native long size.
- **Risks:** Wrong target macro during cross-compilation will silently select wrong ABI width; this can cascade into struct/layout mismatches.
- **Study notes:** Treat as ABI root config; verify toolchain defines `__powerpc64__` correctly for each target triple.

## `sources/virtualization-containers/qemu/linux-headers/asm-powerpc/kvm.h`
- **Purpose:** PowerPC-specific KVM UAPI contract for userspace (QEMU/KVM tooling): register state structs, feature bits, ioctl payload structs, and One-Reg ID namespace.
- **Important symbols/config:**
  - Feature advert macros: `__KVM_HAVE_SPAPR_TCE`, `__KVM_HAVE_PPC_SMT`, `__KVM_HAVE_IRQCHIP`, `__KVM_HAVE_IRQ_LINE`.
  - Core state: `struct kvm_regs`, `struct kvm_sregs`, `struct kvm_fpu`.
  - Feature masks: `KVM_SREGS_E_*`, `KVM_SREGS_E_UPDATE_*` (validity + selective restore behavior).
  - Debug API: `KVMPPC_DEBUG_*`, `kvm_guest_debug_arch`, `kvm_debug_exit_arch`.
  - CPU/MMU/interrupt domains: CPU IDs (`KVM_CPU_*`), HTAB/MMUv3/RMMU structs, XICS/XIVE device groups.
  - Large One-Reg map: `KVM_REG_PPC_*` (including POWER8/9/10 and TM checkpointed state).
- **Dependencies:** `<linux/types.h>` plus base KVM macros/types (e.g. `KVM_REG_PPC`, `KVM_REG_SIZE_U*`) expected from `<linux/kvm.h>`.
- **Integration role:** Central ABI bridge between userspace VMM and kernel KVM on PPC; QEMU relies on exact constants/layouts for `ioctl` behavior and migration/state restore.
- **Risks:**
  - ABI fragility: reserved/pad/read-only semantics must be honored (`kvm_sregs` comments are strict).
  - 32/64-bit width pitfalls (`iac/dac` lower-32 exposure in legacy path; use One-Reg for full width).
  - Feature-gated fields can be unintentionally clobbered if `features`/`update_special` handling is wrong.
  - Deprecated interface present (`KVM_SREGS_EXP`), potential misuse in new code.
- **Study notes:** Best read in slices: (1) vCPU core state, (2) MMU/TLB/HTAB flows, (3) interrupt controller APIs, (4) One-Reg numbering conventions and size tags.

## `sources/virtualization-containers/qemu/linux-headers/asm-powerpc/mman.h`
- **Purpose:** PowerPC-specific memory-management UAPI flags layered on generic `mman` definitions.
- **Important symbols/config:** `PROT_SAO`, `MAP_*` flags (`MAP_LOCKED`, `MAP_GROWSDOWN`, etc.), `MCL_*` (`MCL_ONFAULT`), and PowerPC override of protection-key mask with `PKEY_DISABLE_EXECUTE`.
- **Dependencies:** `asm-generic/mman-common.h`.
- **Integration role:** Supplies arch-specific constants consumed by libc/syscall wrappers and any userspace issuing `mmap/mlock/pkey_mprotect` directly.
- **Risks:** Misinterpreting pkey mask override can cause incorrect permission calculations; constant reuse aliases (`MAP_RENAME == MAP_ANONYMOUS`) can confuse portability assumptions.
- **Study notes:** Compare with generic and other arch headers when auditing cross-arch mmap/pkey logic.

## `sources/virtualization-containers/qemu/linux-headers/asm-powerpc/unistd.h`
- **Purpose:** Dispatcher header selecting syscall number table by ABI width.
- **Important symbols/config:** `#ifndef __powerpc64__` selects `unistd_32.h`; otherwise `unistd_64.h`.
- **Dependencies:** `asm/unistd_32.h`, `asm/unistd_64.h`.
- **Integration role:** Single include point for PowerPC syscall NR constants in architecture-aware userspace builds.
- **Risks:** Incorrect `__powerpc64__` definition yields wrong syscall table and runtime breakage.
- **Study notes:** This file is thin but critical; correctness depends entirely on build target macros.

## `sources/virtualization-containers/qemu/linux-headers/asm-powerpc/unistd_32.h`
- **Purpose:** PowerPC 32-bit syscall number map (`__NR_*`) through modern additions (up to `__NR_listns 470`).
- **Important symbols/config:** Dense legacy-to-modern syscall sequence, including time64 transition syscalls (`*_time64`), io_uring, landlock, xattr-at variants.
- **Dependencies:** None in-file; consumed by arch syscall interfaces.
- **Integration role:** Canonical NR table for 32-bit PPC ABI; used by low-level syscall stubs, seccomp filters, emulation layers, and compatibility code.
- **Risks:**
  - Snapshot drift vs newer kernels can cause missing/new syscall mismatches.
  - Sparse numbering and ABI quirks (gaps, legacy names like `fstatat64`) make manual assumptions error-prone.
  - Mixing with 64-bit table constants is a common bug source.
- **Study notes:** For tooling, generate syscall maps from this header rather than hardcoding ranges; pay special attention to time64 and futex-family entries.

## `sources/virtualization-containers/qemu/linux-headers/asm-powerpc/unistd_64.h`
- **Purpose:** PowerPC 64-bit syscall number map (`__NR_*`) aligned to PPC64 ABI.
- **Important symbols/config:** Similar core numbering lineage, with 64-bit-specific naming/availability differences (e.g., `__NR_newfstatat`, `__NR_semtimedop`, no separate `*_time64` block as in 32-bit table).
- **Dependencies:** None in-file; selected via `asm-powerpc/unistd.h`.
- **Integration role:** ABI source of truth for PPC64 syscall invocation and filtering in userspace components.
- **Risks:**
  - Assuming parity with 32-bit list causes wrong seccomp/emulation behavior.
  - Kernel/header version skew can break newest syscall handling.
  - Near-identical early numbering can hide late-table divergences during review.
- **Study notes:** Diff against `unistd_32.h` when implementing dual-ABI logic; don’t infer availability from name similarity alone.

