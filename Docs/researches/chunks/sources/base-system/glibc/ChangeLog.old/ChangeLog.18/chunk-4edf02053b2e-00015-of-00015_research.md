# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk: `chunk-4edf02053b2e-00015-of-00015`
- Byte range: `3670016-3757268`
- Scope: Only this byte-range text was analyzed.

## Boundary And Continuity Notes

- Start boundary is truncated. First visible line is tail content from a prior entry:
  - `prefix $(objpfx),$(binaries-pie))): New rule.`
  - Followed by PIE-related Makefile edits (`nscd`, `pt_chown`, `elf/Makefile`) whose entry header appears in the previous chunk.
- End boundary lands at file termination:
  - Final line is `See ChangeLog.17 for earlier changes.`
- Visible date coverage in this slice is approximately `2011-05-13` down to `2010-05-06`.

## High-Level Change Themes

- Dynamic loader and path-trust/security behavior hardening (`$ORIGIN`, trusted path normalization, relocation/copy-reloc handling, init/fini ordering, weak symbol robustness).
- NSS/initgroups/nscd behavior corrections and cache-timeout propagation.
- Linux API surfacing and syscall integration for then-new kernel features (`syncfs`, `clock_adjtime`, `fanotify_*`, `prlimit*`, `name_to_handle_at`, `open_by_handle_at`, `O_PATH`, `AT_EMPTY_PATH`, `AT_NO_AUTOMOUNT`, `CLOCK_BOOTTIME`, etc.).
- Substantial string/memory multiarch work on x86 and powerpc (new IFUNC/multiarch routines, correctness fixes, new tests).
- sunrpc symbol visibility/export/linking cleanup and migration toward hidden/internal linkage discipline.
- Regex/fnmatch/stdio/libio bug fixes with targeted regression tests.

## Visible APIs / Config / Data

- Public or externally visible API/macro changes called out by this chunk:
- Resolver:
  - `RES_NOTLDQUERY` added in `resolv/resolv.h`.
  - `res_setoptions` gains `no_tld_query` / `no-tld-query` parsing.
- Netdb/getnameinfo conformance:
  - `getnameinfo` flags parameter type changed to `int` (POSIX compliance fix chain).
- File/path and Linux-specific APIs/macros:
  - `syncfs` declared (`posix/unistd.h`) and wired via syscall lists.
  - `clock_adjtime` exported for `GLIBC_2.14`; `bits/time.h` and `bits/timex.h` split/introduced.
  - `name_to_handle_at`, `open_by_handle_at` plumbing added under `GLIBC_2.14`.
  - `struct file_handle`, `MAX_HANDLE_SZ`, and `AT_EMPTY_PATH` additions in fcntl-related headers.
  - `O_PATH` added across Linux arch `bits/fcntl.h` headers.
  - `AT_NO_AUTOMOUNT` added.
  - `CLOCK_BOOTTIME` added.
  - `MADV_HUGEPAGE` and `MADV_NOHUGEPAGE` added.
  - `F_SETPIPE_SZ` and `F_GETPIPE_SZ` added across arch headers.
  - `AF_CAIF`/`AF_ALG` and `PF_CAIF`/`PF_ALG` added to socket headers.
  - `fanotify_init`/`fanotify_mark` integration in `syscalls.list`, headers, and `Versions`.
  - `prlimit`/`prlimit64` declarations, exports, and syscall wiring.
- Symbol-version/API compatibility surface:
  - `memcpy` symbol-version work on x86_64 (`GLIBC_2.14` and backward compatibility paths).
- NSS and private symbol surface:
  - `_nss_files_initgroups_dyn` introduced and exported in `nss/Versions` under `GLIBC_PRIVATE`.
- Build/config/data surface:
  - `Versions.def` receives `GLIBC_2.14`.
  - Major Makefile wiring for PIE tests/modules, ifunc tests, and platform-specific objects.
  - Locale/iconv data updates (new CP770-CP774 converter modules and test data; `iso-639.def` entries; transliteration entries).

## Control Flow And Behavioral Changes

- Loader and relocation logic:
- `elf/dl-lookup.c` updates move copy-relocation/`DF_1_NODELETE` handling into `do_lookup_x`, changing when NODELETE is set for unique/copy-reloc cases.
- `elf/dl-load.c` trusted-path processing is revised:
  - `is_trusted_path_normalize` and `$ORIGIN` checks are tightened.
  - Colon/empty-element/path-token handling is corrected in rpath decomposition.
  - Setuid path expansion gets stronger trust checks.
