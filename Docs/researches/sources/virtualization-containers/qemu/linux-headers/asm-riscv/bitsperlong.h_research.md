# Research: sources/virtualization-containers/qemu/linux-headers/asm-riscv/bitsperlong.h

Source group: `group-036478-4d514e322c71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-headers/asm-riscv/bitsperlong.h`
- **Purpose:** Defines RISC-V userspace-visible word size macro `__BITS_PER_LONG` from compiler pointer size, then pulls generic helpers.
- **Important symbols/config:** `__BITS_PER_LONG (__SIZEOF_POINTER__ * 8)`.
- **Dependencies:** Includes `asm-generic/bitsperlong.h`.
- **Integration role:** Foundational size constant used by other headers (notably register bitset packing in `kvm.h` and ABI selection in `unistd.h`).
- **Risks:** Any toolchain oddity around `__SIZEOF_POINTER__` would cascade into ABI/layout math.
- **Study notes:** This file is intentionally minimal; behavior is mostly delegated to generic header + compiler predefined macro.

### `sources/virtualization-containers/qemu/linux-headers/asm-riscv/kvm.h`
- **Purpose:** RISC-V KVM UAPI surface: register/state structs, extension IDs, register-encoding macros, and AIA device-control constants.
- **Important symbols/config:**  
  `struct kvm_riscv_config/core/csr/aia_csr/smstateen_csr/timer/sbi_*`;  
  `enum KVM_RISCV_ISA_EXT_ID` and `enum KVM_RISCV_SBI_EXT_ID`;  
  register type/subtype masks/shifts and `KVM_REG_RISCV_*_REG(...)` macros;  
  AIA constants `KVM_DEV_RISCV_AIA_*`; timer states; `KVM_EXIT_FAIL_ENTRY_NO_VSFILE`.
- **Dependencies:** `linux/types.h`, `asm/bitsperlong.h`, `asm/ptrace.h` (for `user_regs_struct` and FP/vector state types), plus `offsetof`.
- **Integration role:** Contract between userspace VMM (QEMU) and kernel KVM ioctls (`GET/SET_ONE_REG`, device attrs, irqchip model).
- **Risks:**  
  ABI fragility: struct layout/offset macros must remain stable.  
  Enum contiguity is explicitly required for internal mapping logic.  
  Bitset macros depend on correct `__BITS_PER_LONG` across 32/64-bit builds.  
  AIA attr packing macros require correct VCPU/iselect bounds.
- **Study notes:** Empty legacy structs (`kvm_regs`, `kvm_fpu`, etc.) indicate RISC-V primarily uses `ONE_REG` style extensible register access.

### `sources/virtualization-containers/qemu/linux-headers/asm-riscv/mman.h`
- **Purpose:** RISC-V `mman` UAPI passthrough.
- **Important symbols/config:** None local; everything comes from generic header.
- **Dependencies:** `asm-generic/mman.h`.
- **Integration role:** Keeps arch include path stable while reusing generic memory-mapping constants/flags.
- **Risks:** Arch-specific deviations would need explicit override; none present here.
- **Study notes:** Thin wrapper pattern, common in exported Linux UAPI headers.

### `sources/virtualization-containers/qemu/linux-headers/asm-riscv/ptrace.h`
- **Purpose:** RISC-V ptrace/signal/core-dump ABI types for register and extension state exchange.
- **Important symbols/config:**  
  `struct user_regs_struct` (GPR + `pc` ABI layout);  
  FP state structs `__riscv_f_ext_state`, `__riscv_d_ext_state`, `__riscv_q_ext_state`;  
  vector state structs `__riscv_v_ext_state`, `__riscv_v_regset_state`;  
  `RISCV_MAX_VLENB (8192)`; ptrace FDPIC constants.
- **Dependencies:** `linux/types.h`; consumed by `kvm.h`.
- **Integration role:** Shared ABI types for ptrace and KVM register encoding macros (`KVM_REG_RISCV_FP_*`, vector macros).
- **Risks:**  
  Layout/alignment attributes are ABI-critical (`aligned(16)`, reserved fields).  
  Flexible array `vreg[]` and pointer field `datap` need careful userspace/kernel agreement.
- **Study notes:** Comments explicitly state `user_regs_struct` must prefix kernel `pt_regs`, showing strict compatibility constraints.

### `sources/virtualization-containers/qemu/linux-headers/asm-riscv/unistd.h`
- **Purpose:** Dispatch header selecting 32-bit vs 64-bit syscall number table.
- **Important symbols/config:** Preprocessor branch on `__BITS_PER_LONG`.
- **Dependencies:** `asm/bitsperlong.h`, then either `asm/unistd_64.h` or `asm/unistd_32.h`.
- **Integration role:** Single include point for RISC-V syscall constants in userspace-facing builds.
- **Risks:** Wrong word-size detection would include wrong syscall ABI table.
- **Study notes:** Directly coupled to `bitsperlong.h`; no syscall numbers defined locally.

### `sources/virtualization-containers/qemu/linux-headers/asm-riscv/unistd_32.h`
- **Purpose:** Defines RV32 syscall numbers (`__NR_*`) for Linux UAPI.
- **Important symbols/config:** Large macro table from `__NR_io_setup` through newer additions like `__NR_listns 470`; includes time64 syscall namespace (`*_time64`).
- **Dependencies:** None in-file; selected by `unistd.h`.
- **Integration role:** Source of constants for seccomp filters, syscall dispatch wrappers, tracing/emulation paths in 32-bit contexts.
- **Risks:**  
  Numeric drift vs kernel UAPI breaks compatibility.  
  RV32-specific naming/number differences (`fcntl64`, `mmap2`, explicit time64 calls) can cause cross-arch bugs if mixed with RV64 assumptions.
- **Study notes:** Sparse numbering and gaps are normal; missing numbers are reserved/unused, not necessarily errors.

### `sources/virtualization-containers/qemu/linux-headers/asm-riscv/unistd_64.h`
- **Purpose:** Defines RV64 syscall numbers (`__NR_*`) for Linux UAPI.
- **Important symbols/config:** Macro table covering legacy + modern syscalls up to `__NR_listns 470`.
- **Dependencies:** None in-file; selected by `unistd.h`.
- **Integration role:** Canonical syscall number map for 64-bit RISC-V userspace integration.
- **Risks:**  
  Must stay synchronized with kernel-exported UAPI.  
  Subtle RV64/RV32 name differences (`fcntl` vs `fcntl64`, `mmap` vs `mmap2`, non-time64 split behavior) are common portability hazards.
- **Study notes:** Many numbers align with generic RISC-V Linux syscall ABI sequence; verification should always be against the exact kernel header revision vendored here.

