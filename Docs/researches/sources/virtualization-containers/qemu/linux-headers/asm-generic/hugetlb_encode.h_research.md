# Research: sources/virtualization-containers/qemu/linux-headers/asm-generic/hugetlb_encode.h

Source group: `group-036474-99b03a6b5b0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/qemu/linux-headers/asm-generic/bitsperlong.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-generic/bitsperlong.h)
- **Purpose:** Defines `__BITS_PER_LONG` and `__BITS_PER_LONG_LONG` for UAPI consumers, with a compiler-macro-based default and a conservative fallback.
- **Important symbols/config:**
  - `__BITS_PER_LONG`: computed as `__CHAR_BIT__ * __SIZEOF_LONG__` when available, else defaults to `32`.
  - `__BITS_PER_LONG_LONG`: fixed at `64`.
  - Allows arch override by predefining `__BITS_PER_LONG`.
- **Dependencies:** Consumed via `<asm/bitsperlong.h>` indirection; relies on compiler predefined macros.
- **Integration role:** Foundational width selector used by many generic headers (notably syscall table selection logic in `unistd.h`).
- **Risks:** Wrong width detection (or missing arch override on 64-bit user ABI) can select incorrect ABI/syscall variants.
- **Study notes:** This is a compatibility guardrail header; key behavior is “prefer compiler truth, fallback to 32-bit.”

### [sources/virtualization-containers/qemu/linux-headers/asm-generic/hugetlb_encode.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-generic/hugetlb_encode.h)
- **Purpose:** Standardizes encoding of explicit hugepage size in syscall/mmap flag bits.
- **Important symbols/config:**
  - `HUGETLB_FLAG_ENCODE_SHIFT` = `26`, `HUGETLB_FLAG_ENCODE_MASK` = `0x3f`.
  - Predefined encodings like `HUGETLB_FLAG_ENCODE_2MB`, `..._1GB`, etc., where value is `log2(size)` shifted into bits `[26:31]`.
- **Dependencies:** Intended for inclusion by syscall-specific headers (e.g., mmap flags wrappers).
- **Integration role:** Shared bit-layout contract so architecture/user-space agree on hugepage size flags.
- **Risks:** Collisions if other flags reuse bits `[26:31]`; misuse of encoded constants yields wrong page size request.
- **Study notes:** Keep mental model: upper 6 bits store `log2(page_size)` when hugepage mode is requested.

### [sources/virtualization-containers/qemu/linux-headers/asm-generic/mman-common.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-generic/mman-common.h)
- **Purpose:** Defines architecture-common memory-management UAPI constants for `mmap`/`mprotect`/`madvise`/`mlock`/`msync`/pkeys.
- **Important symbols/config:**
  - Protection flags: `PROT_READ/WRITE/EXEC`, growth flags `PROT_GROWSDOWN/GROWSUP`.
  - Mapping flags: `MAP_FIXED`, `MAP_ANONYMOUS`, `MAP_HUGETLB`, `MAP_SYNC`, `MAP_FIXED_NOREPLACE`, etc.
  - Advice constants: broad `MADV_*` set including THP (`MADV_HUGEPAGE`), reclaim (`MADV_PAGEOUT`), guard install/remove (`102/103`).
  - Pkey bits: `PKEY_DISABLE_ACCESS`, `PKEY_DISABLE_WRITE`.
- **Dependencies:** Pulled by `asm-generic/mman.h`; interacts with hugetlb bit reservation rules.
- **Integration role:** Canonical numeric flag values shared by libc/kernel/QEMU-facing ABI headers.
- **Risks:** Any value drift/regression is ABI-breaking; overlapping bit-space mistakes are high impact.
- **Study notes:** Distinguish “mapping type bits” vs independent option bits; note comments about ranges reserved elsewhere.

### [sources/virtualization-containers/qemu/linux-headers/asm-generic/mman.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-generic/mman.h)
- **Purpose:** Extends `mman-common.h` with additional generic mmap/mlock/shadow-stack constants.
- **Important symbols/config:**
  - Adds `MAP_GROWSDOWN`, `MAP_DENYWRITE`, `MAP_EXECUTABLE`, `MAP_LOCKED`, `MAP_NORESERVE`.
  - `MCL_CURRENT`, `MCL_FUTURE`, `MCL_ONFAULT`.
  - Shadow stack options: `SHADOW_STACK_SET_TOKEN`, `SHADOW_STACK_SET_MARKER` (64-bit bitflags).
  - Explicit note: bits `[26:31]` reserved for hugetlb size encoding.
- **Dependencies:** Includes `<asm-generic/mman-common.h>`; semantically tied to `hugetlb_encode.h`.
- **Integration role:** Complete generic memory-map flag surface used by userspace/kernel ABI consumers.
- **Risks:** Reserved-bit misuse and mismatch with hugetlb encoding conventions can break flag decoding.
- **Study notes:** This file is a thin additive layer; core values come from `mman-common.h`.

### [sources/virtualization-containers/qemu/linux-headers/asm-generic/unistd.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/linux-headers/asm-generic/unistd.h)
- **Purpose:** Master generic syscall number table + dispatch macro layer for architecture ports aligned to generic numbering.
- **Important symbols/config:**
  - Includes `<asm/bitsperlong.h>` and defines selector macros:
    - `__SC_3264` chooses 32-bit vs 64-bit entrypoint by `__BITS_PER_LONG`/compat.
    - `__SC_COMP`/`__SC_COMP_3264` route compat ABI handlers when `__SYSCALL_COMPAT` is set.
  - Declares `__NR_*` numbers and binds each to kernel symbol via `__SYSCALL(...)`.
  - Contains large conditional blocks for:
    - time32/time64 split (`__ARCH_WANT_TIME32_SYSCALLS`, compat, 32-bit width),
    - MMU-only syscalls (`#ifndef __ARCH_NOMMU`),
    - optional arch features (`__ARCH_WANT_*`).
  - Ends with alias remapping (`__NR3264_*` to legacy names) and `__NR_syscalls 471`.
- **Dependencies:** Hard dependency on width detection macros; relies on arch feature macros and external `__SYSCALL` definition by includer.
- **Integration role:** Central ABI contract for syscall numbering and symbol mapping across generic Linux arch ports; QEMU vendored headers expose this to build/runtime interfaces.
- **Risks:**
  - Wrong `__BITS_PER_LONG`/compat config causes incorrect syscall ABI selection.
  - Partial updates can desync numbers vs kernel version expectations.
  - Optional blocks can hide expected syscalls if arch feature macros differ.
- **Study notes:** Read in three passes: (1) selector macros, (2) numbered table/conditionals, (3) final alias remap section. This clarifies how one table serves multiple ABIs.

