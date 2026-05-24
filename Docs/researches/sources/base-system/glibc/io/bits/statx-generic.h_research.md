# Research: sources/base-system/glibc/io/bits/statx-generic.h

Source group: `group-002352-0757f83f08e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/io/bits/fcntl2.h`
- Purpose: FORTIFY wrapper layer for `open`/`open64`/`openat`/`openat64`, enforcing correct vararg usage when `O_CREAT`/`O_TMPFILE` requires a `mode_t`.
- Important symbols/configuration: `__open_2`, `__open_alias`, `__open64_2`, `__openat_2`, `__OPEN_NEEDS_MODE`, `__va_arg_pack_len`, `__builtin_constant_p`, `__fortify_use_clang`, `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_ATFILE`.
- Dependencies: Pulled via `<fcntl.h>`; relies on glibc fortify macros (`__fortify_function`, `__errordecl`, redirect machinery) and feature-test macros controlling ABI variants.
- Integration role: Sits between user calls and real libc syscalls/symbols, providing compile-time and inline-runtime argument-shape checks while preserving symbol redirects for 32/64-bit file-offset modes.
- Risks: Behavior depends heavily on compiler support paths (GCC vararg-pack vs Clang overload mode); inconsistent diagnostics across toolchains are possible. If flags are not compile-time constants, checking is weaker (falls back to `_2` helpers for missing mode only by arg count).
- Study notes: Track the three-way matrix: compiler mode, large-file mode, and `open*` family (`open` vs `openat`). The core pattern repeats with only arity and redirect target differences.

### `sources/base-system/glibc/io/bits/poll2.h`
- Purpose: FORTIFY wrappers for `poll` and `ppoll` that validate `struct pollfd` buffer size against `nfds`.
- Important symbols/configuration: `__poll_alias`, `__poll_chk`, `__poll_chk_warn`, `__ppoll_chk`/`__ppoll64_chk`, `__glibc_fortify`, `__glibc_objsize`, `__fortify_clang_warning_only_if_bos_lt2`, `__USE_GNU`, `__USE_TIME64_REDIRECTS`.
- Dependencies: Included through `<sys/poll.h>`; depends on glibc fortify infrastructure, object-size builtins, and time64 redirect feature selection.
- Integration role: Routes calls to checked variants when object size is known/insufficient; keeps ABI compatibility through redirect aliases and time64 conditional mapping.
- Risks: Size checking quality is limited when object size is unknown to compiler. Diagnostic strings include a likely typo (“file nfds entries”), which can reduce clarity but not functionality.
- Study notes: Compare `poll` and `ppoll` flows; `ppoll` has extra complexity from `__USE_TIME64_REDIRECTS` (`ppoll` vs `ppoll64` backend choice).

### `sources/base-system/glibc/io/bits/statx-generic.h`
- Purpose: Generic libc-facing `statx` API constants and declaration, modeled after Linux `stat.h`.
- Important symbols/configuration: `STATX_*` query mask bits (`STATX_TYPE`, `STATX_BASIC_STATS`, `STATX_BTIME`, `STATX_MNT_ID`, `STATX_WRITE_ATOMIC`, etc.), `STATX_ATTR_*` attribute flags, and `int statx(...)`.
- Dependencies: Included via `<sys/stat.h>`; imports `struct statx_timestamp` and `struct statx` type headers.
- Integration role: Centralizes portable macro definitions and public prototype so architecture-specific headers can reuse shared statx contract.
- Risks: Bitmask evolution in kernel/userspace can create drift concerns; callers must request only supported bits and handle partial results correctly.
- Study notes: Distinguish request mask bits (`STATX_*`) from returned attribute flags (`STATX_ATTR_*`), and note reserved/high bits like `STATX__RESERVED`.

### `sources/base-system/glibc/io/bits/statx.h`
- Purpose: Thin generic wrapper header for statx definitions.
- Important symbols/configuration: `_SYS_STAT_H` include guard check; single include of `<bits/statx-generic.h>`.
- Dependencies: `<sys/stat.h>` inclusion path.
- Integration role: Indirection point allowing generic or arch-specific substitution without changing higher-level includes.
- Risks: Minimal in this file itself; correctness depends on included generic/arch-specific content.
- Study notes: Treat as a dispatch shim, not a logic-bearing header.

