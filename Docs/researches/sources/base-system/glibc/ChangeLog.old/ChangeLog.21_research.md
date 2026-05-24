# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.21

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.21`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.21/chunk-2ad6be1e2414-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.21/chunk-2ad6be1e2414-00002-of-00003_research.md` |
| 3 | 524288-637657 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.21/chunk-2ad6be1e2414-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2ad6be1e2414-00001-of-00003`

# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-2ad6be1e2414-00001-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.21`
- Byte range analyzed: `0-262144` (only)
- Output: `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.21/chunk-2ad6be1e2414-00001-of-00003_research.md`

## 1) Scope and Boundary

This chunk is a historical `glibc` ChangeLog slice (metadata/narrative), not a standalone executable unit.

Boundary facts from this exact byte range:
- First visible entry header: `2020-08-04  Carlos O'Donell  <carlos@redhat.com>`.
- Last visible entry header: `2020-05-18  H.J. Lu  <hjl.tools@gmail.com>`.
- Entry count visible: `328` dated entries with `328` commit IDs.
- The chunk ends mid-line at `\t* sysdep`, so the final `2020-05-18` entry is truncated and continues in the next chunk.

## 2) High-Level Content Map

Dominant areas touched in this chunk (from file-change lines):
- `sysdeps/*` (largest share; architecture and OS-specific behavior)
- `nptl/*` (threading internals and symbol movement)
- `elf/*` (loader/TLS/ldconfig behaviors)
- `include/*`, `nss/*`, `sunrpc/*`, `string/*`, `stdio-common/*`
- Release/process artifacts (`NEWS`, `po/*.po`, `INSTALL`, benchtest/readme updates)

Prominent topic clusters across May-Aug 2020 entries in this slice:
- y2038 64-bit time migration helpers and syscall wrappers.
- `nptl` refactors moving functionality/symbols between `libpthread` and `libc`.
- `nss_files` and `nss_compat` parser/file-open/readline consolidation.
- Removal of Linux `rseq` support and ABI list churn.
- Arch-specific optimizations and dispatch updates (`aarch64`, `powerpc`, `x86` CET).
- Loader/TLS behavior changes (`_dl_tls_static_surplus_init`, ld.so cache format default).
- Hurd and SunRPC compatibility/migration work.

## 3) Visible APIs, Config, and Data Surfaces

Because this is a ChangeLog, “APIs” are inferred from explicitly named symbols/files/macros.

### 3.1 Public or externally visible behavior surfaces

- Thread APIs affected by symbol placement/versioning work:
  - `pthread_getaffinity_np`, `pthread_setaffinity_np`, `pthread_getattr_np`, `pthread_attr_setaffinity_np`.
- Time/timex/y2038 related entry points:
  - `__clock_adjtime64`, `___adjtimex64`, `__adjtime64`, `__ntp_gettime64`, `__ntp_gettimex64`, and supporting internal conversions.
- NSS-backed file entry readers:
  - `fgetgrent_r`, `fgetpwent_r`, `fgetspent_r`, `fgetsgent_r` implementations reworked via `__nss_fgetent_r`.
- Loader/runtime behavior surfaces:
  - `ldconfig` default cache format behavior changed.
  - CET control and branch-protection/BTI/MTE-related runtime behavior touched.

### 3.2 Internal API/interface additions/removals called out

Notable internal additions visible in this chunk:
- NSS internals: `__nss_readline`, `__nss_readline_seek`, `__nss_parse_line_result`, `__nss_fgetent_r`, `__nss_files_fopen`.
- y2038 internals: `struct __ntptimeval64` and conversion helpers.
- TLS/loader tunables/helpers: `DEFAULT_NNS`, `OPTIONAL_TLS`, `LEGACY_TLS`, `tls_static_surplus`.
- AArch64 dispatch/mode symbols: `MTE_ENABLED`, `FUTURE_HWCAP2_MTE`, `__strlen_mte`.

Notable removals/deprecations indicated:
- `libio`: removal of `__libc_readline_unlocked` and related files.
- Linux `rseq` support removed (including `bits/rseq.h` variants and `rseq` internals).
- `NO_CTORS_DTORS_SECTIONS` macro removed.
- NEWS deprecations include weak `libpthread` symbols for single-thread checks and `nss_hesiod`.

### 3.3 Config/build/data surfaces

