# Chunk Research Report

- Worker slot: `16`
- Chunk id: `chunk-c07f5fe3070d-00003-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.13`
- Byte range: `524288-527717`
- Method: byte-bounded extraction of exactly this range only.
- Boundary note: the chunk starts mid-entry (leading line fragment is ` <drepper@redhat.com>`), so the first entry header/date is not fully visible in this chunk.

## Visible APIs / Config / Data

### API-level changes recorded
- `posix/regex.c` under `_LIBC`:
  - `convert_mbs_to_wcs`: `mbrtowc` -> `__mbrtowc`.
  - Also uses internal symbols `__iswctype`, `__wcslen`, `__wcscoll` instead of public counterparts.
- `sysdeps/unix/sockatmark.c`:
  - `sockatmark`: `ioctl` -> `__ioctl`.
- `sysdeps/unix/sysv/linux/gai_sigqueue.c`:
  - `__gai_sigqueue`: `getuid` -> `__getuid`.
- `stdio-common/perror.c`:
  - `perror`: `close` -> `__close` in one entry.
  - Later entry: implementation changed to standard-conformant orientation behavior.
- `iconv/gconv_cache.c`:
  - `__gconv_load_cache`: `close` -> `__close`.
  - `find_module`: adds `#ifndef STATIC_GCONV`.
- `libio/freopen.c`, `libio/freopen64.c`:
  - switch to `__close`.
- `include/wchar.h`:
  - adds prototypes for `__fwprintf` and `__vfwprintf`.
- `libio/fwprintf.c`:
  - defines `__fwprintf`.
- `stdio-common/vfprintf.c` with `COMPILE_WPRINTF`:
  - defines `__vfwprintf`.
- `libio/tst-ungetwc2.c`:
  - `main`: `str` declared `const`.
- s390 context handling:
  - `sysdeps/unix/sysv/linux/s390/s390-32/getcontext.S` and `s390-64/getcontext.S`: `__getcontext` stores access registers in `ucontext`.
  - `.../setcontext.S`: `__setcontext` loads access registers from `ucontext`.
  - `.../ucontext_i.h`: adjusts `SC_xxx` offsets.
  - `.../sys/ucontext.h`: fixes `ucontext` layout.

### Build/config and test changes
- `iconv/Makefile`: fixes `gconv_cache.c` CFLAGS.
- `stdio-common/Makefile`: adds test `tst-perror`.
- New file referenced: `stdio-common/tst-perror.c`.
- Conditional/config symbols visible: `_LIBC`, `COMPILE_WPRINTF`, `STATIC_GCONV`.

### Data/localization/platform data points
- `po/it.po`: updated from translation team.
- `sysdeps/unix/sysv/aix/Makefile`: adds rule to import kernel symbols.
- `sysdeps/unix/sysv/aix/bits/types.h`: fixes types for `__id_t`, `__useconds_t`, `__intptr_t`.

## Control Flow / Behavior Implications

- Internal-call routing shift:
  - Replacing public functions with `__*` internal variants changes libc-internal call paths and reduces reliance on externally interposable symbols.
- `stderr` wide-orientation handling propagation:
  - One explicit change (`misc/error.c`) plus many `Likewise` entries indicate broad updates so code paths writing diagnostics to `stderr` account for wide-oriented streams.
- `perror` semantics tightened:
  - Explicitly states behavior should follow standard: if stream is previously unoriented, call must not change orientation just because `perror` runs.
- s390 context save/restore flow altered:
  - Access register save/restore is now part of `getcontext`/`setcontext`, with corresponding structure/offset updates; execution state restoration behavior on s390 is materially affected.

## Dependencies and Coupling

- Private libc interfaces are heavily involved:
  - `__mbrtowc`, `__iswctype`, `__wcslen`, `__wcscoll`, `__ioctl`, `__getuid`, `__close`, `__fwprintf`, `__vfwprintf`.
- Stdio/wchar coupling:
  - Wide-orientation fixes touch many components (`argp`, `assert`, `misc`, `sunrpc`, `wordexp`, etc.), implying shared dependency on consistent stdio orientation behavior.
- Architecture coupling on s390:
  - Assembly context code depends on exact `ucontext` C layout and offset macros.
- Build-mode coupling in iconv:
  - `STATIC_GCONV` and adjusted per-file CFLAGS suggest different behavior/compile paths between static and dynamic gconv builds.

## Risks / Regression Surface

- Internal symbol migration risk:
  - Any missing/mismatched internal symbol declarations/visibility could cause link or runtime issues in specific build modes.
- Stream orientation regressions:
  - Broad "Likewise" changes across many modules increase chance of subtle stderr formatting/output differences.
- Standard-conformance behavior shift:
  - `perror` orientation handling changes observable runtime behavior; legacy assumptions may fail.
- s390 ABI/state correctness risk:
  - If kernel/user-space expectations for `ucontext` diverge, signal/context operations could malfunction.
- Platform-specific build risk (AIX/iconv):
  - Makefile/type adjustments may address one environment while exposing another edge case.

## Unresolved Cross-Chunk References

- Truncated entry header at chunk start:
  - Date and full author line for the initial block are not fully present in this byte range.
- Extensive use of `Likewise`:
  - Full per-file behavioral detail is implicit; exact mechanics require earlier lines or source diffs outside this chunk.
- `See ChangeLog.12 for earlier changes.`:
  - Historical dependency explicitly points outside this file segment.
- ChangeLog-only visibility:
  - No code diff in this chunk, so verification of exact control paths requires corresponding source files.

## Entries explicitly visible in this chunk

- `2001-08-14 Tom Rix` (iconv static-guard and CFLAGS fix).
- `2001-08-13 Tom Rix` (AIX rule/types fixes).
- `2001-08-15 Martin Schwidefsky` (s390 getcontext/setcontext/ucontext updates).
- `2001-08-15 Ulrich Drepper` (`error`/`error_at_line` wide `stderr`, `perror` standard behavior, adds `tst-perror`).
