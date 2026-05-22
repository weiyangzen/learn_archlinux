# Chunk Research Report

- Chunk id: `chunk-2ad6be1e2414-00002-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.21`
- Byte range: `262144-524288`
- Approx lines in chunk: `5590`
- Parsed dated entries in-range: `285`
- Visible date span in this chunk: `2020-05-16` down to `2020-02-17`
- Boundary condition: starts and ends mid-entry (not aligned to clean ChangeLog entry boundaries)

## 1) Visible APIs / ABI / Interface Surfaces

This chunk is heavily interface-focused. Major visible API surfaces include:

- Thread/signal APIs moved or refactored between `libpthread` and `libc`:
  - `pthread_sigmask`, `__pthread_sigmask`, `__sigprocmask`
  - `pthread_setschedparam`, `pthread_getschedparam`
  - `pthread_cond_*`, `pthread_attr_*` routines migrated into `libc`
  - Large `libpthread.abilist` and `libc.abilist` updates across many Linux architectures
- Time64/y2038-facing internal interfaces:
  - `__wait4_time64`, `__getrusage64`, `__mq_timedreceive_time64`, `__mq_timedsend_time64`
  - `__utime64`, `__utimes64`, `__futimes64`, `__futimesat64`, `__lutimes64`, `__gettimeofday64`, `__clock_gettime64`
  - New internal structs surfaced in headers: `__timespec64`, `__timeval64`, `__timex64`, `__utimbuf64`, `__rusage64`
- Syscall wrapper/interface expansion:
  - New wrappers: `prctl`, `process_vm_readv`, `process_vm_writev`
  - Syscall tables updated for Linux 5.6 (`__NR_openat2`, `__NR_pidfd_getfd`, etc.)
- ELF/loader lifecycle and symbol lookup:
  - `__libc_early_init` introduction + loader path integration (`dl_open_worker`, `dl_main`)
  - `<elf_machine_sym_no_match.h>` introduction and use
- Header-facing long-double redirect ABI machinery:
  - Transition from `__LONG_DOUBLE_USES_FLOAT128` naming toward `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI`
  - Broad touch across `stdio`, `wchar`, `math`, `error`, `argp`, `monetary`, `syslog` header redirection macros

Representative newly visible or moved compatibility/symbol macros:
- `compat_symbol`, `versioned_symbol`, `strong_alias`, `libc_hidden_proto`, `libc_hidden_def`

## 2) Config / Build / Data Surfaces

Prominent config and data knobs changed in this chunk:

- Conditional ABI/config macros:
  - `__TIMESIZE`, `__WORDSIZE`, `__SYSCALL_WORDSIZE`
  - `__LDBL_COMPAT`, `__LONG_DOUBLE_USES_FLOAT128`, `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI`
  - `SHLIB_COMPAT(...)`, `IS_IN(...)`, `CET_ENABLED`
- Build/toolchain policy and constraints:
  - i386 support cleanup for old GCC; references to GCC >= 6 behavior
  - powerpc64le toolchain constraints, including blacklisting broken GCC (`7.5.0`) and binutils minimum updates
  - Python script conversions to Python 3 and build-many tooling enhancements (`list-compilers`, `list-glibcs`, `--shallow`)
- External data updates:
  - Unicode `13.0.0` locale data refresh
  - timezone import from `tzcode 2020a`
- Security/testing data:
  - new/updated tests for safe-linking, WX segment checks, wait4 behavior, syscall coverage, memmove overflow, iconv conversion regressions

## 3) Control-Flow / Behavioral Changes

The chunk reflects many control-flow-level adjustments (not only declaration churn):

- Signal behavior and bounds enforcement:
  - signal functions refactored to operate on `NSIG`-bounded sets
  - `sigsetops` helpers centralized and reused
  - thread startup behavior changed to block all signals initially (`nptl` path)
- Time64 dual-path dispatch patterns:
  - multiple wrappers now branch on `__TIMESIZE != 64` vs `== 64`
  - old entry points often replaced by forwarding to `*_time64` internal functions
- Loader sequencing changes:
  - early init path (`__libc_early_init`) inserted into dynamic loading and process startup
- Compatibility fallbacks:
  - removed APIs (`sysctl`, `sstk`) retained through compatibility symbol machinery where required
- CET/x86 behavior control reorganization:
  - CET tunables/control moved into dedicated control header paths and loader feature-control wiring

## 4) Dependencies and Platform Coupling

Strong dependency signals in this range:

- Linux kernel interface evolution:
  - Linux 5.6 constants/syscalls (`openat2`, `pidfd_getfd`, `GRND_INSECURE`, protocol constants)
- Architecture-specific coupling across many ports:
  - x86/x86_64/x32, powerpc/powerpc64le, aarch64, arm, mips, ia64, alpha, nios2, hppa, s390, sparc, microblaze, riscv
- Toolchain coupling:
  - GCC version-specific behavior and workarounds
  - binutils version requirements for some powerpc64le/long-double flows
- Linker ecosystem:
  - explicit support for lld-style link map handling

## 5) Risk Hotspots in This Chunk

High-risk areas visible in this slice:

- ABI migration risk:
  - many `libpthread` to `libc` function moves with broad `*.abilist` edits across architectures
- Header conditional complexity risk:
  - extensive long-double redirection macro rewrites can affect C/C++ declaration visibility and overload/redirect behavior
- y2038 transition risk:
  - widespread time64 wrappers and struct movement increase chance of subtle ABI/API mismatches on 32-bit configurations
- Security-sensitive fixes/tests:
  - explicit CVE NEWS updates and bugfixes include use-after-free (`glob`) and safe-linking tests; regression risk remains if follow-up chunks adjust these paths
- Removed public interfaces with compat shims:
  - `<sys/sysctl.h>` and `sysctl` removal could break consumers depending on headers or old symbol behavior

## 6) Representative Files / Areas Heavily Touched

Most active subsystem clusters in this chunk:

- `sysdeps/unix/sysv/linux/*` (syscall wrappers, time64, arch syscall tables, compat paths)
- `nptl/*` and `sysdeps/nptl/*` (thread/signal routine migration and forwarding)
- `math/*` and `sysdeps/ieee754/ldbl-*` (long double / float128 redirects, ulps, test data)
- `elf/*` (early init, loader behavior, lookup helpers, security test hooks)
- `include/*` headers (`time.h`, `resource.h`, syscall/prototype headers, ldbl redirect headers)
- `support/*` and `tests` additions (container/test-driver/process-state utilities)

## 7) Unresolved Cross-Chunk References

Because this byte-range begins and ends mid-stream, unresolved references remain:

- Start-of-chunk unresolved (needs previous chunk):
  - Initial CET/x86 edits appear without the entry header/date in this chunk; commit metadata and full rationale are in `chunk-...-00001-of-00003`.
- End-of-chunk unresolved (needs next chunk):
  - The chunk ends inside a long sequence of long-double redirect header edits (wchar/stdio related macro-conditional declarations); completion likely appears in `chunk-...-00003-of-00003`.
- Multi-entry series requiring full-file reconciliation:
  - y2038/time64 migration entries
  - long-double redirect/compat conversion series
  - nptl/libpthread-to-libc movement series

## 8) Notes for Final Merger (Do Not Merge Yet)

- This report is intentionally chunk-local and should not be treated as a complete per-file narrative.
- Final per-file synthesis must deduplicate repeated macro/API mentions from adjacent chunks and rejoin truncated entry boundaries.
- Do not produce the merged file-level report until all 3 chunk reports are present.