- Configure/build regeneration and option surface:
  - regenerated `configure` scripts for ARC/CSKY areas.
  - x86 CET option addition: `--enable-cet=permissive`.
- ABI manifest updates across many architectures:
  - broad changes in `sysdeps/unix/sysv/linux/*/*.abilist` for both `libc` and `libpthread` in several commits.
- Data/localization:
  - large `po/*.po` and `po/libc.pot` updates.
  - locale data adjustments (for example `localedata/locales/en_US`).
- Documentation/process:
  - frequent `NEWS` updates (including CVEs and deprecations), manual section updates, benchtest/readme maintenance.

## 4) Control-Flow and Behavior Changes (Inferred)

Key control-flow/runtime patterns implied by described edits:

- NSS file parsing/read loop consolidation:
  - repeated migration to shared helpers (`__nss_fgetent_r`, shared parse-line machinery) suggests reduced duplicated control paths and centralized error handling in `nss_files`/`nss_compat`.
- Symbol and library-boundary routing for threading functions:
  - multiple entries move/alias/version symbols between `libpthread` and `libc`, implying call resolution and compatibility control-flow changes at dynamic link/version boundaries.
- TLS initialization/runtime sizing behavior changes:
  - `_dl_tls_static_surplus_init` and related constants indicate altered policy/branching for static TLS surplus handling.
- Architecture IFUNC/feature-gated dispatch:
  - aarch64/powerpc/x86 entries show branch paths selected by feature bits (`MTE`, BTI, POWER9/10, CET).
- Removal path for `rseq`:
  - deletion across source, headers, and ABI lists indicates execution now follows fallback/non-rseq paths (for example simplified `sched_getcpu` logic).

## 5) Dependencies and Couplings

Dependencies/couplings visible from entry descriptions:
- Linux kernel/user ABI coupling for time/timex/y2038 and thread affinity/name operations.
- Dynamic linker and ABI versioning mechanisms (`versioned_symbol`, `compat_symbol`, `strong_alias`, IFUNC infrastructure).
- Heavy architecture coupling in `sysdeps` (aarch64, powerpc, x86, riscv, s390, mips, etc.).
- NSS subsystem coupling across `nss_files`, `nss_compat`, and consumers in `grp/pwd/shadow/gshadow`.
- Optional external security/policy integration (`libselinux` deprecation-warning suppression noted for `nss`/`nscd`).
- Toolchain/build ecosystem coupling via generated `configure` files and install/config docs.

## 6) Risks and Maintenance Signals

Risk signals surfaced by this chunk:
- High regression potential from broad ABI-list and symbol-placement churn (`libc` vs `libpthread`) across many architectures.
- Runtime behavior risk in low-level domains (TLS sizing, loader constructor/relocation sequencing, CET/BTI/MTE dispatch paths).
- Compatibility risk due to removal/deprecation work (`rseq`, weak libpthread symbol checks, nss_hesiod) if consumers rely on prior behavior.
- NSS parsing/refactor risk: centralizing common helpers reduces duplication but can create wider blast radius for parser edge cases.
- Arch-optimized asm/IFUNC additions (POWER9, AArch64 strlen variants) can introduce architecture-specific correctness/performance regressions.

## 7) Unresolved Cross-Chunk References

Items that require later chunks to complete interpretation:
- Final entry in this chunk is truncated:
  - `2020-05-18` commit `674ea88294bfb8d89878a0ebbbcec38a85e118a5` (`x86: Move CET control to _dl_x86_feature_control [BZ #25887]`) ends mid file-list at `* sysdep`.
  - Remaining touched files and any follow-on symbol/function bullets are outside this byte range.
- Any continuation of `2020-05-18` sequence and older entries after this truncation are in `chunk-00002`.
- Broad `abilist` churn appears in multiple commits; full before/after narrative and closure status require cross-check with subsequent chunk(s).

## 8) Extracted Anchors for Later Merge (Per-File Synthesis)

Useful anchors from this slice for eventual full-file synthesis:
- Time window covered here: `2020-08-04` down to partial `2020-05-18`.
- Strong themes: y2038 internals, nptl/libpthread-to-libc transitions, NSS parser consolidation, rseq removal, arch dispatch optimization, CET/BTI/MTE hardening.
- Security/maintenance references explicitly present: BZ tags (multiple), CVE mentions (`CVE-2016-10228`, `CVE-2020-1751`, `CVE-2020-6096`), and deprecation notes in `NEWS`.

