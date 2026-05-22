# Chunk Research Report

- Worker slot: 24
- Chunk id: `chunk-238e26ceed92-00001-of-00007`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.19`
- Byte range: `0-262144`
- Coverage note: This chunk starts at file beginning (2019-10-11 entries) and ends mid-entry on 2019-03-01 (`sysdeps/ieee754/ldbl-opt/Versions ... __nldbl_err...`).

## 1) What this chunk is
This is a historical glibc changelog segment (roughly 2019-03-01 through 2019-10-11, newest-first in this slice). It records source edits, symbol version changes, tests, and build-system updates across many architectures.

The content is metadata about code changes, not the code itself. Therefore “control flow” and “dependencies” below are inferred from described edits.

## 2) High-level subsystem footprint in this chunk
Observed dominant touched areas (counted from bullet entries in this chunk):

- `sysdeps/*` (largest by far; architecture/syscall/kernel-ABI specific work)
- `nptl/*` (threading APIs and internals)
- `localedata/*` (locale and Unicode data)
- `benchtests/*` (benchmark infra and inputs)
- `elf/*`, `support/*`, `include/*`, `time/*`, `rt/*`, `login/*`, `misc/*`, `resolv/*`, `libio/*`, `math/*`

Implication: this chunk is heavily ABI/syscall/threading focused, with substantial parallel work in locale data and benchmark infrastructure.

## 3) Visible APIs / ABI / externally observable behavior

### 3.1 New or newly exported interfaces
- `pthread_mutex_clocklock` added (GLIBC_2.30 in `libpthread` abilists).
- `pthread_rwlock_clockrdlock` and `pthread_rwlock_clockwrlock` added (GLIBC_2.30 `libpthread`).
- `pthread_cond_clockwait` added (GLIBC_2.30 `libpthread`).
- `sem_clockwait` added (GLIBC_2.30 `libpthread`).
- `tgkill` exported on Linux (`sysdeps/unix/sysv/linux/Versions (GLIBC_2.30)` and corresponding `libc.abilist` updates).
- `twalk_r` added and exported from `misc/Versions (2.30)`; private entry `__twalk_r` exported in `GLIBC_PRIVATE`.
- `bits/dirent_ext.h` introduced and included by `dirent.h` (header-surface expansion).
- `bits/signal_ext.h` introduced and included by `signal.h` (header-surface expansion for `tgkill`).

### 3.2 ABI movement and symbol version reshaping
- Clock functions moved from `librt` to `libc` symbol ownership/version mapping:
  - `clock_getres`, `clock_gettime`, `clock_settime`, `clock_getcpuclockid`, `clock_nanosleep`
  - `rt/Versions` clock stanzas removed; `time/Versions` updated.
  - Arch-specific `librt.abilist` entries removed; corresponding `libc.abilist` entries added.
- Multiple `nptl/Versions` + `libpthread.abilist` cleanups/remappings (including `vfork`/`__vfork` handling and removal of some compat forward definitions).
- Linux SysV IPC compatibility handling for affected big-endian/arch combinations:
  - New `__msgctl_mode16` symbol and related `DEFAULT_VERSION` handling under `__ASSUME_SYSVIPC_BROKEN_MODE_T`.

### 3.3 Feature-test macro surface
- `_ISOC2X_SOURCE` introduced in `include/features.h`, with derived behavior through `__GLIBC_USE_ISOC2X` and `__USE_ISOC95/99/11` interplay.
- `string.h` declarations (`memccpy`, `strdup`, `strndup`) adjusted for `__GLIBC_USE (ISOC2X)`.

### 3.4 User-visible behavior/documentation updates
- `copy_file_range` emulation removed; fallback behavior adjusted and manual changed to document `ENOSYS` expectations.
- `manual/threads.texi`, `manual/signal.texi`, `manual/search.texi`, `manual/llio.texi` updated for added or changed interfaces/semantics.

## 4) Configuration, build-system, and generated-data changes

### 4.1 Build/config machinery
- New/updated `preconfigure.ac` and `Implies` files for endianness/machine splitting (`arm`, `microblaze`, `sh`), plus corresponding abilist path reorganizations (`be`/`le`).
- `Makefile` changes across `nptl`, `time`, `rt`, `benchtests`, `sysdeps/*`, `signal`, `dirent`, etc. to add/remove tests, headers, and routines.
- Header installation checks adjusted, including Fortran header treatment and skipped checks.

### 4.2 Kernel/feature assumption macros
- New/changed assumptions in `kernel-features.h` variants:
  - `__ASSUME_SYSVIPC_BROKEN_MODE_T`
  - `__ASSUME_TIME64_SYSCALLS`
  - `__ASSUME_COPY_FILE_RANGE` logic changes
  - `__ASSUME_FUTEX_CLOCK_REALTIME` removed in one sequence (assume support)
  - `__ASSUME_STATX` and `__ASSUME_STATFS64` handling adjustments
- VDSO-related macro definition centralization/normalization (`HAVE_CLOCK_GETTIME_VSYSCALL`, `HAVE_GETTIMEOFDAY_VSYSCALL`, etc.) across arches.

### 4.3 Locale/unicode data assets
- Unicode data bumped to 12.0.0 in generator inputs.
- Regenerated locale/charmap artifacts (`UTF-8`, `i18n_ctype`, transliteration locales, etc.).
- Locale-specific fixes (e.g., `ja_JP` Taisho era offset bug fix).

### 4.4 Benchmark/test data and infra
- Many new benchmark input corpora (`logb*`, `hypot`, `isnan`/`isinf`/`isfinite`, etc.).
- Iteration/timing policy retuning for benchmark stability/throughput.
- Tests added for new APIs and ABI transitions (`tst-*` across nptl, sysdeps, elf, libio, login, iconv).

## 5) Control-flow and logic changes (inferred from change descriptions)

### 5.1 Thread wait paths generalized by `clockid`
Core NPTL wait-path control flow was generalized from fixed `CLOCK_REALTIME` to parameterized clock selection:
- timed lock/wait helpers renamed/refactored (`lll_timedlock` -> `lll_clocklock`)
- full rwlock/cond/semaphore slow paths accept clock selector
- wrappers preserve legacy behavior by passing `CLOCK_REALTIME`
- new APIs validate unsupported clocks and fail with `EINVAL`

This indicates a layered flow:
1. public API wrapper validates clock
2. wrapper forwards into common/internal timed path with explicit clock
3. futex waits consume chosen clock in lower-level helper

### 5.2 Runtime fallback path simplification/removal
- `copy_file_range` path removed emulation branch and compatibility test files.
- resulting control flow for generic path emphasizes direct syscall behavior (including `ENOSYS`) rather than internal emulation search logic.

### 5.3 Symbol-routing flow changes
- Clock function ownership transition (`librt` -> `libc`) implies dynamic linker/runtime symbol resolution paths changed via version scripts and abilists rather than call-site algorithm changes.

### 5.4 VDSO dispatch setup consolidation
- Multiple arch headers now define VDSO capability macros in a more normalized way; runtime dispatch likely depends on these defines to select fast-path vs syscall.

## 6) Dependencies and coupling observed

### 6.1 Kernel ABI dependencies
Strong dependence on Linux kernel capabilities and syscall ABI details:
- SysV IPC ABI quirks by arch/endian.
- `time64`, `statx`, `copy_file_range`, VDSO symbol availability.
- per-arch `kernel-features.h` policy controls compile/runtime assumptions.

### 6.2 Architecture-specific coupling
Many changes require synchronized updates across numerous arch directories:
- `libpthread.abilist`, `libc.abilist`, sometimes split by endian/profile.
- low-level lock implementations (`x86`, `s390`, `powerpc`, `sparc`, etc.).
- risk of skew if one arch misses update.

### 6.3 Build+test dependency web
Feature changes are coupled to:
- `Versions` scripts,
- abilist baselines,
- test additions/adaptations,
- manual updates.

The chunk repeatedly shows these bundles changing together, indicating glibc’s strict ABI/test/documentation synchronization practice.

## 7) Risk assessment (from this chunk only)

### 7.1 ABI regression risk
High:
- Many version-script and abilist mass-edits (`libpthread`, `libc`, `librt`) across architectures.
- Symbol migration and compatibility aliasing are historically fragile if one mapping is inconsistent.

### 7.2 Cross-arch divergence risk
High:
- Extensive repetitive per-arch updates create opportunity for omission or mismatch.
- Endian-specific path splits (`arm`, `sh`, `microblaze`) increase matrix complexity.

### 7.3 Runtime semantic drift risk
Medium-High:
- Wait APIs now accept multiple clocks; timeout semantics and validation behavior changed.
- Removal of compatibility/emulation paths (`copy_file_range`) changes behavior on older kernels.

### 7.4 Tooling/generated artifact risk
Medium:
- Regenerated locale/Unicode and ulps files can hide accidental diffs if generation environment is inconsistent.
- Benchmark retuning can affect trend comparability between revisions.

### 7.5 Documentation mismatch risk
Medium:
- Multiple manual updates accompany behavior changes; if later chunks modify code without doc follow-up, drift is possible.

## 8) Notable bug references in this chunk
A large number of Bugzilla references are present (dozens). Recurrent/high-visibility IDs in this chunk include:
- `BZ #19767` (appears multiple times)
- `BZ #24900`, `#24583`, `#24677`, `#24794`, `#23996`, `#24652`, `#24614`, `#24293`, `#24372`, etc.

Use bug IDs to reconstruct intent when corresponding code chunks are reviewed.

## 9) Unresolved / cross-chunk references

Because this is chunk `1/7`, several items are incomplete or require continuation in later chunks:

1. Final entry is truncated mid-line:
   - `2019-03-01 ... sysdeps/ieee754/ldbl-opt/Versions (libc): Add __nldbl_error, and __nldbl_err...`
   - Completion and any related file list/symbol details must be read from chunk `00002-of-00007`.

2. Some large migration series likely continue outside this chunk boundary:
   - `libpthread` forward removals and abilist reshapes,
   - `clock_*` symbol migration sequences,
   - powerpc math assembly-to-C transitions,
   - locale/Unicode regeneration chains.

3. Changelog lines often say “Likewise” and rely on previous bullet context; when a sequence spans chunk boundary, exact per-file impact may require adjacent chunk(s).

4. This chunk does not contain implementation bodies, only change summaries. Code-level verification of edge-case behavior depends on source files outside the changelog.

## 10) Quick index of especially significant themes in this chunk
- Linux SysV IPC ABI compatibility normalization (`bits/ipc-perm.h`, mode16 handling).
- Time/clock API and symbol ownership migration (`librt` -> `libc`).
- New clock-aware POSIX-proposed thread/semaphore APIs (`*_clock*wait/lock`).
- New Linux exported interface `tgkill`.
- New tree-walk API `twalk_r`.
- Feature-test macro evolution toward C2X (`_ISOC2X_SOURCE`).
- Copy-file-range behavior simplification (emulation removal, ENOSYS handling).
- Broad arch refactoring, abilist churn, and benchmark/locale data updates.