- `elf/dl-deps.c` and `elf/dl-fini.c` constructor/destructor ordering is rewritten for correctness (BZ #11724).
- `elf/dl-runtime.c` and related runtime paths avoid crashes for unresolved weak references.

- NSS and account/group lookup flow:
- `grp/initgroups.c` behavior changes around service-list continuation and interaction between `initgroups` and `groups` configuration.
- `nss/nss_files/files-initgroups.c` added, then patched for realloc/return semantics; returns `NSS_STATUS_NOTFOUND` when no record exists.
- `nss/nsswitch.c` introduces `__nss_database_custom` tracking, and consumers (`initgroups`, `getXXbyYY_r`, `gaih_inet`) use it to avoid nscd where custom rules exist.

- nscd cache lifecycle/pruning:
- Re-add callbacks (`readd*`) now return timeout values (`time_t`) through multiple caches.
- `prune_cache` tracks timeout returned by re-added entries.
- `MAX_TIMEOUT_VALUE` introduced/used for prune scheduling logic.

- Syscall/interruptibility behavior:
- `fallocate`, `fallocate64`, and `sync_file_range` paths are made cancellation points with wrappers (e.g., i386 `__call_sync_file_range`).
- `fpathconf`/`pathconf` implement `_PC_PIPE_BUF` via `F_GETPIPE_SZ`.

- Parser/regex/stdio logic fixes:
- `fnmatch` and `fnmatch_loop` receive bracket/alloca/malloc safety fixes and new tests.
- `regcomp` leak and allocation-failure handling (`parse_branch`, `parse_sub_exp`, `parse_bracket_exp`) corrected.
- `vfprintf` slow-path selection changed when printf handlers are installed.
- `printf_fp` grouping/rounding behavior adjusted for more robust formatting.

## Dependencies And Coupling

- Kernel-header and syscall coupling:
  - Many changes require synchronized edits across `syscalls.list`, `Versions`, and per-arch `bits/*` headers.
  - API exposure depends on arch-specific header updates being kept in lockstep.
- Loader/security coupling:
  - Trusted-path and DST substitution changes span `dl-load.c`, `dl-dst.h`, and call sites; partial application risks inconsistent secure-path behavior.
- Multiarch string/memory coupling:
  - IFUNC/multiarch implementations depend on `init-arch` feature bits and Makefile routine lists.
  - Test additions in `string/` and `elf/` are tightly linked to correctness/perf-sensitive assembly paths.
- sunrpc visibility/link coupling:
  - Hidden symbol annotations, export decisions, and test link rules are interdependent across `include/rpc/*`, `sunrpc/*`, and top-level/linkobj build rules.

## Risks And Regression Hotspots

- ABI/versioning risk:
  - `memcpy` symbol-version changes (`GLIBC_2.14`) can introduce runtime/link-time compatibility regressions if downstream assumptions differ.
- Security behavior risk:
  - `$ORIGIN` and trusted-path normalization changes alter secure-execution behavior; mistakes could reopen path-injection vectors or break legitimate deployments.
- Runtime loader stability risk:
  - Init/fini ordering, copy-reloc handling, and weak-symbol error-path changes affect process startup/teardown in complex dependency graphs.
- Cancellation semantics risk:
  - Making `fallocate*`/`sync_file_range` cancelable changes observable thread cancellation points and may expose application races.
- NSS/nscd functional risk:
  - `initgroups` behavior and nscd bypass rules can alter group resolution outcomes/performance under custom nsswitch configurations.
- Architecture-specific performance/correctness risk:
  - Extensive x86/powerpc assembly and multiarch updates (strcmp/strlen/memcpy/memmove/etc.) are high-risk for edge-case regressions.

## Unresolved Cross-Chunk References

- Start-of-chunk unresolved context:
  - PIE-related Makefile changes at the beginning are continuation lines from `chunk-4edf02053b2e-00014-of-00015` and need merge-time reattachment to their date/header.
- “Likewise” and chained edit entries:
  - Numerous “Likewise” bullets in this slice rely on prior bullet context within the same date block; merge tooling should preserve adjacency.
- Historical reference boundary:
  - Terminal line `See ChangeLog.17 for earlier changes.` points outside this file and indicates deeper history is in a different source artifact.