### Chunk 2: `chunk-2ad6be1e2414-00002-of-00003`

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

### Chunk 3: `chunk-2ad6be1e2414-00003-of-00003`

# Chunk Research Report

- Worker slot: `16`
- Chunk id: `chunk-2ad6be1e2414-00003-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.21`
- Byte range: `524288-637657`
- Method: extracted and reviewed only the exact byte range.
- Boundary notes:
  - This chunk starts mid-entry (leading fragment begins inside preprocessor-condition lines for wchar scanf declarations), so the first commit context is incomplete.
  - This chunk ends at file EOF (`637657` bytes total), so trailing context is complete for the last visible entry.

## Scope Overview

This chunk covers a dense set of glibc changes (mostly Feb 2020) across:
- dynamic loader (`elf/`),
- Linux syscall abstraction headers across many architectures,
- Hurd/HTL pthread and C11 threads work,
- NSS module interface cleanup,
- resolver change-detection and race fixes,
- y2038 internal 64-bit time APIs,
- tests, locale updates, and architecture-specific fixes.

## Visible APIs / Config / Data

### Public or externally visible API/data additions or updates
- `nss/nss.h`:
  - Adds many NSS function typedef/signature declarations and `NSS_DECLARE_MODULE_FUNCTIONS` macro support used by modules (`nss_files`, `nss_dns`, `nss_db`, `nss_compat`, `nss_hesiod`, `nss_nisplus`).
- `include/rtld-malloc.h` (new internal header) and rtld allocator entrypoints:
  - New internal loader allocator symbols and wrappers: `__rtld_malloc`, `__rtld_calloc`, `__rtld_realloc`, `__rtld_free`, `rtld_malloc`, `rtld_calloc`, `rtld_realloc`, `rtld_free`.
- `elf/elf.h`:
  - Adds `R_RISCV_IRELATIVE`; updates `R_RISCV_NUM`.
- `io/bits/statx-generic.h`:
  - Adds `STATX_ATTR_VERITY`.
- `sysdeps/unix/sysv/linux/bits/fcntl-linux.h`:
  - Introduces `RWH_WRITE_LIFE_NOT_SET` and renames from `RWF_WRITE_LIFE_NOT_SET`.
- Time/y2038 internal interfaces (`include/time.h` + Linux sysdeps):
  - New/declared internal APIs and helpers such as `__settimeofday64`, `__timespec_get64`, `__sched_rr_get_interval64`, `__timerfd_gettime64`, `__timerfd_settime64`.
  - Adds `struct __timeval64`, `__suseconds64_t`, and conversion helpers (`valid_timeval_to_timeval64`, `valid_timeval64_to_timeval`, `timeval64_to_timespec64`, `timespec64_to_timeval64`), with later alpha-specific renames for compatibility helpers.
- `support/xunistd.h` + `support/xlstat.c`:
  - Adds `xlstat` helper.

### Build/configuration surface
- `elf/Makefile`:
  - Introduces/uses `rtld-stubbed-symbols` mechanism.
- Linux syscall framework refactor:
  - `sysdeps/unix/sysv/linux/sysdep.h` centralizes `INLINE_SYSCALL`, `INTERNAL_SYSCALL_DECL`, `INTERNAL_SYSCALL_ERROR_P`, `INTERNAL_SYSCALL_ERRNO` with per-arch removals/overrides.
- Many `Makefile` test moves from `nptl` to `sysdeps/pthread` for shared pthread test coverage.
- `scripts/check-installed-headers.sh` uses `-finput-charset=ascii`.
- `scripts/build-many-glibcs.py` kernel/binutils/gdbserver updates.

### ABI/version/control-list data
- Numerous `*.abilist` and `localplt.data` changes, notably due to rtld malloc symbol export behavior and HTL symbol visibility/private moves.
- `htl/Versions` and `elf/Versions` adjusted for symbol set changes.
- Linux syscall name/number data updates (`syscall-names.list`, `arch-syscall.h` with `__NR_clone3`).

## Control Flow and Behavioral Changes

### Dynamic loader memory allocation path hardening
- Loader no longer exports `free/calloc/malloc/realloc` directly from `ld.so`.
- Control flow in loader initialization now routes allocation through dedicated rtld allocator glue and late symbol lookup (`lookup_malloc_symbol`, `__rtld_malloc_init_real`, etc.).
- `dl-lookup`, `dl-minimal`, `rtld.c`, and symbol version string helpers are coordinated to avoid public allocator symbol exposure from the loader.

