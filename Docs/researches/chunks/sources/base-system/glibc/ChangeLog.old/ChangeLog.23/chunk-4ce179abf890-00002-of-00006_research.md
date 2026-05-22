# Chunk Research: `sources/base-system/glibc/ChangeLog.old/ChangeLog.23` (chunk-4ce179abf890-00002-of-00006)

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.23`
- Byte range analyzed: `262144-524288`
- This chunk begins mid-entry and then covers dated entries from `2021-06-28` down to `2021-06-03`.
- Observed structure: 145 dated change entries, with very high concentration in Linux sysdeps and `rt/` transitions.

## High-Level Themes In This Chunk
1. Large-scale ABI/placement transition from `librt` to `libc` for POSIX timers, mqueue, AIO, and shm-related routines.
2. `dlfcn` consolidation, including moving `dlopen` into `libc` and compatibility reshaping for `libdl`.
3. Y2038/time64 transition hardening across Linux sysdeps, public type headers, IPC structs, socket time options, and tests.
4. Thread cancellation/NPTL refactors and behavior fixes.
5. `iconv`/`iconvconfig` configuration parsing restructuring (`gconv-modules.d`, parsing cleanup, reduced stack/alloca reliance).
6. x86/x86_64 and AArch64 math/string optimizations and overflow bug fixes.
7. Build/install system updates around ABI names, libthread_db naming, and stale linkage assumptions (`-ldl` no longer mandatory).

## Visible APIs, Config, and Data Changes

### 1) `librt` -> `libc` symbol migration surface
The chunk repeatedly logs "Move ... from librt to libc" across many exported interfaces, with synchronized edits to:
- `rt/Versions`
- `sysdeps/unix/sysv/linux/Versions`
- per-arch `libc.abilist` and `librt.abilist`
- compatibility shims (`rt/librt-compat.c`, `sysdeps/unix/sysv/linux/librt-compat.c`)

Affected API families called out in this chunk:
- POSIX timers:
  - `timer_settime`, `__timer_settime64`
  - `timer_gettime`, `__timer_gettime64`
  - `timer_getoverrun`
  - `timer_create`, `timer_delete`
- mqueue:
  - `mq_unlink`
  - `mq_send`, `mq_timedsend`, `__mq_timedsend_time64`
  - `mq_receive`, `mq_timedreceive`, `__mq_timedreceive_time64`
  - `mq_open`, `__mq_open_2`
  - `mq_notify`
  - `mq_getattr`, `mq_setattr`, `mq_close`
- AIO:
  - `lio_listio`, `lio_listio64`
  - `aio_write`, `aio_write64`
  - `aio_suspend`, `aio_suspend64`, `__aio_suspend_time64`
  - `aio_return`, `aio_return64`
  - `aio_read`, `aio_read64`
  - `aio_fsync`, `aio_fsync64`
  - `aio_error`, `aio_error64`
  - `aio_cancel`, `aio_cancel64`
  - `aio_init`
- Shared memory:
  - `shm_unlink`
  - `shm_open`

Compatibility/versioning macros and records visibly manipulated:
- `compat_symbol`
- `versioned_symbol`
- `strong_alias`, `weak_alias`
- `SHLIB_COMPAT`, `OTHER_SHLIB_COMPAT`
- `ABI_librt_*` comparisons

Risk-relevant detail: compatibility placeholders appear (`__librt_version_placeholder_1`), and several old compat lines are removed then reintroduced in new form, suggesting careful symbol-version boundary management.

### 2) `dlfcn` API/placement transitions
Multiple entries culminate in "dlfcn: Move dlopen into libc".
Visible API/symbol-level impact includes:
- `__dlopen`, `___dlopen`, `dlopen_implementation`, `dlopen_doit`, `dlopen_args`
- `__dlopen_nocheck` compatibility paths in `dlopenold.c`
- `dlfcn/Versions` updates and broad `libc.abilist`/`libdl.abilist` rewrites across architectures
- `dlfcn/sdlopen.c` deletion
- include-side adjustment: `include/dlfcn.h` (`__dlopen` noted)

Associated cleanups in nearby entries:
- static hook rework in `dlfcn/*`
- elimination of GLIBC_PRIVATE dependency from `tststatic2`
- cleanup after `-ldl` not being required

### 3) Y2038/time64 API/data-type exposure
The chunk contains dense changes around `__USE_TIME_BITS64`, legacy ABI compatibility, and internal syscall path selection.
Key public/internal type/config touch points:
- `time_t`, `timespec`, `timeval`, `utimbuf`, `timex`
- socket time-related constants mapping and fallback handling:
  - `SO_RCVTIMEO`, `SO_SNDTIMEO`
  - `SO_TIMESTAMP`, `SO_TIMESTAMPNS`, `SO_TIMESTAMPING`
- IPC struct unification/common definitions:
  - `shmid_ds`, `semid_ds`, `msqid_ds`
- `struct stat` common time64-oriented definitions and support wrappers
- additions of `ftw64`, `fts64`, `glob64` with 64-bit time support
- `getdate` 64-bit time support

Linux wrapper behavior changes repeatedly note: "Only use 64-bit syscall if required" for:
- `clock_nanosleep`, futex internal waits, `utimensat`, `sigtimedwait`, `mq_timedsend`, `mq_timedreceive`, `timerfd_settime`, `semtimedop`, `select`, `pselect`, `ppoll`

Also visible: later cleanup/removal of `time64-support` plumbing (`supports_time64` removal in some paths), implying transition from explicit helper gating to streamlined runtime logic.

### 4) NPTL cancellation/threading surface
Notable API/behavior adjustments:
- `pthread_cancel` routing and signal behavior (`pthread_kill`, `SIGCANCEL`, SA_RESTART usage)
- `raise` implemented in terms of `pthread_kill`
- cancellation state/type representation refactoring
- `CANCELING_BITMASK` removal
- exported cleanup symbols restoration in `nptl/Versions` (`_pthread_cleanup_push`, `_pthread_cleanup_pop` noted in subject)
- stack deallocation fix on setup failure

These are semantically visible behavior shifts for cancellation timing and cleanup paths.

### 5) `iconv`/module-config data model
Config/data path changes include:
- split between `gconv-modules`, `gconv-modules.conf`, and `gconv-modules.d`
- parser refactor to common parsing functions (`gconv_conf.c`, `iconvconfig.c`, `gconv_parseconfdir.h`)
- handling of `DT_UNKNOWN` cases in module directory traversal
- reintroduction of `gconv-modules` as default configuration in a later entry of this chunk

Operationally, this alters module discovery order/source and parsing robustness.

### 6) Build/config/install system
Visible configuration and tooling updates:
- shared objects installed under ABI names
- `libthread_db` install name regularization
- Makerules simplification (removal of `lib-version`, `$(subdir-version)`)
- autoconf modernization (`AC_TRY_COMPILE` replacement)
- powerpc build option to disable SCV usage
- stale `libdl.a` references removed from build logic

## Control Flow and Implementation Direction (Inferred From ChangeLog Signals)

### A) Centralization into `libc`
Control flow likely shifts from dual/conditional dispatch (`libc` vs `librt`/`libdl`) toward direct libc-resident implementations, with compatibility veneers retained via symbol-version records.

Evidence in this chunk:
- repeated removal of `librt_hidden_*` and introduction/retention of `libc_hidden_*` in moved subsystems
- compat scaffolding created/relocated (`librt-compat.c`, `dlopenold.c` changes)

### B) Time64 syscall selection strategy
The repeated "only use 64-bit syscall if required" subjects indicate runtime or compile-time branching tightened to avoid unconditional time64 syscall use on kernels/ABIs where unnecessary or unavailable, reducing compatibility regressions.

### C) `dlfcn` static/shared path simplification
`dlopen` entries mention removal/replacement of many `!SHARED` / `IS_IN(libdl)` branches and new `dlopen_implementation`/hook structure, indicating a cleaner centralized execution path with compat frontends rather than duplicated logic.

### D) Cancellation path hardening
NPTL updates indicate cancellation signal delivery and internal state transitions were normalized, likely reducing races/mis-accounting (`__nptl_nthreads` bug note in subject) and aligning async cancellation behavior.

## Dependencies and Impacted Areas
- Heavy Linux-only dependency concentration under `sysdeps/unix/sysv/linux/*`.
- Architecture-specific ABI/dependency fallout across many targets: `aarch64`, `alpha`, `arc`, `arm`, `csky`, `hppa`, `i386`, `ia64`, `m68k`, `microblaze`, `mips`, `nios2`, `powerpc`, `riscv`, `s390`, `sparc`, `x86_64`, plus Hurd paths in selected entries.
- Tight coupling between:
  - symbol version scripts (`Versions`)
  - exported symbol inventories (`*.abilist`)
  - compat wrappers (`*_compat.c`)
  - hidden symbol visibility (`libc_hidden_*`, `librt_hidden_*`)

Given the breadth, dependency risk is primarily ABI drift when any one of these layers is updated out-of-sync.

## Risks and Regression Hotspots
1. ABI compatibility regressions during library migration
- Moving symbols between DSOs is high risk for dynamic/static linking edge cases.
- The chunk shows extensive compat-symbol surgery; missed alias/version edge cases can break older binaries.

2. Architecture skew
- Massive `*.abilist` churn across architectures risks incomplete updates on lesser-tested ABIs.
- Some entries explicitly split ABI lists (e.g., MIPS variants), raising matrix complexity.

3. Time64 behavioral mismatches
- Conditional 64-bit syscall usage can diverge subtly between kernels/ABIs.
- Socket time option fallback handling (`SO_TIMESTAMP*`, `SO_{RCV,SND}TIMEO`) is particularly error-prone due to struct layout and kernel expectation differences.

4. Thread cancellation semantics
- Internal NPTL representation changes (cancel state/type bits, signal handling) can produce hard-to-reproduce race regressions.

5. Module configuration parsing order changes (`iconv`)
- Transition among `gconv-modules*` sources can alter module resolution precedence and deployment assumptions.

6. Dynamic loader and `dlopen` path changes
- Relocation of `dlopen` into libc and hook rewrites can affect static linking, startup ordering, and plugin ecosystems.

## Unresolved / Cross-Chunk References
Because this chunk starts mid-entry and ends mid-series context, several references need neighboring chunks for complete narrative verification:
- Leading partial entry at top of chunk (starts with truncated symbol edits around AIO/timer hidden defs).
- Full before/after rationale for the start-of-chunk migration sequence likely begins in chunk `00001`.
- Downstream completion of the `2021-06-03` `dlopen into libc` transition may continue in later chunks (check chunk `00003+` for full closure and follow-up fixes).
- Some NEWS/manual notes reference policy statements (`_TIME_BITS` defaults) whose surrounding discussion spans multiple commits and likely adjacent chunk ranges.

## Representative Commit Subjects Captured In This Chunk
- `Linux: Move timer_settime, __timer_settime64 from librt to libc`
- `Linux: Move timer_gettime, __timer_gettime64 from librt to libc`
- `Linux: Move timer_create, timer_delete from librt to libc`
- `Linux: Move mq_* family from librt to libc` (multiple commits)
- `Linux: Move aio_* family from librt into libc` (multiple commits)
- `rt: Move shm_open/shm_unlink into libc`
- `dlfcn: Move dlopen into libc`
- `Use 64 bit time_t stat internally`
- `y2038: Add support for 64-bit time on legacy ABIs`
- `linux: Add fallback for 64-bit time_t SO_TIMESTAMP{NS}`
- `nptl: Use SA_RESTART for SIGCANCEL handler`
- `iconvconfig: Use common gconv module parsing function`

## Quantitative Snapshot (this chunk only)
- Dated entries observed: 145
- File-touch lines observed: 2388
- Dominant area: `sysdeps` (especially `sysdeps/unix/sysv/linux/*`), followed by `rt/`, `nptl/`, `io/`, `dlfcn/`, `posix/`, `iconv*`.

## Notes For Final Merger Stage
- This is a chunk-level report only; no per-file merged report produced.
- Merger should synthesize with sibling chunk reports to reconstruct full timeline continuity and remove cross-chunk uncertainty at boundaries.
