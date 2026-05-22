# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-f8f4587d1a8f-00002-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.16`
- Byte range analyzed: `262144-508396` (exact slice only)
- Nature of source: historical changelog entries (roughly 2004-12 through 2005-12 visible in this slice)

## 1) Chunk Boundaries and Integrity Notes

- The slice **starts in the middle of an entry** (`"g\n\tout of sysdeps/generic."` followed by many `Likewise.` lines). The opening date/author/context for that first partial entry is missing and must be resolved from the previous chunk.
- The slice ends cleanly at `See ChangeLog.15 for earlier changes.`
- Because this is a changelog, it describes changes but does not include full implementation code. Control-flow and risk conclusions are inferred from change descriptions.

## 2) High-Signal API Surface Changes Visible in This Chunk

### 2.1 *at-family and filesystem APIs (major ABI/API expansion)

- New/exported interfaces and wiring in multiple entries:
  - `openat`, `openat64`
  - `fstatat`, `fstatat64`, `__fxstatat`, `__fxstatat64`
  - `fchownat`, `unlinkat`, `renameat`, `futimesat`
  - `mkdirat`, `mkfifoat`, `mknodat`, `__xmknodat`
- Evidence:
  - `io/Makefile`, `io/Versions [GLIBC_2.4]`, `misc/Versions`, `stdio-common/Versions`, declaration headers (`io/fcntl.h`, `io/sys/stat.h`, `posix/unistd.h`, `time/sys/time.h`) and many new `sysdeps/...` implementation files.
- API contract adjustments:
  - `futimesat` behavior corrected for `FILE == NULL` and `FD` semantics.
  - `fstatat` declaration/prototype tweaks (`restrict`, `__const`, redirect/throw interactions).
  - `fstatat` fallback macroing for builds without `__REDIRECT_NTH`.

### 2.2 `fdopendir` introduction

- `fdopendir` was added and exported for `GLIBC_2.4`.
- `opendir` internals split via `__alloc_dir` with additional parameter controlling close-on-error behavior, enabling correct ownership semantics for `fdopendir`.

### 2.3 NSS/NIS/NIS+ behavior-visible fixes

- Multiple fixes in `nis/` and `nss/` components alter behavior in edge/error cases:
  - Netgroup lifecycle cleanup (`endnetgrent` handling and reuse logic)
  - YP/NIS call error translation (`do_ypcall_tr`), memory handling and parameter validation
  - NIS+ table-name helper refactoring/renaming and hidden symbol usage
  - `nss/function.def`: files backend host lookup updated to use `gethostbyname2`

### 2.4 Regex API/prototype modernization

- Extensive regex subsystem refactoring:
  - prototype cleanup (remove K&R style and old compatibility macros)
  - const-correctness propagation
  - `size_t` use for sizes/alloc counters
  - `restrict` changes for POSIX-facing regex APIs
  - bitset representation updates and portability hardening
- Likely external effect: stricter type signatures and safer internal behavior rather than user-visible functional changes.

### 2.5 Misc API/ABI-facing adjustments

- `sys/mman`/`mremap` signature updates (ellipsis and syscall-list alignment for optional argument form).
- Added constants/macros across architectures and headers (examples: `MREMAP_FIXED`, `SHM_NORESERVE`, `__WNOTHREAD`, PowerPC feature flags, ARM TLS relocations, `R_M32R_REL32`, PPC64 rel30 rename).
- `crypt/md5.h`: new `MD5_DIGEST_SIZE` and `MD5_BLOCK_SIZE` macros.
- `include/features.h`: `_POSIX_C_SOURCE` derivation for `_XOPEN_SOURCE==600`; `_FORTIFY_SOURCE` / `__USE_FORTIFY_LEVEL` robustness.

## 3) Build/Config/Data Changes

### 3.1 Build-system and configure logic

- `configure.in`/`configure`/`Makeconfig` changed for:
  - `--with-cpu=CPU` support and `-mcpu=$(with-cpu)` propagation
  - interleaving add-on `sysdeps` directory ordering
  - compile test adjustments for `-fPIC` with `-shared`
  - removing legacy toolchain feature toggles (`gnu_as`, `gnu_ld`, subtract-local-label checks)
  - requiring init/fini array support (fail-fast otherwise)
- Test harness additions:
  - `scripts/check-local-headers.sh`, `scripts/begin-end-check.pl`
  - many new regression tests in `io/`, `time/`, `stdio-common/`, `malloc/`, `posix/`, `dlfcn/`, `wcsmbs/`, etc.

