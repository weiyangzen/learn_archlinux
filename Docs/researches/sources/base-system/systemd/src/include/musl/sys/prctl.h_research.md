# Research: sources/base-system/systemd/src/include/musl/sys/prctl.h

Source group: `group-008664-051a3d78c93a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/include/musl/sys/prctl.h`

### Purpose
Compatibility shim for musl builds: extends musl’s `<sys/prctl.h>` with newer `prctl` constants that musl may not expose, so systemd code can compile against expected Linux `prctl` feature flags.

### Important symbols / configuration
- `#include_next <sys/prctl.h>`: pulls the libc-provided header first.
- `PR_SET_MDWE` = `65`
- `PR_MDWE_REFUSE_EXEC_GAIN` = `(1UL << 0)`
- `PR_SET_MEMORY_MERGE` = `67`
- `PR_THP_DISABLE_EXCEPT_ADVISED` = `(1 << 1)`
- All guarded with `#ifndef` to avoid redefinition when libc already provides them.
- Comment notes why `linux/prctl.h` is not included directly.

### Dependencies
- Depends on libc header search ordering (`include_next` behavior).
- Depends on Linux kernel UAPI numeric ABI for `prctl` constants.
- Consumed by code paths that call `prctl()` with these newer options/flags.

### Integration role
Acts as a narrow portability layer in systemd’s musl include tree, making musl builds closer to glibc/kernel-header environments without forcing direct inclusion of potentially conflicting Linux headers.

### Risks
- Constant drift risk if kernel UAPI changes or if local assumptions mismatch target kernel/libc combination.
- Compile-time availability does not guarantee runtime kernel support; callers still need runtime error handling (`EINVAL`/`ENOSYS` patterns).
- Bit-width nuance (`1UL` vs `1`) is intentional; mixed usage should stay consistent with expected parameter types.

### Study notes
- Trace where these macros are used in systemd to confirm runtime fallback behavior.
- Compare against current Linux `include/uapi/linux/prctl.h` when updating toolchains.
- Verify musl version behavior to know when shim can be reduced.

---

## FILE: `sources/base-system/systemd/src/include/musl/sys/stat.h`

### Purpose
Compatibility shim for musl’s `<sys/stat.h>` to provide newer `statx` mask bits that musl may omit due to header separation/conflicts with Linux `stat.h`.

### Important symbols / configuration
- `#include_next <sys/stat.h>`: baseline libc stat definitions.
- `STATX_DIO_READ_ALIGN` = `0x00020000U`
- Guarded by `#ifndef` for safe coexistence with newer libc headers.
- Comment documents conflict rationale with `linux/stat.h`.

### Dependencies
- Relies on libc include ordering and availability of `statx`-related APIs in consumers.
- Depends on Linux `statx` UAPI bit assignments.

### Integration role
Provides build-time constant completeness for code querying direct-I/O read alignment metadata via `statx` masks, without importing conflicting Linux headers.

### Risks
- Same compile-time/runtime split: macro may exist while kernel/filesystem support is absent.
- Potential mismatch if kernel UAPI bit assignments are updated and shim is not synchronized.
- Easy to overlook during upgrades because file is small and “silent” unless missing macro causes build errors.

### Study notes
- Check call sites for `statx` feature probing and graceful degradation.
- Validate this constant against target kernel headers during periodic dependency refresh.
- Keep shim minimal; remove defines once musl baseline guarantees them.

