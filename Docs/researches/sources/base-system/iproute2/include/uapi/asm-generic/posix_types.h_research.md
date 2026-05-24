# Research: sources/base-system/iproute2/include/uapi/asm-generic/posix_types.h

Source group: `group-003324-9a77d75e57c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/include/uapi/asm-generic/posix_types.h`

### Purpose
Defines core UAPI kernel-facing POSIX-ish scalar types (`__kernel_*`) used by user-space and libc-facing headers, with architecture override points and 32/64-bit width selection.

### Important symbols / configuration
- Override guards: many typedefs are wrapped in `#ifndef __kernel_*` so arch-specific headers can predefine alternatives.
- Includes [`<asm/bitsperlong.h>`] for `__BITS_PER_LONG`, which drives:
  - `__kernel_size_t`, `__kernel_ssize_t`, `__kernel_ptrdiff_t` width/underlying type.
- Base integer-like types:
  - `__kernel_long_t`, `__kernel_ulong_t`
  - ID/process types (`__kernel_pid_t`, `__kernel_uid_t`, `__kernel_gid_t`, 16/32-bit variants)
  - time/off types (`__kernel_time_t`, `__kernel_time64_t`, `__kernel_off_t`, `__kernel_loff_t`)
- Struct type:
  - `__kernel_fsid_t` with `int val[2]`.

### Dependencies
- Hard dependency on architecture bitness macro from `asm/bitsperlong.h`.
- Soft dependency on include order: arch headers may predefine symbols before this file to customize ABI-facing typedefs.

### Integration role
Acts as a foundational type layer for many other UAPI headers consumed by tools like iproute2; stabilizes kernel/userspace ABI names while permitting per-arch specialization.

### Risks
- ABI mismatch risk if `__BITS_PER_LONG` or arch overrides are inconsistent with actual target ABI.
- Legacy aliases (`*_OLD`, 16-bit IDs, old time types) can cause confusion in mixed old/new interfaces.
- Namespace sensitivity noted in comments: accidental pollution/redefinition can break consumers.

### Study notes
- Track which downstream headers use each `__kernel_*` typedef and whether they rely on legacy vs modern (`time64`) variants.
- Compare this generic file with arch-specific replacements to understand real platform ABI surface.
- Pay special attention to size-related typedefs when auditing 32-bit compatibility paths.

---

## `sources/base-system/iproute2/include/uapi/asm-generic/sockios.h`

### Purpose
Defines generic socket ioctl request numbers for ownership, process-group control, mark status, and legacy timestamp retrieval.

### Important symbols / configuration
- Macros:
  - `FIOSETOWN`, `FIOGETOWN`
  - `SIOCSPGRP`, `SIOCGPGRP`
  - `SIOCATMARK`
  - `SIOCGSTAMP_OLD` (`timeval`)
  - `SIOCGSTAMPNS_OLD` (`timespec`)
- No conditional config in this file; values are fixed constants.

### Dependencies
- Used with `ioctl(2)` on socket fds; semantic behavior depends on kernel socket layer.
- Timestamp ioctl variants imply dependence on corresponding time structure definitions in other headers.

### Integration role
Provides canonical ioctl numbers in UAPI include tree so user-space networking tools can issue socket control operations portably across architectures using asm-generic mappings.

### Risks
- `_OLD` timestamp ioctls indicate legacy ABI; potential Y2038/time-width pitfalls on 32-bit or mixed-time_t environments.
- Incorrect ioctl constant usage can silently target wrong operation due to raw numeric interface.
- Behavior may differ by socket type/protocol even with same ioctl number.

### Study notes
- Map where iproute2 still references `_OLD` timestamp ioctls and whether newer alternatives are available.
- Validate kernel-side handling for these codes when auditing compatibility or modernization work.
- Keep a quick reference of ioctl purpose + expected argument type to reduce misuse during low-level debugging.