### 3.2 Symbol/version map updates

- Symbol exports adjusted in several `Versions` files for `GLIBC_2.4` and private symbols.
- `resolv/Versions [GLIBC_PRIVATE]` adds `__res_iclose`.

### 3.3 Data assets and locale/iconv payload growth

- Significant iconv module and test-data expansion:
  - New IBM and ISO encodings/modules (very large batch)
  - `gconv-modules`, `TESTS`, and test vectors updated
- Locale and timezone data refreshes:
  - `tzdata2005m` and `tzcode2005m` updates
  - `iso-639.def` and `iso-4217.def` updates

### 3.4 Licensing/metadata cleanups

- Many files switched from LGPL to GPL notices (tool/program areas, not core libc ABI surface).
- RCS tag removals and formatting cleanups across many files.

## 4) Control-Flow / Logic Changes Called Out by the Changelog

- `getaddrinfo`:
  - Avoid unnecessary RFC3484 sorting in single-address cases.
  - Fix AI_V4MAPPED|AI_ALL behavior and prefix matching logic.
- `malloc`:
  - stronger sanity checks (`munmap_chunk`, `_int_free`), M_MXFAST rework, recursive lock handling in fork-related paths.
- `nscd`:
  - sendfile path introduction behind feature gates, then centralized `sendfileall` helper usage.
- `asctime`:
  - internal helper created with explicit buffer length; overflow and year-overflow paths hardened.
- `regex`:
  - many overflow/undefined-behavior and memory-allocation safety hardenings; reduced unbounded `alloca` use.
- `libio`:
  - write/seek/fclose and error-path handling fixed in multiple old/new fileops and cookie/fmemopen code paths.

## 5) Dependency and Platform Signals

### 5.1 Kernel/runtime feature dependencies

- Introduces/uses kernel feature assumptions via `kernel-features.h` macros:
  - `__ASSUME_POSIX_CPU_TIMERS` (2.6.12+)
  - `__ASSUME_SENDFILE`
- `sendfile` integration adds dependency on `sys/sendfile.h` and architecture/kernel capability gating.

### 5.2 Architecture-specific footprint (broad)

- Many changes touch `alpha`, `ia64`, `mips`, `powerpc`, `s390`, `sparc`, `sh`, `x86_64`, `i386`, `hppa`, etc.
- Large IA-64 libm synchronization/import (`BZ #592`) brings substantial assembly/C routine set churn.
- `sysdeps` directory moves/removals (e.g., sun/bsd and some arch files moved to ports repo) indicate platform support reorganization.

### 5.3 Tooling dependencies

- Manual updated to require `gawk` for compilation tooling.

## 6) Risk Notes (from this slice)

- **ABI/versioning risk**: large number of new exported symbols in `GLIBC_2.4`; mismatches between declarations, redirects, and version scripts could break linkage if inconsistently applied.
- **Kernel-compatibility risk**: many *at and sendfile code paths rely on ENOSYS fallback behavior and feature macros; regressions possible on older kernels.
- **Behavioral regression risk**: heavy NIS/NIS+/NSS rewrites in locking/memory/error handling can alter lookup behavior under concurrency or failure.
- **Regex stability risk**: extensive internal refactors (types, constness, alloc strategies) reduce UB but carry regression potential in complex pattern cases.
- **Arch-specific risk**: frequent assembly/header changes across multiple architectures increase chance of per-arch build/runtime breakage.
- **Changelog typo signal**: at least one likely typo (`mkditat` in `io/sys/stat.h` entry) suggests caution when using changelog text as canonical truth versus code.

## 7) Unresolved Cross-Chunk References

- Opening partial entry is unresolved in this slice:
  - Starts with `g` / `out of sysdeps/generic` and a large `Likewise` file list.
  - Missing date/author and leading bullets are in previous chunk.
- Some change motivations refer to “Fix last change”, “Likewise”, or bug references whose originating edits are likely in earlier/later chunks.
- This slice references historical continuation boundary explicitly: `See ChangeLog.15 for earlier changes.`

## 8) Compact Thematic Summary

This chunk captures a dense stabilization and feature period centered on: introduction of POSIX *at APIs, major regex and NSS/NIS correctness work, aggressive architecture-specific fixes, kernel-feature-aware fast paths (`sendfile`, timers), broad iconv/locale/timezone data updates, and build-system modernization that removes legacy toolchain conditionals.
