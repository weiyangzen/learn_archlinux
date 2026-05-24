# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.29

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.29`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.29/chunk-24af2e3557d1-00001-of-00002_research.md` |
| 2 | 262144-484959 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.29/chunk-24af2e3557d1-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-24af2e3557d1-00001-of-00002`

# Chunk Research Report

- Worker slot: 12
- Chunk id: `chunk-24af2e3557d1-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.29`
- Byte range analyzed: `0-262144` (only)
- Output: `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.29/chunk-24af2e3557d1-00001-of-00002_research.md`

## 1) Scope and Boundary

This chunk is a historical glibc ChangeLog slice (metadata, not implementation bodies). It captures commit-level changes and symbol/file touch lists.

Boundary observed within this exact byte range:
- First visible entry: `2024-07-21`.
- Last visible entry begins at `2024-04-02` and is truncated mid-entry.
- The chunk ends in the middle of a symbol condition token (`[__USE_TIME64_REDIRE...`), so at least one commit record is incomplete and continues in chunk 2.

Quick quantitative context from this chunk:
- Approximate commits visible: `309`.
- Approximate lines in extracted range: `6351`.
- High concentration areas: `sysdeps/*`, `math/*`, `elf/*`, `manual/*`, `nscd/*`, `io/*`.

## 2) High-Level Change Themes

Major themes present in this range:
- 2.40 release prep and packaging metadata refresh (`version.h`, `include/features.h`, `NEWS`, `INSTALL`, po updates).
- Time64 redirect refactoring in headers/macros (`__USE_TIME_BITS64` to `__USE_TIME64_REDIRECTS`-gated declarations across many APIs and arch headers).
- Dynamic loader/platform capability cleanup (removal of legacy HWCAP/platform-string machinery and related tunables behavior changes).
- Security fixes/advisories (multiple CVEs, especially nscd netgroup and iconv ISO-2022-CN-EXT).
- Linux interface sync/extension (epoll ioctls, PIDFD constants, hugetlb constants, `RWF_NOAPPEND`, AArch64 hwcap2 constants).
- New math/C23 function surface and libm test expansions.
- Arch-specific runtime/IFUNC/TLS correctness/perf adjustments across x86, aarch64, loongarch, riscv, powerpc, s390, arm, etc.

## 3) Visible APIs, Config, and Data Surfaces

## 3.1 Public/user-visible API and constant surfaces

Directly visible additions/changes include:
- Hurd pthread naming APIs:
  - `pthread_getname_np` (GNU surface)
  - `pthread_setname_np` (GNU surface)
  - Touched in `sysdeps/htl/pthread.h`, `htl/Versions`, and Hurd `libpthread.abilist`.
- Linux epoll ioctl surface:
  - `epoll_params` type
  - `EPOLL_IOC_TYPE`, `EPIOCSPARAMS`, `EPIOCGPARAMS`
  - in `sysdeps/unix/sysv/linux/sys/epoll.h` plus new test.
- Linux pidfd constants update (`sys/pidfd.h`):
  - `PIDFD_THREAD`
  - `PIDFD_SIGNAL_THREAD`
  - `PIDFD_SIGNAL_THREAD_GROUP`
  - `PIDFD_SIGNAL_PROCESS_GROUP`
- Linux hugetlb/shm constants:
  - `MAP_HUGE_*` family (`16KB` through `16GB` variants)
  - `SHM_HUGE_SHIFT`, `SHM_HUGE_MASK`, and `SHM_HUGE_*` family.
- Linux `uio` flags:
  - `RWF_NOAPPEND` in `bits/uio-ext.h` plus tests/docs.
- AArch64 hardware capability constants:
  - multiple new `HWCAP2_*` constants in `bits/hwcap.h`.

## 3.2 libc function surface evolution (math/C23)

C23 math-related function exposure was expanded in this chunk, with `math/Versions`, headers, templates, tests, and docs updated:
- `exp2m1`, `exp10m1`
- `log10p1`
- `logp1` (C23 surface expansion beyond existing `log1p` family)
- `log2p1`

These entries indicate exported-symbol/version-map and conformance-surface growth.

## 3.3 ABI/versioning/configuration surfaces

- Version bump to 2.40 is visible:
  - `__GLIBC_MINOR__`, `RELEASE`, `VERSION` updated.
- Frequent `Versions` / `abilist` touch points across subsystems and architectures indicate ABI map maintenance and symbol-set synchronization.
- Configure/build toggles surfaced:
  - `--disable-static-c++-tests`
  - `--disable-static-c++-link-check`
  - autoconf migration to 2.72
  - build-many-glibcs variant updates.

## 3.4 Security/advisory data surfaces

Advisory and CVE tracking appears as first-class data in this range:
- New/updated advisory artifacts (`GLIBC-SA-2024-0004` through `0008` in this span).
- CVEs explicitly documented/fixed in this chunk include:
  - `CVE-2024-2961` (iconv ISO-2022-CN-EXT out-of-bounds write)
  - `CVE-2024-33599`
  - `CVE-2024-33600`
  - `CVE-2024-33601`
  - `CVE-2024-33602`
- `NEWS` received advisory and resolved-bugs list updates.

## 4) Control Flow and Behavioral Changes (Inferred from entries)

Because this file is a ChangeLog, control-flow notes are inferred from symbol/function change annotations.

- `sysdeps/unix/sysv/linux/spawni.c::__spawnix`
  - Leak fix path for failed `execve` in `pidfd_spawn/pidfd_spawnp` flow (`BZ 31695`), indicating cleanup/fd-lifecycle correction in error path.
- `sysdeps/unix/sysv/linux/pidfd_getpid.c::parse_fdinfo`
  - Pointer-advance bug fix indicates parsing-state correctness change for procfs fdinfo parsing.
- `libio` list management (`_IO_list_all`)
  - Switch to doubly-linked list and corresponding link/unlink logic updates indicate iteration/removal behavior changes and potential robustness improvements.
- Tunables parsing path in loader (`elf/dl-tunables.c`)
  - Changes around `parse_tunables_string`/`parse_tunables` and secure-mode interactions imply altered initialization/validation flow.
- Time64 declaration-routing behavior
  - Large-scale conditional switch from `__USE_TIME_BITS64` condition checks toward `__USE_TIME64_REDIRECTS` in headers changes compile-time control flow for redirected declarations, including socket, stat, poll/select, pthread timed APIs, timerfd/timex/epoll interfaces, etc.
- nscd netgroup handling
  - Multiple CVE fixes imply modified response buffering, not-found handling, and crash/overflow avoidance in netgroup cache paths.

## 5) Dependency and Coupling Signals

- Kernel UAPI coupling:
  - Repeated synchronization with Linux constants/interfaces (`pidfd`, epoll ioctls, hugetlb encodings, AArch64 hwcap2, uio flags).
- Architecture matrix coupling:
  - Extensive `sysdeps` changes across many arches imply strong cross-arch dependency and testing burden.
- Dynamic loader coupling:
  - HWCAP/platform-string removal and tunables handling changes couple runtime feature selection, diagnostics, and compatibility expectations.
- Toolchain/build coupling:
  - Autoconf update and static-test/link-check options indicate sensitivity to build environment and distro tooling.
- Security process coupling:
  - Advisory files and NEWS integration tie source tree changes to downstream vulnerability communication pipelines.

## 6) Risks and Maintenance Signals

- High blast radius header churn (time64 redirects):
  - Wide declaration-guard rewiring across libc headers and arch-specific bits increases risk of subtle ABI/API mismatch, redirect mistakes, or conditional compilation regressions.
- Loader feature-detection/tunable risk:
  - Removing legacy HWCAP/platform mechanisms and adjusting tunables parsing can affect startup behavior, CPU capability selection, and diagnostic output.
- Security-sensitive subsystems:
  - nscd and iconv fixes target memory safety and null-pointer paths; regressions here have security impact.
- Error-path resource handling:
  - `pidfd_spawn/pidfd_spawnp` leak fix highlights prior fragility in failure-path cleanup.
- Cross-arch regression risk:
  - Numerous architecture-specific IFUNC/perf/TLS/ULP changes are difficult to validate uniformly.

## 7) Unresolved Cross-Chunk References

Items that cannot be fully resolved in this chunk alone:
- The final commit entry (`2024-04-02`, “Always define __USE_TIME_BITS64 when 64 bit time_t is used”) is truncated mid-symbol condition and continues in chunk 2.
- Full impacted symbol/file list for that last entry is incomplete due to truncation.
- Any downstream commits older than the truncation boundary are outside this byte range.

## 8) Notes for Final Per-File Merge (Not Produced Here)

For eventual aggregation with chunk 2:
- Treat this chunk as a dense interface-transition window focused on:
  - time64 redirect declaration model migration,
  - loader/tunables/hwcap cleanup,
  - security/advisory updates,
  - C23 math interface expansion.
- Resolve the truncated `2024-04-02` entry from chunk 2 before drawing final conclusions on time64 migration completeness.

### Chunk 2: `chunk-24af2e3557d1-00002-of-00002`

# Chunk Research Report

- Worker slot: 16
- Chunk id: `chunk-24af2e3557d1-00002-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.29`
- Byte range: `262144-484959` (ends at file EOF)
- Line span within extracted chunk: 4029 lines
- Temporal coverage visible in this chunk: `2024-04-01` back to `2024-01-31`
- Important boundary note: chunk starts mid-entry (first visible token is a truncated line ending in `...CT_NTH](ntp_gettime): New.`), so leading context is in the previous chunk.

## 1) What This Chunk Contains

This is a dense glibc ChangeLog segment covering late glibc 2.39 stabilization and opening of 2.40 development. It includes:

- Large header/API redirection refactors (notably time64 redirect macro transition).
- Broad C2X -> C23 naming transition across headers/tests.
- Architecture-specific runtime/ifunc/tlsdesc changes (x86/x86_64, riscv, powerpc, aarch64, arm, s390, mips, hurd/htl).
- Multiple new syscall/ABI constants synced with Linux 6.7/6.8.
- Fortify + clang diagnostics/pattern changes.
- Test/benchmark additions and reorganizations.
- Release bookkeeping (`Open master branch for glibc 2.40 development`, NEWS/version updates).

## 2) Visible APIs, Config, and Data Changes

## 2.1 Public/API-facing headers and symbol redirections

Major visible API work in this chunk:

- Time and SysV IPC declarations are migrated from `__USE_TIME_BITS64`-conditioned forms to `__USE_TIME64_REDIRECTS`-conditioned forms.
- Affected user-visible declarations include (as listed in changelog lines):
  - `msgctl`, `semctl`, `semtimedop`, `shmctl`
  - `time_t` related types and time APIs (`time`, `difftime`, `mktime`, `gmtime`, `localtime`, `ctime`, `ctime_r`, `timegm`, `timelocal`, `timespec_get`, `timespec_getres`, POSIX clock/timer calls, `nanosleep`, `clock_nanosleep`, `gettimeofday`, `settimeofday`, `adjtime`, etc.)
- Files include `sysvipc/sys/{msg.h,sem.h,shm.h}`, `time/time.h`, `time/sys/time.h`, `time/bits/types/*`, and x86 stat/semid structs.

Interpretation from visible lines: this is primarily declaration/redirect plumbing, not introduction of brand-new user APIs.

## 2.2 C language standard rename propagation

Large tree-wide rename from C2X wording to C23 wording:

- Guard macros and feature names changed across headers/tests (examples visible):
  - `__GLIBC_USE (ISOC2X)` -> `__GLIBC_USE (ISOC23)` usage paths
  - `__GLIBC_USE (C2X_STRTOL)` -> `__GLIBC_USE (C23_STRTOL)`
  - IEC 60559 C2X extension guards mirrored in C23 forms
- Test files and makefile targets renamed from `*-c2x*` / `*-gnu2x*` toward `*-c23*` / `*-gnu23*` naming.

## 2.3 New constants and syscall surface updates

Visible kernel interface sync updates:

- Linux 6.8 syscall constants: `__NR_listmount`, `__NR_statmount`, `__NR_lsm_get_self_attr`, `__NR_lsm_set_self_attr`, `__NR_lsm_list_modules` across many arch syscall header lists.
- `STATX_MNT_ID_UNIQUE` added in `bits/statx-generic.h`.
- `SOL_VSOCK` added in `bits/socket.h`.
- New AArch64 HWCAP2 flags (e.g., `HWCAP2_SVE_B16B16`, `HWCAP2_LRCPC3`, `HWCAP2_LSE128`).
- LoongArch relocation constants expanded (`R_LARCH_*` entries 110-126 range indicated by commit message).

## 2.4 Dynamic loader/tunables/rtld related interface data

- New tunable support path for `glibc.rtld.enable_secure` (NEWS + tunables docs/tests).
- TLS descriptor and runtime-loader internal interfaces adjusted across x86/x86_64/arm/aarch64 and test matrices.
- PowerPC internal capability plumbing expands with `_dl_hwcap3`, `_dl_hwcap4` and related diagnostics/procinfo changes.

## 2.5 New files (selected high-impact groups)

Visible new files include:

- RISC-V hwprobe + memcpy/ifunc plumbing files (`hwprobe.c`, `sys/hwprobe.h`, new memcpy variants).
- TLS descriptor test assets (`elf/tst-gnu2-tls2*`, x86_64 AMX variants, arch-specific support headers).
- Hurd x86_64 context implementation files (`getcontext/setcontext/makecontext/swapcontext` etc.).
- Soft-fp “brain” format support files.
- x86_64 AVX scalar libm routine assembly implementations.
- Many benchmark input datasets for rounding-function benchtests.

## 3) Control Flow and Behavioral Changes (Inferred from Changelog Entries)

Because this source is ChangeLog prose (not code body), control-flow findings are inferential but explicit in entry summaries:

- Ifunc dispatch/control paths changed on several architectures:
  - x86_64: removal of AVX512 `strstr` implementation path and related selector/list updates.
  - powerpc: removal of power7/power8 optimized `strstr/strcasestr` paths from ifunc selection lists.
  - riscv: introduction of alignment-ignorant memcpy + hwprobe-assisted selection and multi-argument ifunc resolver support.
- Runtime loader path adjustments:
  - `dl-tlsdesc` register save/restore behavior changed for caller-saved register safety and AMX/APX related state handling.
  - static-PIE and relocation checks adjusted (RISC-V noted explicitly).
- Linux behavior changes:
  - `sched_getcpu` switched to unconditional rseq-area usage (per entry note, bug 31479).
  - `prctl` wrapper behavior changed in arch-specific paths.
- Hurd/HTL control changes:
  - TLS DTV-at-TP support work.
  - stack allocation and executable-page assumptions revised.
  - internal signal helpers moved/reshaped.

## 4) Dependencies and Coupling Observed

Strong coupling patterns in this chunk:

- Header macro ecosystem dependency:
  - Extensive reliance on feature-test/redirect macros (`__USE_TIME64_REDIRECTS`, `__REDIRECT_NTH`, `__GLIBC_USE(...)`, fortify/clang predicates).
- Kernel/glibc synchronization dependency:
  - Syscall number tables, hwcaps, stat/socket constants track Linux 6.7/6.8 definitions.
- Architecture-specific ABI/runtime dependencies:
  - TLS descriptor trampoline behavior tied to ISA-specific register/state rules (x86/x86_64/arm).
  - RISC-V hwprobe usage depends on vDSO/syscall wiring and resolver conventions.
  - PowerPC capabilities data path now depends on HWCAP3/4 propagation in loader internals.
- Test infrastructure dependency:
  - Many behavior changes are coupled to newly added or renamed tests/bench inputs.

## 5) Risk Assessment

## 5.1 High risk areas

- Time64 redirect refactor breadth:
  - Very wide declaration matrix changes across time/sysvipc headers raise risk of subtle ABI declaration mismatch under specific macro combinations.
- Loader + tlsdesc assembly changes:
  - Register preservation/state-save changes are correctness-critical and architecture-sensitive; regressions can be rare but severe.
- Ifunc path removals/reselections:
  - Removing optimized variants (x86 AVX512 strstr, powerpc power7/8 strstr/strcasestr) risks performance regressions or unexpected dispatch behavior.

## 5.2 Medium risk areas

- C2X -> C23 guard migration:
  - Risk of build/test skew where old/new macro combinations coexist.
- New kernel constants/syscalls:
  - Low functional risk by itself, but potential mismatch if consumers assume older kernel/header baselines.
- Fortify+clang diagnostics updates:
  - Can alter warning/error surfaces and compile-time behavior for fortified wrappers.

## 5.3 Lower risk but notable

- Locale/manual/Makefile formatting and script cleanup changes are mostly maintenance-level.

## 6) Unresolved Cross-Chunk References

- Start-of-chunk truncation:
  - First lines are cut into an existing entry (begins at `...CT_NTH](ntp_gettime): New.`), missing date/author/commit subject and potentially additional preceding modified files/symbols.
  - To fully reconstruct that change set, reference previous chunk (`chunk-24af2e3557d1-00001-of-00002`).
- End-of-chunk status:
  - Chunk ends exactly at file EOF (`484959`), so no forward continuation is missing.

## 7) Practical Takeaways for Repository Research

- This chunk is primarily a high-churn integration window spanning:
  - Time64 declaration plumbing,
  - C23 terminology migration,
  - architecture runtime dispatch/loader correctness updates,
  - kernel interface refreshes.
- Any downstream analysis should prioritize verification matrices by:
  - feature macro combinations,
  - architecture (x86/x86_64/riscv/powerpc/arm/aarch64/hurd/s390/mips),
  - loader/tlsdesc execution paths,
  - renamed C23 test targets.
