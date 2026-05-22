# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk: `chunk-4edf02053b2e-00008-of-00015`
- Byte range: `1835008-2097152`
- Scope note: This is a historical changelog slice; entries describe intended deltas (files/symbols/macros/tests), not full code bodies.

## Boundary And Continuity Notes

- Start boundary is truncated. The first visible lines are mid-entry (`locale/programs/ld-ctype.c`, `stdlib/rpmatch.c`) before the first visible date heading (`2014-09-12`).
- End boundary is truncated. The chunk ends inside a very large `2014-05-14` Roland McGrath migration entry (many `nptl/...` to `sysdeps/...` moves on i386/x86_64 families).
- Visible date span in this chunk: approximately `2014-09-12` down to `2014-05-14` (plus one malformed heading string `2014-16-17` present in source text).

## High-Signal Themes In This Chunk

1. Massive NPTL/sysdeps reorganization across Linux architectures.
2. Ongoing `fork`/`vfork`/`clone` normalization (`arch-fork.h`, `pt-vfork.*`, `__libc_vfork`, `RESET_PID` cleanup).
3. Kernel feature assumption cleanup: many `__ASSUME_*` branches removed and code paths made unconditional for modern syscalls.
4. Multiarch performance work (x86_64 AVX/AVX2 memcpy/memmove/memset; powerpc POWER7/POWER8 string/memory routines).
5. Math/libm correctness sweeps (log/log2/log10, exp10/expm1, cosh, pow, y1/yn, nearbyint, scalbln wrappers, fenv return semantics).
6. Build/config refactors (new configure fragments/macros, shlib-versions relocation, run/test environment variable plumbing).

## Visible APIs / Config / Data

### API and symbol-surface changes

- Iconv transliteration internals were reworked:
  - `iconv/gconv.h`: `__GCONV_TRANSLIT` flag introduced.
  - `__gconv_transliterate` declaration moved/reshaped, transliteration module loading removed from runtime path.
