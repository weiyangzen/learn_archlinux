# Research: sources/virtualization-containers/qemu/linux-headers/asm-mips/bitsperlong.h

Source group: `group-036476-117cd5f10581`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-headers/asm-mips/bitsperlong.h`
- **Purpose:** Defines MIPS word-size constant for userspace-visible kernel headers.
- **Important symbols/configuration:** `__BITS_PER_LONG` is set to `_MIPS_SZLONG`, then normalized via `asm-generic/bitsperlong.h`.
- **Dependencies:** Relies on `_MIPS_SZLONG` being defined by surrounding MIPS ABI/compiler header context; includes `<asm-generic/bitsperlong.h>`.
- **Integration role:** Foundation header used by type/layout-sensitive APIs that depend on 32-bit vs 64-bit `long`.
- **Risks:** If `_MIPS_SZLONG` context is wrong, structure sizes and ioctl/syscall ABI packing can silently break.
- **Study notes:** This file is intentionally tiny; real behavior is split between MIPS ABI macros and generic bits-per-long logic.

### `sources/virtualization-containers/qemu/linux-headers/asm-mips/kvm.h`
- **Purpose:** MIPS-specific KVM UAPI definitions for register access, debug/interrupt structs, and KVM one-reg ID encoding.
- **Important symbols/configuration:** `struct kvm_regs`; register-set base IDs (`KVM_REG_MIPS_GP/CP0/KVM/FPU`); many `KVM_REG_MIPS_*` selectors; count/timer controls (`KVM_REG_MIPS_COUNT_CTL`, `_RESUME`, `_HZ`); MIPS interrupt struct `kvm_mips_interrupt`.
- **Dependencies:** Includes `<linux/types.h>`; assumes generic KVM constants/macros (`KVM_REG_MIPS`, `KVM_REG_SIZE_U64/U32/U128`) from broader KVM headers.
- **Integration role:** Contract between userspace VMM (QEMU) and KVM for MIPS vCPU state read/write (`KVM_GET_ONE_REG`/`SET_ONE_REG`) and some control-plane operations.
- **Risks:** Bitfield-encoded register IDs are easy to misuse; wrong size tag or register-set bits can read/write wrong state. Empty placeholder structs (`kvm_fpu`, `kvm_sregs`, etc.) indicate arch-specific no-op/legacy interfaces that can confuse portability assumptions.
- **Study notes:** Prioritize understanding one-reg ID layout and CP0/FPU subgroup encoding; this is the critical interoperability surface.

### `sources/virtualization-containers/qemu/linux-headers/asm-mips/mman.h`
- **Purpose:** MIPS UAPI constants for memory management syscalls (`mmap`, `mprotect`, `madvise`, `mlock`, `msync`, pkeys).
- **Important symbols/configuration:** `PROT_*`, `MAP_*`, `MS_*`, `MCL_*`, `MLOCK_ONFAULT`, extensive `MADV_*` set, and pkey mask bits.
- **Dependencies:** Complements generic `linux/mman.h` (comment notes type bits overlap constraints).
- **Integration role:** Used by libc/QEMU/guest tooling when constructing memory syscall flags with MIPS-ABI-correct numeric values.
- **Risks:** Flag collisions/misinterpretation across architectures; some flags are compatibility placeholders (`MAP_FILE`) or “not used by linux” legacy slots that should not be assumed active.
- **Study notes:** Treat numeric values as ABI-stable constants; do not “simplify” by reusing other-arch enums.

### `sources/virtualization-containers/qemu/linux-headers/asm-mips/sgidefs.h`
- **Purpose:** Defines MIPS ISA level and ABI convention constants.
- **Important symbols/configuration:** `_MIPS_ISA_*` values and `_MIPS_SIM_ABI32/_NABI32/_ABI64`.
- **Dependencies:** Standalone macro header; consumed by ABI-dispatch headers like `unistd.h`.
- **Integration role:** Compile-time selector for ABI-specific syscall tables and type behavior.
- **Risks:** Header explicitly warns ISA values are not safely ordered subsets; non-`==` comparisons can be logically wrong.
- **Study notes:** `_MIPS_SIM` selection is the key practical axis for userspace ABI routing in this tree.

### `sources/virtualization-containers/qemu/linux-headers/asm-mips/unistd.h`
- **Purpose:** ABI dispatcher for MIPS syscall-number headers.
- **Important symbols/configuration:** Sets `__NR_Linux` base per ABI (`4000` o32, `5000` n64, `6000` n32), then includes matching table header.
- **Dependencies:** Includes `<asm/sgidefs.h>` for `_MIPS_SIM` constants; includes one of `unistd_o32.h`, `unistd_n64.h`, `unistd_n32.h`.
- **Integration role:** Central selection point ensuring code sees syscall numbers for the active MIPS ABI.
- **Risks:** Wrong `_MIPS_SIM` at compile time yields a fully wrong syscall map with hard-to-debug runtime failures.
- **Study notes:** This file is tiny but high-impact: all downstream `__NR_*` values depend on this branch.

### `sources/virtualization-containers/qemu/linux-headers/asm-mips/unistd_n32.h`
- **Purpose:** Full syscall-number table for MIPS N32 ABI.
- **Important symbols/configuration:** `__NR_*` macros as `__NR_Linux + offset`; includes modern syscalls (pidfd, io_uring, landlock, futex_waitv, lsm self-attr, etc.) and time64 entries.
- **Dependencies:** Requires `__NR_Linux` base from `unistd.h` (`6000` for N32).
- **Integration role:** Used by userspace/kernel interface layers targeting N32 to emit correct syscall numbers.
- **Risks:** Sparse numbering and reserved holes mean offsets are non-contiguous; copying assumptions from o32/n64 will break. Time64 coexistence adds migration edge cases.
- **Study notes:** When auditing syscall support, compare by macro name, not by numeric offset parity with other ABIs.

### `sources/virtualization-containers/qemu/linux-headers/asm-mips/unistd_n64.h`
- **Purpose:** Full syscall-number table for MIPS N64 ABI.
- **Important symbols/configuration:** `__NR_*` list with N64-specific offsets; includes newer syscall family up to `__NR_listns`.
- **Dependencies:** Requires `__NR_Linux` base `5000` from `unistd.h`.
- **Integration role:** Defines the syscall ABI contract for 64-bit MIPS userspace.
- **Risks:** Offset differences versus N32/o32 are substantial; using shared hardcoded numbers across ABIs is unsafe. Some legacy names remain alongside modern interfaces.
- **Study notes:** N64 and N32 share many syscall names but not guaranteed identical numbering; always resolve through this header path.

### `sources/virtualization-containers/qemu/linux-headers/asm-mips/unistd_o32.h`
- **Purpose:** Full syscall-number table for legacy MIPS O32 ABI.
- **Important symbols/configuration:** Large `__NR_*` map with old legacy entries (`socketcall`, `ipc`, `modify_ldt`, many `unused/reserved` slots) plus newer additions and time64 extensions.
- **Dependencies:** Requires `__NR_Linux` base `4000` from `unistd.h`.
- **Integration role:** Maintains compatibility for 32-bit O32 userspace binaries and emulation paths.
- **Risks:** Most heterogenous table of the three ABIs; legacy multiplexed syscalls and reserved gaps increase compatibility/testing burden. Easy to mis-handle if assuming “modern-only” syscall model.
- **Study notes:** O32 is historically layered; expect anomalies and compatibility shims when tracing syscall behavior.

