# Research: sources/gaming/wine/include/msvcrt/sys/locking.h

Source group: `group-019997-44f4bd995bca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/msvcrt/sys/locking.h`
- **Purpose**: Defines MSVCRT `_locking` mode constants for file-region locking APIs.
- **Important symbols/config**: `_LK_UNLCK`, `_LK_LOCK`, `_LK_NBLCK`, `_LK_RLCK`, `_LK_NBRLCK`; force-defines `__WINE_USE_MSVCRT` if missing.
- **Dependencies**: None besides preprocessor guards.
- **Integration role**: Lightweight compatibility header so code using MSVC `_locking` constants compiles against Wine’s CRT headers.
- **Risks**: Value mismatches would break behavioral compatibility; defining `__WINE_USE_MSVCRT` here may influence downstream header selection globally.
- **Study notes**: Pure macro surface; behavior lives in `_locking` implementation elsewhere.

### FILE: `sources/gaming/wine/include/msvcrt/sys/stat.h`
- **Purpose**: Provides MSVCRT-style `stat` data structures, constants, ABI variants, and function declarations.
- **Important symbols/config**:
  - Type defs/guards: `_dev_t`, `_ino_t`, `_off_t`.
  - Mode bits: `_S_IEXEC`, `_S_IWRITE`, `_S_IREAD`, `_S_IF*`, `_S_IFMT`.
  - Struct families: `_stat`, `stat`, `_stat32`, `_stat32i64`, `_stat64i32`, `_stati64`, `_stat64`.
  - Time/ABI mapping macros conditioned on `_UCRT` and `_USE_32BIT_TIME_T`.
  - Inline adapters: `fstat`, `stat`, `umask`.
- **Dependencies**: `corecrt.h`, `sys/types.h`, CRT types (`time_t`, `__time32_t`, `__time64_t`, `_ACRTIMP`, `_CRT_ALIGN`).
- **Integration role**: Central compatibility bridge between POSIX-like callers and MS CRT naming/time-size variants, including wide-char path variants.
- **Risks**:
  - Preprocessor-driven ABI selection can silently change struct/function contracts.
  - Inline casts between `struct stat*` and `struct _stat*` assume identical layout.
  - `#undef st_atime/st_mtime/st_ctime` may interact with platform macro expectations.
- **Study notes**: This header is a key compatibility hotspot; verify compile-time macro matrix (`_UCRT`, `_USE_32BIT_TIME_T`, `_WIN64`) when debugging file metadata issues.

### FILE: `sources/gaming/wine/include/msvcrt/sys/timeb.h`
- **Purpose**: Declares legacy `_ftime` interfaces and `timeb`-style structures.
- **Important symbols/config**:
  - Structs: `_timeb`, `__timeb32`, `__timeb64`.
  - Functions: `_ftime32`, `_ftime64`; inline `_ftime` selected by `_USE_32BIT_TIME_T`; POSIX-style alias `ftime`.
  - `#define timeb _timeb`.
- **Dependencies**: `corecrt.h` for CRT/time types and calling-convention macros.
- **Integration role**: Backward-compat layer for code expecting millisecond-resolution wall-clock/timezone fields via CRT legacy API.
- **Risks**: Time-width selection through `_USE_32BIT_TIME_T` affects Y2038 safety and binary compatibility.
- **Study notes**: Mostly adapter glue; actual clock semantics depend on CRT implementation.

### FILE: `sources/gaming/wine/include/msvcrt/sys/types.h`
- **Purpose**: Defines common MSVCRT/POSIX-ish scalar types used across other sys headers.
- **Important symbols/config**:
  - Core typedefs: `_dev_t`, `_ino_t`, `_mode_t`, `_off_t`, `pid_t`, `ssize_t`.
  - BSD aliases: `u_char`, `u_short`, `u_int`, `u_long`.
  - Macro aliases: `dev_t`, `ino_t`, `mode_t`, `off_t`.
  - Width switch: `ssize_t` is `__int64` on `_WIN64`, else `int`.
- **Dependencies**: `corecrt.h` (including `__msvcrt_ulong`).
- **Integration role**: Foundational typing header consumed by `stat.h` and other filesystem/process APIs.
- **Risks**: Type-size differences (`_CRTDLL`, `_WIN64`) can affect ABI and serialization assumptions.
- **Study notes**: Guard macros (`_*_DEFINED`) prevent redefinition conflicts; check include order if duplicate typedef errors appear.

### FILE: `sources/gaming/wine/include/msvcrt/sys/unistd.h`
- **Purpose**: Thin forwarding wrapper.
- **Important symbols/config**: Sole content is `#include <unistd.h>`.
- **Dependencies**: System/project `unistd.h`.
- **Integration role**: Lets `msvcrt/sys/unistd.h` include paths resolve to the generic `unistd` API surface.
- **Risks**: Behavior entirely depends on whichever `unistd.h` is found in include path precedence.
- **Study notes**: No local definitions; investigate target `unistd.h` for actual API/contracts.

### FILE: `sources/gaming/wine/include/msvcrt/sys/utime.h`
- **Purpose**: Defines file timestamp update structs and declarations (`_utime`/`_futime` families).
- **Important symbols/config**:
  - Structs: `_utimbuf`, `__utimbuf32`, `__utimbuf64`.
  - Functions: `_futime32/64`, `_utime32/64`, `_wutime32/64`.
  - Inline selectors by `_USE_32BIT_TIME_T`: `_futime`, `_utime`, `_wutime`.
  - POSIX-style alias: `utime()` inline and `#define utimbuf _utimbuf`.
- **Dependencies**: `corecrt.h` and CRT time/calling-convention types.
- **Integration role**: Compatibility shim for narrow/wide path timestamp updates with configurable time-width ABI.
- **Risks**:
  - 32-bit time mode inherits Y2038 constraints.
  - Inline pointer casts assume layout equivalence between generic and width-specific structs.
- **Study notes**: Pair with `stat.h` during time-related bug analysis; both headers share macro-driven time ABI branching.

