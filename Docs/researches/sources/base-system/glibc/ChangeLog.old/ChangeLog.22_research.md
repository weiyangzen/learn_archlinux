# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.22

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.22`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.22/chunk-d5b9105e2a1f-00001-of-00002_research.md` |
| 2 | 262144-488945 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.22/chunk-d5b9105e2a1f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d5b9105e2a1f-00001-of-00002`

# Chunk Research Report

- Worker slot: 16
- Chunk id: `chunk-d5b9105e2a1f-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.22`
- Byte range: `0-262144`
- Nature: historical changelog text (metadata), not implementation source code

## Scope And Boundary Validation

- Extracted exactly `262144` bytes and `7191` decoded lines from the requested byte interval.
- First entry date in chunk: `2021-01-29`; last started entry date in chunk: `2020-11-05`.
- Parsed commit-bearing changelog entries: `325`.
- Chunk ends mid-entry (hard boundary truncation detected): last visible line is an incomplete commit id (`COMMIT: 34`).

## What This Chunk Contains

- Time window covered in visible text: `2021-01-29` down to `2020-11-05` (reverse chronological).
- High concentration of glibc 2.33-era work around:
  - dynamic loader/hwcaps and `ld.so.cache` format/extensions,
  - x86 CET / IFUNC / CPU feature gating,
  - aarch64 memory tagging (MTE) and BTI startup/protection changes,
  - NSS/NSSwitch internal API refactors and reload behavior changes,
  - Hurd/HTL compatibility and initialization work,
  - compatibility symbol/versioning and legacy syscall wrapper cleanup (`xstat`/`fxstat`/`lxstat` families).

## Visible APIs, Config, And Data Surfaces

### API/Symbol-Level Mentions (from changelog symbol bullets)

- This file is not source code; API data below is inferred from changelog symbol lines such as `(symbol): Modified function.`
- Frequently mentioned symbols/macros include:
  - `__NTH` (52 mentions)
  - `weak_alias` (47 mentions)
  - `sysdep.h` (35 mentions)
  - `stddef.h` (29 mentions)
  - `errno.h` (29 mentions)
  - `__NR_process_madvise` (25 mentions)
  - `shlib-compat.h` (24 mentions)
  - `compat_symbol` (23 mentions)
  - `do_test` (21 mentions)
  - `THREAD_GSCOPE_WAIT` (19 mentions)
  - `libc_hidden_def` (18 mentions)
  - `strong_alias` (18 mentions)
  - `hidden_proto` (17 mentions)
  - `HAVE_INTERNAL_BRK_ADDR_SYMBOL` (15 mentions)
  - `print_version` (14 mentions)
  - `sys/types.h` (14 mentions)
  - `cthreads.h` (14 mentions)
  - `stdbool.h` (13 mentions)
  - `cpu_features` (13 mentions)
  - `libc_hidden_proto` (13 mentions)
- Conditional symbol references are common; examples include build/runtime guards and ABI compatibility macros:
  - `[! __ASSEMBLER__](THREAD_GSCOPE_WAIT)` (19 mentions)
  - `[! __ASSEMBLER__](HAVE_INTERNAL_BRK_ADDR_SYMBOL)` (14 mentions)
  - `[! _ISOMAC](libc_hidden_proto)` (12 mentions)
  - `[IS_IN (libpthread)](hidden_proto)` (9 mentions)
  - `[SHLIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_33)](compat_symbol)` (8 mentions)
  - `[SHLIB_COMPAT(libc, GLIBC_2_4, GLIBC_2_33)](compat_symbol)` (7 mentions)
  - `[SHLIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_33)](weak_alias)` (6 mentions)
  - `[SHLIB_COMPAT(libc, GLIBC_2_4, GLIBC_2_33)](__fxstatat64)` (6 mentions)
  - `[__USE_GNU](__NTH)` (5 mentions)
  - `[! EXTERNAL_MAP_FROM_FD](_dl_map_object_from_fd)` (5 mentions)
  - `[SHARED &&  USE_NSCD](define_traced_file)` (5 mentions)
  - `[! _LIBC](libc-config.h)` (4 mentions)
  - `[! USE_NSCD](libc_hidden_def)` (4 mentions)
  - `[SHLIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_33)](__fxstat)` (3 mentions)
  - `[LIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_33)](weak_alias)` (3 mentions)

### Config/Build/Data Surfaces

- Build/config touched: `configure`, `configure.ac`, `Makeconfig`, `Makerules`, `config.h.in`, multiple `Makefile`s.
- Loader/runtime config data touched: `ld.so.cache` structures/processing, `ld.so.conf` test fixtures, hwcaps subdir metadata.
- Translation/catalog data touched: many `po/*.po` plus `po/libc.pot` update.
- Test harness/config artifacts added/changed extensively (`*.root/*`, `*.script`, `*.run`, `.exp`, shell runners).

## Control-Flow And Behavioral Changes (Inferred)

- Changelog indicates control-flow affecting changes in startup and loader paths: static PIE relocation ordering, hidden visibility decisions, CET/BTI feature initialization, rtld behavior, NSS reload logic, and arch-specific startup assembly/C transitions.
- No executable control flow can be proven directly from this chunk alone because it is descriptive metadata; exact logic must be verified against referenced source files/commits.

## Dependency Signals

- Architecture dependencies are prominent: `x86`, `x86_64`, `aarch64`, `powerpc`, `s390`, `riscv`, `mips`, `ia64`, `alpha`, `hurd/mach` trees.
- Kernel/ABI coupling appears via mentions of:
  - ELF property notes and ISA-level markers,
  - syscall and thread-pointer details,
  - symbol version compatibility macros (`SHLIB_COMPAT`, `LIB_COMPAT`, `compat_symbol`, `weak_alias`).
- Test/container dependencies are implied by updates in `support/test-container.c` and many rootfs-like test fixtures.

## Quantitative Summary

- File-action bullets (`* path: ...`): `1374`
  - `Modified`: 1116
  - `New file`: 162
  - `Delete file`: 86
  - `Move to`: 10
- New files declared: `162`
- Deleted files declared: `86`
- Most touched top-level paths:
  - `sysdeps`: 710
  - `elf`: 119
  - `nptl`: 60
  - `nss`: 50
  - `hurd`: 41
  - `po`: 36
  - `include`: 29
  - `posix`: 28
  - `io`: 28
  - `math`: 25
  - `malloc`: 22
  - `support`: 19
- Most touched first-two-segment paths:
  - `sysdeps/unix`: 222
  - `sysdeps/mach`: 98
  - `sysdeps/x86`: 74
  - `sysdeps/aarch64`: 53
  - `sysdeps/ieee754`: 45
  - `sysdeps/powerpc`: 41
  - `sysdeps/x86_64`: 27
  - `sysdeps/generic`: 22
  - `sysdeps/nptl`: 21
  - `sysdeps/htl`: 20
  - `elf/Makefile`: 14
  - `NEWS`: 13

## Notable Risk Themes In This Chunk

- ABI compatibility risk: heavy use of symbol-version compatibility changes and removals/additions in compat wrappers may impact old binaries if regressions slip in.
- Loader/bootstrap risk: static PIE, CET/BTI, hwcaps, and ld cache format/path logic are early-process critical paths with high blast radius.
- Arch divergence risk: many architecture-specific edits increase risk of inconsistent behavior across targets.
- Security-sensitive areas touched: iconv/gconv conversion bounds/assertion fixes and CVE-related NEWS references indicate memory safety and parser correctness concerns.
- NSS configuration reload behavior changed; risk includes subtle environment-/filesystem-dependent regressions.

## Security And Bug Tracker Mentions (Visible)

- CVE references explicitly visible in this chunk include:
  - `CVE-2021-3326` (NEWS mention; ISO-2022-JP-3 assertion context).
  - `CVE-2019-25013` (NEWS update mention).
  - `CVE-2020-29562` (NEWS entry mention).
- Numerous `BZ #...`/`bug ...` references are embedded in summaries; these indicate bug-fix intent but do not include full root-cause details in this chunk.

## Unresolved Cross-Chunk References

- Final visible entry is cut at line 7191 with `COMMIT: 34`; summary and file/symbol changes continue in next chunk.
- Any entry whose full rationale depends on code diffs or commit content remains unresolved here; this chunk only carries changelog metadata.
- Duplicate/continued author header formatting appears in some entries (for example duplicated maintainer line), which may affect naive parsers and should be normalized only at merge stage.

## Constraints Followed

- No web/network research performed.
- Analysis restricted to requested byte range.
- Only chunk output document path was created/modified for this task.

### Chunk 2: `chunk-d5b9105e2a1f-00002-of-00002`

# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.22`
- Chunk id: `chunk-d5b9105e2a1f-00002-of-00002`
- Byte range analyzed: `262144-488945`
- Nature of content: historical changelog entries (not implementation bodies), primarily from `2020-08-04` through `2020-11-05`.

## What This Chunk Contains
- High-volume maintenance and refactoring activity across glibc subsystems (`sysdeps`, `nptl`, `time`, `elf`, `io`, `include`, `malloc`, `resolv`, `sysvipc`, `manual`).
- Strong concentration in:
  - Linux syscall wrapper refactors (`stat`/`xstat`/`fxstat`/`xmknod` families).
  - Y2038/time64 transitions.
  - Symbol versioning and compatibility symbol shims (`SHLIB_COMPAT`, `compat_symbol`).
  - Architecture-specific runtime/ifunc/cache changes (x86, aarch64, powerpc, s390, mips, csky, hurd).

## Visible APIs, Config, and Data Changes

### Public or quasi-public API surfaces mentioned
- Time/Y2038-related internal and exported interfaces:
  - `__time64`, `__fstatat64_time64`, `__stat64_time64`, `__lstat64_time64`, `__fstat64_time64`, `__wait3_time64`.
  - NPTL time64 helpers: `__pthread_mutex_clocklock64`, `__pthread_mutex_timedlock64`, `__futex_clock_wait_bitset64`.
- Directory and file APIs:
  - Added internal `__readdir_unlocked` on Linux path.
  - Reorganization of `readdir/readdir64/readdir_r/readdir64_r` implementation ownership under Linux sysdeps.
- Aux/vector and loader internals:
  - Added `__getauxval2` (internal helper).
- Legacy symbol management and compatibility entry points:
  - `ftime`, `vtimes`, `xmknod{,at}`, `{f,l,x}stat{,64}`, `fxstatat{,64}` moved/re-scoped through compat symbols.

### Headers/macros/config knobs touched
- Header structure shifts:
  - Widespread split/move of `bits/stat.h` content into per-arch `bits/struct_stat.h` variants.
- Compatibility/versioning macros heavily involved:
  - `SHLIB_COMPAT`, `compat_symbol`, `versioned_symbol`, `strong_alias`, `weak_alias`, hidden symbol macros.
- Time model guards:
  - `__TIMESIZE == 64` / `!= 64`, feature-guarded dual paths.
- Syscall constant updates:
  - Linux 5.8/5.9 additions including `__NR_faccessat2`, `__NR_close_range`, and RFC4884 recv error constants.
- Tunables and docs:
  - `elf/dl-tunables.list` wording update for `SXID_*`; x86 cache tunable behavior adjustments.

### ABI lists and symbol inventories
- Multiple `libc.abilist` updates (notably `riscv/rv32` and several ABIs) to align exported symbol expectations after wrapper/compat changes.

## Control Flow and Behavioral Changes (Inferred from Changelog Semantics)

Because this is changelog-only data, control flow is inferred from commit descriptions and function-level notes.

### Core flow refactors
- `stat` family flow consolidation:
  - Movement away from extensible wrapper entry points toward direct `fstatat`-centric implementations on Linux.
  - Follow-up disentangling between `fstatat` and legacy `fxstatat` paths.
- Time64 fallback routing:
  - Broad pattern of dual-path logic gated by `__TIMESIZE` and syscall availability assumptions.
  - Additional futex/pthread code paths introduced for 64-bit timeout handling.
- Directory stream flow migration:
  - POSIX generic dir operations moved into Linux-specific sysdeps, changing where `opendir/readdir/...` logic is sourced.
- Dynamic loader and resolver sequencing:
  - Resolver tests and support infrastructure adjusted for transaction ID collisions, response reordering, and deterministic test behavior.
  - Loader cache lookup logic unified for old/new formats in `dl-cache.c`.

### Architecture-driven behavior selection
- x86:
  - CPU feature/cache initialization moved around IFUNC relocation boundaries.
  - Cache/tunable processing restored/adjusted in follow-up entries.
- AArch64:
  - Variant PCS lazy binding support/tests and memcpy/memmove dispatch tuning for Neoverse N2/V1.

## Dependency and Coupling Signals

### Internal dependency clusters
- High coupling between:
  - `include/sys/stat.h` and many `sysdeps/unix/sysv/linux/*stat*` implementations.
  - `time` + `nptl` + `sysdeps/nptl/futex-*` for Y2038 correctness.
  - `elf` loader internals with architecture-specific CPU feature/cache discovery files.
- Test framework dependence expanded:
  - New/updated tests across `resolv`, `sysvipc`, `time`, `rt`, and `benchtests` indicate behavior-sensitive rewrites.

### External/kernel dependency alignment
- Kernel version tracking and syscall tables updated to Linux 5.8/5.9.
- New constants and syscall numbers imply synchronization with newer kernel UAPI expectations.

## Risks and Regression Hotspots

### 1) ABI compatibility regressions
- Very high risk area due to mass movement of legacy wrappers to compatibility symbols and broad `abilist` edits.
- Potential failure modes:
  - Missing symbol versions on specific ABIs.
  - Incorrect alias/version linkage for legacy applications.

### 2) Y2038/time64 behavioral divergence
- Dual 32/64-bit time flows create combinatorial edge cases.
- Potential failure modes:
  - Inconsistent errno behavior between fallback and native time64 syscalls.
  - Incorrect structure conversion at boundaries (`stat`/timeout/cancellation paths).

### 3) Arch-specific initialization ordering
- x86 IFUNC/cache initialization moves followed by corrective commits indicate fragile ordering dependencies.
- Potential failure modes:
  - Wrong threshold/tunable application early in process startup.
  - Divergent behavior static vs shared builds.

### 4) SysV IPC command/structure handling
- Multiple fixes around `IPC_INFO`, `SHM_INFO`, and invalid command returns (`EINVAL`) suggest prior semantic mismatches.
- Potential failure modes:
  - ABI-sized struct handling mismatches on x32/older kernels.

### 5) Resolver concurrency handling
- Transaction ID collision handling and response reordering support indicate race-sensitive code paths.
- Potential failure modes:
  - Intermittent DNS resolution errors under parallel query load.

## Notable Thematic Timeline Inside This Chunk
- `2020-08`: Base for glibc 2.33 development opens; early kernel 5.8 sync, faccessat2 adoption, mallinfo2 introduction/ABI work begins.
- `2020-09`: Heavy consolidation of stat/xstat/mknod internals, time64 migration broadens across nptl/syscalls.
- `2020-10`: Peak churn on compatibility-symbol moves, Y2038 conversions, stat header restructuring, sysvipc fixes, resolver parallelism tests.
- `2020-11`: Cleanup and targeted fixes (warnings/macros, iconv behavior, aarch64 variant PCS).

## Unresolved / Cross-Chunk References
- Start-of-chunk boundary is mid-stream:
  - First visible lines begin with a raw commit hash and `Remove __warndecl` entry details but without the full preceding dated header context.
  - This entry likely started in the previous chunk (`chunk-d5b9105e2a1f-00001-of-00002`).
- Several large refactor series are visible but semantically cumulative (e.g., stat/xstat and time64 migrations):
  - Full rationale and preconditions likely begin in earlier parts of `ChangeLog.22` or prior changelog files.
- As this is the final chunk (`00002-of-00002`), forward cross-chunk references are not expected within this file split.

## Research Constraints / Confidence
- Confidence is high for identifying impacted files, symbols, and refactor themes.
- Confidence is moderate for precise runtime behavior because implementation code is not in this chunk; control flow/risk assessments are inferred from changelog metadata and function-level notes.
