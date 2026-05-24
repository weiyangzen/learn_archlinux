# Research: sources/virtualization-containers/qemu/linux-headers/asm-x86/bitsperlong.h

Source group: `group-036480-83a971a6a387`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/linux-headers/asm-x86/bitsperlong.h`
- **Purpose**: Defines x86 ABI-dependent `__BITS_PER_LONG` (32 vs 64) for userspace-visible Linux UAPI headers.
- **Important symbols/config**: `__BITS_PER_LONG` is `64` only for `__x86_64__ && !__ILP32__`; otherwise `32`.
- **Dependencies**: Includes `<asm-generic/bitsperlong.h>` for generic follow-on definitions using this base constant.
- **Integration role**: Foundational width constant used by many bitmask/layout macros across exported headers; ensures structure/layout compatibility for x86_32, x86_64, and x32.
- **Risks**: Wrong preprocessor environment (`__ILP32__` mismatch) can silently select wrong word size and break ABI assumptions.
- **Study notes**: This is a dispatch shim, not algorithmic logic; key is understanding x32 is `__x86_64__` instruction set but 32-bit `long`.

### `sources/virtualization-containers/qemu/linux-headers/asm-x86/kvm.h`
- **Purpose**: Primary x86 KVM UAPI contract: constants, feature flags, ioctl payload structs, register/state layouts, and arch-specific command IDs.
- **Important symbols/config**:
  - Feature toggles: `__KVM_HAVE_*` macros advertise x86 capabilities to generic KVM headers.
  - CPU/IRQ state: `kvm_regs`, `kvm_sregs`, `kvm_sregs2`, `kvm_vcpu_events`, `kvm_debugregs`, LAPIC/PIC/IOAPIC structs.
  - Extensible variable-length payloads: `kvm_msrs`, `kvm_cpuid2`, `kvm_nested_state`, `kvm_xsave`, PMU/event filter structs.
  - Security/TEE flows: SEV/SNP (`enum sev_cmd_id`, `kvm_sev_*`) and TDX (`enum kvm_tdx_cmd_id`, `kvm_tdx_*`) command payloads.
  - Register ID composition macros: `KVM_X86_REG_*` encode type/size/index into KVM register IDs.
- **Dependencies**: `<linux/const.h>`, `<linux/bits.h>`, `<linux/types.h>`, `<linux/ioctl.h>`, `<linux/stddef.h>`.
- **Integration role**: Used by VMMs (e.g., QEMU) and KVM tooling to marshal ioctl arguments exactly; this header is ABI-critical and version-coupled to kernel expectations.
- **Risks**:
  - **ABI fragility**: packing/size/padding assumptions must remain exact; userspace/kernel mismatch causes corruption or ioctl failure.
  - **Flexible arrays/pointers**: caller must allocate correct trailing storage (`entries[]`, `extra[]`, nested state data) and validate lengths.
  - **Security-sensitive fields**: comments explicitly warn some synced data is potentially malicious; improper validation can enable TOCTOU/double-fetch style issues.
  - **Feature gating**: many structs/macros only valid when corresponding KVM capability is reported.
- **Study notes**:
  - Best read grouped by ioctl family (regs, CPUID/MSR, interrupting devices, nested virt, confidential computing).
  - Track which fields are “in/out” vs “in only” comments; directionality matters for ioctl usage.
  - Keep a mapping table of capability bit -> legal struct/ioctl usage for safer userspace integration.

### `sources/virtualization-containers/qemu/linux-headers/asm-x86/kvm_para.h`
- **Purpose**: Thin forwarding wrapper to standardized header path.
- **Important symbols/config**: No local symbols; delegates entirely to `"standard-headers/asm-x86/kvm_para.h"`.
- **Dependencies**: Depends on that standard-headers file existing in QEMU header staging.
- **Integration role**: Compatibility/include-path bridge so code including `asm-x86/kvm_para.h` gets canonical definitions.
- **Risks**: If staging/sync misses the target file, include breaks at compile time.
- **Study notes**: Treat as indirection glue, not a definition source.

### `sources/virtualization-containers/qemu/linux-headers/asm-x86/mman.h`
- **Purpose**: x86-specific mmap flag extensions layered on generic memory-mapping flags.
- **Important symbols/config**: `MAP_32BIT` (`0x40`), `MAP_ABOVE4G` (`0x80`).
- **Dependencies**: Includes `<asm-generic/mman.h>` for baseline `mmap` constants.
- **Integration role**: Adds arch knobs used by userspace mappings where address-placement constraints matter.
- **Risks**: Architecture-specific semantics; using these flags in non-x86 or unsupported kernel contexts may be ignored or fail.
- **Study notes**: `MAP_32BIT` is a common x86_64-specific optimization/control flag; `MAP_ABOVE4G` reflects high-address placement needs.

### `sources/virtualization-containers/qemu/linux-headers/asm-x86/unistd.h`
- **Purpose**: Architecture/ABI selector for syscall-number tables plus x32 flag constant.
- **Important symbols/config**: `__X32_SYSCALL_BIT` (`0x40000000`); include dispatch:
  - `__i386__` -> `unistd_32.h`
  - `__ILP32__` -> `unistd_x32.h`
  - else -> `unistd_64.h`
- **Dependencies**: Depends on the three ABI-specific syscall headers.
- **Integration role**: Central entrypoint for `__NR_*` macros per x86 ABI in userspace-facing builds.
- **Risks**: Wrong ABI macro definition at compile time selects wrong syscall table, causing runtime syscall misnumbering.
- **Study notes**: Key concept is split between ISA (`x86_64`) and ABI model (`LP64` vs `ILP32` x32).

### `sources/virtualization-containers/qemu/linux-headers/asm-x86/unistd_32.h`
- **Purpose**: Defines i386 syscall numbers (`__NR_*`) for legacy 32-bit x86 ABI.
- **Important symbols/config**: Large contiguous macro list from classic syscalls through modern additions up to `__NR_listns 470`.
- **Dependencies**: Consumed via `unistd.h` when `__i386__` is active.
- **Integration role**: Required for direct syscall call sites, tracing, seccomp filter generation, and ABI-specific compatibility layers.
- **Risks**:
  - Sparse numbering and historical holes; assumptions of contiguity are unsafe.
  - Some entries are legacy/obsolete names retained for ABI stability.
  - Divergence from kernel version can break hardcoded syscall logic.
- **Study notes**: Prefer generated or synchronized syscall maps; do not hand-maintain per-callsite constants.

### `sources/virtualization-containers/qemu/linux-headers/asm-x86/unistd_64.h`
- **Purpose**: Defines x86_64 LP64 syscall numbers (`__NR_*`).
- **Important symbols/config**: Full macro table including modern interfaces (`io_uring`, `openat2`, `landlock`, `futex_waitv`, etc.), ending at `__NR_listns 470`.
- **Dependencies**: Selected by `unistd.h` default (non-`__i386__`, non-`__ILP32__`).
- **Integration role**: Canonical syscall-number source for 64-bit x86 userspace/kernel ABI boundary.
- **Risks**:
  - Includes historical oddities (`epoll_ctl_old`, gaps, compatibility artifacts).
  - Kernel/header skew can affect newer syscall availability checks.
- **Study notes**: Number equality with x32 is partial; ABI argument layout still differs even when base numbers align.

### `sources/virtualization-containers/qemu/linux-headers/asm-x86/unistd_x32.h`
- **Purpose**: Defines x32 ABI syscall numbers by OR-ing base numbers with `__X32_SYSCALL_BIT`, with an extended high-number block for x32-specific dispatch.
- **Important symbols/config**:
  - Pattern: `#define __NR_foo (__X32_SYSCALL_BIT + N)`.
  - Dual ranges: many mirror x86_64 base numbers; additional block starts at `+512` for calls needing distinct handling.
- **Dependencies**: Requires `__X32_SYSCALL_BIT` from `unistd.h`.
- **Integration role**: Enables ILP32-on-x86_64 syscall ABI selection while using 64-bit kernel entry path.
- **Risks**:
  - Easy to misuse as “same as x86_64 + flag” universally; special high-range entries show exceptions.
  - Incorrect seccomp/tracing filters if x32 bit handling is omitted.
- **Study notes**: Understand x32 as ABI variant, not separate architecture; audit tools must normalize/interpret `__X32_SYSCALL_BIT` correctly.