### Linux syscall execution path consolidation
- Architecture-local syscall macros are removed/normalized in many headers (aarch64, alpha, arm, csky, hppa, i386, ia64, m68k, microblaze, mips, nios2, powerpc, riscv, s390, sh, sparc, x86_64).
- Common behavior moves toward centralized Linux kABI-compatible error/return handling.
- Additional per-arch fixes avoid argument-register clobbering in inlined syscall wrappers (riscv, microblaze, sparc, mips).

### Hurd/HTL pthread and C11 threading behavior changes
- Large migration of pthread and C11 threads tests/implementation from `nptl` to `sysdeps/pthread`, enabling shared coverage between thread backends.
- HTL adds/adjusts cancellation handling paths (`__pthread_testcancel`, cancellation-point support in libc paths, nanosleep cancellation point).
- Semaphore/condition/barrier/rwlock behavior corrected in HTL (interruptibility, waiter checks, one-thread barrier behavior, busy/destroy semantics, self-join deadlock return).
- Spin-lock behavior and inline exposure adjusted (move away from public-header inline leakage; add dedicated wait helper and stronger spinning semantics).

### Resolver behavior and race handling
- `resolv` changes include file-change detection metadata capture and use of new internal `file_change_detection.h`.
- `__resolv_conf_get_current` / `__resolv_conf_load` path updated to prevent race/leak scenarios (including ABA race and fd leak fixes).

### Filesystem permission behavior
- Linux `fchmodat` path gains O_PATH-based emulation for `AT_SYMLINK_NOFOLLOW`; `lchmod` implemented via `fchmodat`.
- Associated tests (`io/tst-lchmod`, `linux/tst-o_path-locks`) validate behavior.

## Key Dependencies and Coupling

- Strong coupling between:
  - `elf/*` internals, symbol versioning machinery, and rtld allocator bootstrap behavior.
  - Generic Linux syscall core header and all arch-specific `sysdep.h` implementations.
  - HTL private pthread internals (`sysdeps/htl/pthreadP.h`, `sysdeps/mach/hurd/htl/*`) and shared `sysdeps/pthread` test/implementation layout.
  - NSS module implementations and the new central declaration pattern in `nss/nss.h`.
  - Resolver config cache logic and common file-change detection utility header.
- Kernel-interface dependency updates visible in constants/syscalls for Linux 5.5-era interfaces.

## Risks and Regression Surface

- Loader allocator refactor risk:
  - Early-init allocation or symbol-resolution order bugs can break startup in subtle ways.
  - ABI/export list drift across architectures (`ld.abilist` / `localplt.data`) may cause platform-specific regressions.
- Syscall macro consolidation risk:
  - Cross-architecture inline asm constraints, error-path conventions, and register preservation differences can introduce hard-to-detect runtime bugs.
- HTL behavioral churn risk:
  - Extensive concurrent primitive behavior changes (mutex/cond/sem/barrier/rwlock/cancellation) can create deadlocks, missed wakeups, or cancellation-state edge regressions.
- NSS declaration migration risk:
  - Function-pointer typing/name refactors may expose module loading/runtime dispatch mismatches.
- y2038 internal API expansion risk:
  - Conversion helper naming transitions (especially alpha compatibility paths) may cause compatibility regressions if mixed old/new helper usage remains.

## Unresolved Cross-Chunk References

- Start-of-chunk truncation:
  - The very first visible lines are continuation fragments from an earlier entry (wchar scanf declaration conditions and redirects), so full intent/files for that commit require previous chunk(s).
- High-volume “Suppressing diff as too many files differ” entry:
  - `linux: Remove INTERNAL_SYSCALL_DECL` notes broad changes without per-file list in this chunk; full impact requires full commit diff or surrounding context.
- Broad test-move series:
  - Many entries move files between `nptl` and `sysdeps/pthread`; exact final ownership and any residual backend-specific exceptions require earlier chunks or tree inspection beyond this byte-range-only log analysis.

## Notable Themes in This Chunk

- `ld.so` symbol visibility hardening around memory allocators.
- Major Linux syscall ABI/mechanics cleanup across most supported architectures.
- Large HTL maturity push (correctness, cancellation semantics, API hygiene, test portability).
- NSS module API declaration unification.
- y2038 incremental internal API rollout and compat helper normalization.