- `sysdeps/gnu/netinet/udp.h`: new `UDP_NO_CHECK6_TX` and `UDP_NO_CHECK6_RX` macros.
- `posix/tar.h`: `TSVTX` defined for `!__USE_XOPEN2K` (BZ #16978).
- `sysdeps/unix/sysv/linux/bits/fcntl-linux.h` additions include:
  - `F_OFD_GETLK`, `F_OFD_SETLK`, `F_OFD_SETLKW`
  - `FALLOC_FL_COLLAPSE_RANGE`, `FALLOC_FL_ZERO_RANGE`
- `sysdeps/unix/sysv/linux/bits/in.h` additions include:
  - `IP_PMTUDISC_OMIT`, `IPV6_PMTUDISC_INTERFACE`, `IPV6_PMTUDISC_OMIT`
- AArch64 user/procfs header surface updates:
  - `sys/user.h`: new `struct user_regs_struct`, `struct user_fpsimd_struct`.
  - `sys/procfs.h`: `elf_fpregset_t` and register views updated to use those structs.
- Widespread TLS/thread-init API macro transition:
  - `TLS_DEFINE_INIT_TP` introduced across multiple arch TLS headers; `TLS_INIT_TP` call shape changed (second argument removed in many users).
- NPTL lock-elision related layout updates:
  - `pthread_rwlock_t` padding/elision fields changed (`__PTHREAD_RWLOCK_ELISION_EXTRA`, `__rwelision`/`__elision_data` related changes in arch-specific `pthreadtypes.h`).

### Build/config macros and knobs

- New or changed configuration macros include:
  - `HAVE_ELFV2_ABI`, `HAVE_AVX2_SUPPORT`, `HAVE_IFUNC`, `HAVE_BUILTIN_TRAP`.
- `aclocal.m4`: new `LIBC_SLIBDIR_RTLDDIR` macro; reused by multiple `configure.ac` files.
- `scripts/soversions.awk` and `shlib-versions` model changed:
  - configuration-name handling removed; many `shlib-versions` files moved/split into `sysdeps/unix/sysv/linux/...`.
- Build/run environment refactor in `Makeconfig`/`Rules`:
  - `run-program-env`, `built-program-cmd-before-env`, `test-program-cmd-after-env`, etc.
  - many test scripts/Makefiles migrated to this normalized environment mechanism.

### Data/version files

- Huge `*.abilist`, `c++-types.data`, `localplt.data`, `Versions` file moves from `nptl/...` trees into architecture `sysdeps/...` trees (alpha, ia64, sparc, tile, m68k, mips, powerpc, aarch64, x86 families, etc.).
- `version.h` toggled between release states in this range:
  - `VERSION` set to `2.20`, then `2.20.90`; `RELEASE` switched between `stable` and `development`.
- `include/features.h`: `__GLIBC_MINOR__` set to `20`.

## Control Flow / Behavioral Changes

- `iconv` transliteration path:
  - dynamic transliteration module loading removed; call sites now rely on direct transliteration logic when flags require it.
- `fork`/`vfork`/`clone` behavior paths:
  - many arch implementations removed `RESET_PID` conditionals and absorbed `pt-vfork` behavior into primary `vfork` paths.
  - introduction of `arch-fork.h` on many Linux architectures shifts thread-creation/fork integration points.
- Kernel-assumption cleanup:
  - removal of many `__ASSUME_*` fallback branches (`ATFCTS`, `O_CLOEXEC`, `UTIMENSAT`, `COMPLETE_READV_WRITEV`, `AT_RANDOM`, etc.) makes modern-syscall paths unconditional.
- NPTL internal flow changes:
  - lock-elision support extended into rwlocks and related structure/layout fields.
  - `pthread_create`/mutex paths altered to use lower-level atomic/futex operations directly in some cases.
- Locale and parser robustness:
  - `_nl_find_locale` gained locale-name presence/validity checks.
  - regex/fnmatch error paths tightened to deallocate partially-built structures on failures.
- Math behavior corrections:
  - many functions now enforce correct signed-zero/rounding/underflow/overflow behavior with additional tests and ULP updates.

## Dependencies And Coupling

- Strong cross-coupling between:
  - `nptl/`, `sysdeps/nptl/`, and `sysdeps/unix/sysv/linux/*` during large file migrations.
  - arch TLS headers and generic thread/bootstrap call sites (`TLS_INIT_TP`/`TLS_DEFINE_INIT_TP`).
  - `kernel-features.h` assumptions and numerous syscall wrappers (`openat` family, statvfs, readv/writev, shm_open, mq_notify, etc.).
  - test infrastructure (`Makeconfig`, `Rules`, shell tests) due environment handling redesign.
  - libm function implementations, generated auto-tests, and arch-specific ULP baselines.

## Risks / Regression Hotspots

1. ABI/versioning drift risk:
- The volume of `*.abilist`/`Versions` file moves is very high; missing or misplaced symbol versions are a key regression vector.

2. Threading and process-control risk:
- Cross-arch `fork`/`vfork`/`clone` rewrites and removal of `RESET_PID` guards may regress edge cases in cancellation/thread-state restoration.

3. Syscall compatibility risk:
- Removing fallback branches for older-kernel assumptions can break less-common runtime environments if assumptions are wrong for a target.

4. Lock elision and low-level locking risk:
- Data layout changes in pthread types and lock-elision logic can cause subtle ABI/runtime mismatch when mixed objects or old assumptions exist.

5. Test/build harness risk:
- Environment-variable plumbing overhaul (`run-program-env` stack) can silently alter test behavior and reproducibility.

6. Math conformance/perf risk:
- Large clusters of numerics fixes improve correctness but can shift exception/errno behavior and architecture-specific ULP expectations.

## Unresolved Cross-Chunk References

1. Start-of-chunk continuation:
- Opening `locale/programs/ld-ctype.c` and `stdlib/rpmatch.c` bullets are detached from their date/header context and likely continue from previous chunk.

2. End-of-chunk continuation:
- The final `2014-05-14` migration block is incomplete in this slice; additional file-move bullets continue in the next chunk.

3. Long “Likewise/Moved ... here” chains:
- Many semantics rely on earlier bullets within the same commit block; when sliced, some intent requires neighboring lines/chunks for full interpretation.

4. Potential source-text anomaly:
- One heading appears as `2014-16-17`; this likely reflects a typo in historical changelog text and may require adjacent chunk context if date ordering is analyzed programmatically.

## Practical Takeaways For Repository Research

- Treat this chunk as a structural migration epoch, not isolated fixes: many entries are coordinated, tree-wide moves that preserve behavior while reshaping location/ownership.
- For downstream archaeology, prioritize `Versions`/`*.abilist` and TLS/`arch-fork.h` transitions; these are the most likely sources of subtle ABI/runtime regressions.
- When reconciling behavior changes, pair syscall-assumption cleanups with contemporaneous kernel baseline expectations in this same timeframe.
