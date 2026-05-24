# Research: sources/base-system/systemd/src/include/musl/gshadow.h

Source group: `group-008661-6f0495feae4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/include/musl/crypt.h`
- **Purpose:** musl-compat shim that remaps crypto password APIs to project-provided `missing_*` implementations.
- **Important symbols/config:** `crypt_preferred_method`, `crypt_gensalt_ra`, `crypt_ra` are macro-mapped to `missing_...` functions after `#include_next <crypt.h>`.
- **Dependencies:** libc `crypt.h`; out-of-header implementations of `missing_crypt_*`.
- **Integration role:** compile-time interposition so existing call sites can use glibc-like symbols while linking against fallback code on musl.
- **Risks:** macro remapping is global within translation units; behavior/thread-safety depends entirely on fallback implementations.
- **Study notes:** locate definitions and audit allocation/lifetime contracts for `*_ra` APIs.

### `sources/base-system/systemd/src/include/musl/ftw.h`
- **Purpose:** fills missing `FTW_CONTINUE` constant.
- **Important symbols/config:** defines `FTW_CONTINUE` as `0` if absent.
- **Dependencies:** `#include_next <ftw.h>`.
- **Integration role:** lets code using `nftw`-style callback control values compile across libc variants.
- **Risks:** assumes `0` is correct semantic value for continue.
- **Study notes:** verify callback return handling at call sites does not depend on libc-specific extras.

### `sources/base-system/systemd/src/include/musl/glob.h`
- **Purpose:** compatibility for glibc-style `glob` extensions missing on musl.
- **Important symbols/config:** conditionally defines `GLOB_ALTDIRFUNC`, `GLOB_BRACE`; maps `gl_flags/gl_*dir` names to internal dummy fields.
- **Dependencies:** `#include_next <glob.h>`.
- **Integration role:** allows code referencing extended `glob_t` members/flags to compile under musl.
- **Risks:** field macro aliasing is brittle and libc-structure-dependent; extensions may compile without full runtime parity.
- **Study notes:** inspect where `GLOB_ALTDIRFUNC`/`GLOB_BRACE` are actually used and whether behavior is emulated or only build-level compatibility.

### `sources/base-system/systemd/src/include/musl/gshadow.h`
- **Purpose:** provides minimal shadow-group interface when libc lacks `gshadow.h`.
- **Important symbols/config:** defines `struct sgrp`; inline `getsgnam_r(...)` always returns `EOPNOTSUPP` (positive errno style).
- **Dependencies:** `errno.h`, `stddef.h`.
- **Integration role:** unblocks compilation while explicitly signaling unsupported runtime functionality.
- **Risks:** callers that do not handle `EOPNOTSUPP` robustly may misbehave; outputs are not populated.
- **Study notes:** audit error-handling paths around shadow-group lookup.

### `sources/base-system/systemd/src/include/musl/malloc.h`
- **Purpose:** stubs glibc allocator-introspection APIs absent on musl.
- **Important symbols/config:** local `struct mallinfo2`; inline `mallinfo2()` returns zeroed struct; `malloc_info()` returns `-1` with `EINVAL`/`EOPNOTSUPP`; `malloc_trim()` returns `0`.
- **Dependencies:** `#include_next <malloc.h>`, `errno.h`, `stdio.h`.
- **Integration role:** provides API surface compatibility for optional memory diagnostics/tuning paths.
- **Risks:** metrics are non-informative; code may assume real allocator stats/trim behavior.
- **Study notes:** ensure call sites treat these APIs as advisory and check return values.

### `sources/base-system/systemd/src/include/musl/printf.h`
- **Purpose:** declares `parse_printf_format` API and related type/flag constants where unavailable.
- **Important symbols/config:** `PA_*` enum, `PA_FLAG_*` bit flags, prototype `size_t parse_printf_format(const char*, size_t, int*)`.
- **Dependencies:** `stddef.h`; external implementation of `parse_printf_format`.
- **Integration role:** supports format-string introspection logic expecting glibc-like interfaces.
- **Risks:** parser behavior differences can affect type inference and validation logic.
- **Study notes:** find implementation source and compare supported format subset vs expected usage.

### `sources/base-system/systemd/src/include/musl/signal.h`
- **Purpose:** backfills missing signal `si_code` constants.
- **Important symbols/config:** conditional defines for `ILL_BADIADDR`, `FPE_FLTUNK`, `FPE_CONDTRAP`, `SEGV_ACCADI`, `SEGV_ADIDERR`, `SEGV_ADIPERR`.
- **Dependencies:** `#include_next <signal.h>`.
- **Integration role:** enables code paths that check these symbolic codes to compile on musl.
- **Risks:** numeric constants may vary by platform/kernel ABI assumptions.
- **Study notes:** verify these codes are only used for logging/diagnostics vs strict control flow.

### `sources/base-system/systemd/src/include/musl/stdio.h`
- **Purpose:** normalize write-to-readonly-stream behavior to glibc semantics (`EBADF`) on musl.
- **Important symbols/config:** declares `*_check_writable` wrappers; macro-redefines `putc`, `putc_unlocked`, `fputc`, `fputc_unlocked`, `fputs`, `fputs_unlocked`.
- **Dependencies:** `#include_next <stdio.h>` plus wrapper implementations elsewhere.
- **Integration role:** enforces expected failure behavior in code/tests relying on glibc semantics.
- **Risks:** macro interposition can affect third-party code and function-pointer usage; wrapper internals must avoid macro recursion pitfalls.
- **Study notes:** inspect wrapper implementation for locking/error propagation consistency.

### `sources/base-system/systemd/src/include/musl/stdlib.h`
- **Purpose:** remaps `strtoll` to project fallback.
- **Important symbols/config:** `strtoll_fallback(...)`; `#define strtoll strtoll_fallback`.
- **Dependencies:** `#include_next <stdlib.h>` and fallback implementation.
- **Integration role:** central override point for consistent integer parsing semantics across libc variants.
- **Risks:** global macro replacement may surprise code expecting native `strtoll` edge-case behavior.
- **Study notes:** review fallback semantics (base handling, overflow, endptr behavior) against expected callers.

### `sources/base-system/systemd/src/include/musl/string.h`
- **Purpose:** forces GNU-style `strerror_r` interface via wrapper.
- **Important symbols/config:** `strerror_r_gnu(int, char*, size_t)` returning `char*`; macro maps `strerror_r` to this symbol.
- **Dependencies:** `#include_next <string.h>` and wrapper implementation.
- **Integration role:** hides GNU-vs-XSI `strerror_r` signature differences from call sites.
- **Risks:** mixed expectations across code can cause subtle type/behavior issues.
- **Study notes:** audit callers for assumptions about return type and buffer ownership.

### `sources/base-system/systemd/src/include/musl/unistd.h`
- **Purpose:** adds missing syscall wrapper compatibility for newer APIs.
- **Important symbols/config:** `close_range` and `execveat` macro-mapped to `missing_close_range` / `missing_execveat`.
- **Dependencies:** `#include_next <unistd.h>` and fallback implementations.
- **Integration role:** keeps higher-level code using modern process/fd APIs portable to musl/older environments.
- **Risks:** fallback implementations may provide partial emulation (flags/atomicity/security semantics can differ).
- **Study notes:** validate fallback behavior for edge flags and error mapping against expected kernel/libc contracts.

