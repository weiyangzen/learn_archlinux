# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.18`
- Chunk: `chunk-4edf02053b2e-00012-of-00015`
- Byte range: `2883584-3145728`
- Scope note: This report covers only the visible ChangeLog text in this byte slice, not full source bodies.

## Boundary And Continuity Notes

- Start boundary is truncated. The first visible line is a fragment (`ment.`) followed by additions in `sysdeps/x86_64/multiarch/init-arch.h`.
- End boundary is truncated. The last visible entry (`2012-06-21`, BZ #14277) ends mid-line at `Simplify list man...` in `intl/dcigettext.c`.
- Visible date span in this chunk: `2013-01-03` down to `2012-06-21`.
- One visible heading appears as `2012-01-03  Allan McRae`; based on surrounding chronology this is likely a source-text date typo, but this report preserves it as-is.

## High-Signal Themes In This Chunk

1. ABI/API staging for `GLIBC_2.17` and late `2.16` work (`secure_getenv`, `recvmmsg/sendmmsg`, clock symbols move from `librt` to `libc`, SH `fanotify_mark`).
2. Extensive math correctness work in `sysdeps/ieee754/*` and `math/libm-test.inc` (pow/fma/clog/ctan/powl/hypotl/etc.) with corresponding ULP/test updates.
3. Build-system/test harness refactoring in `Makeconfig`, `Rules`, `configure*`, and many test scripts (`test-wrapper`, `run-built-tests`, `host-built-program-cmd`, `run-via-rtld-prefix`).
4. Large architecture enablement and multiarch expansion (AArch64 constants, x86 ifunc lists, SPARC/S390 assembly implementations, SH/Linux syscall paths).
5. Loader/ELF and internal symbol-surface cleanup (`DF_1_*`, `DT_1_SUPPORTED_MASK`, `R_390_IRELATIVE`, `l_free_initfini`, `__madvise`, `__sendmmsg`).

## Visible APIs / Config / Data

### Public or externally visible API changes

- New/updated exported interfaces and symbol version wiring:
  - `socket/Versions (GLIBC_2.17)`: adds `recvmmsg`, `sendmmsg`; `GLIBC_PRIVATE` adds `__sendmmsg`.
  - `Versions.def`: adds `GLIBC_2.17`.
  - `stdlib/stdlib.h`: renames `__secure_getenv` to `secure_getenv`; introduces `__libc_secure_getenv` and compatibility symboling.
  - `stdlib/Versions`: adds `secure_getenv` (public) and `__libc_secure_getenv` (`GLIBC_PRIVATE`).
  - `rt/Versions (libc: GLIBC_2.17)`: adds `clock_*` symbols in libc; `GLIBC_PRIVATE` adds `__clock_*` symbols.
  - `sysdeps/unix/sysv/linux/sh/Versions (GLIBC_2.16)`: adds `fanotify_mark`.

- New constants/macros in headers:
  - `elf/elf.h`: `NT_S390_TDB`, `NT_FILE`, `NT_SIGINFO`, `NT_S390_HIGH_GPRS`, `DF_1_*` family, `EM_AARCH64`, AArch64 relocation constants, `R_390_IRELATIVE`, ARM flags.
  - `include/elf.h`: `DT_1_SUPPORTED_MASK`.
  - `sysdeps/gnu/netinet/tcp.h`: `TCPI_OPT_SYN_DATA`, `TCPI_OPT_ECN_SEEN` synced to Linux 3.7.
  - `sysdeps/unix/sysv/linux/bits/fcntl-linux.h`: new Linux fcntl constants (entry notes indicate file introduction/split and subsequent uses).
  - `bits/param.h` and `sys/param.h` path added/restructured.

- Runtime/syscall-facing aliases and naming changes:
  - `sendmmsg` internal path changes to hidden strong `__sendmmsg` plus weak public alias.
  - `madvise` becomes weak alias to `__madvise` with corresponding `misc/Versions` and syscall list updates.
  - `accept4` aliasing/hidden-def handling adjusted (`__libc_accept4` naming and weak alias behavior).

### Configuration and build-system changes

- `Makeconfig`/`Rules` introduce substantial control variables:
  - linking split variables: `+link-before-libc`, `+link-after-libc`, static variants, test variants.
  - test execution variables: `test-wrapper`, `test-wrapper-env`, `run-built-tests`, `host-built-program-cmd`, `run-via-rtld-prefix`, `run_program_prefix` usage propagated to many scripts.
  - binary grouping refactor in `Rules`: `binaries-all-{tests,notests}`, `binaries-static-{tests,notests}`, etc.

- `configure.in`/`configure` churn includes:
  - linker feature probing macro (`LIBC_LINKER_FEATURE`) for `-z` flags.
  - `PKGVERSION`/bug URL plumbing (`ACX_PKGVERSION` and related substitutions).
  - `localstatedir` substitution (`vardbdir` now based on it).
  - multiple regenerated configure files across subtrees.

- Version progression recorded:
  - `version.h`: `2.16.90` then later `2.17.90`, both with `RELEASE = development` in relevant entries.

### Data/tests/auxiliary scripts

- New scripts and generated-data tooling:
  - `scripts/update-copyrights`.
  - `catgets/xopen-msg.awk` replacing `xopen-msg.sed`.
  - `intl/po2test.awk` replacing `po2test.sed`.

- Test and benchmark scaffolding expansions:
  - many new test files (`tst-audit8`, ifunc tests, `tst-strtod-overflow`, etc.) and libm test expectation updates (`libm-test.inc`, ULP files).

## Control Flow / Behavioral Changes

- Dynamic loader and link-map lifecycle:
  - `struct link_map` gains `l_free_initfini`; close/startup/free paths are coordinated so `l_initfini` ownership is explicit and double-free risk is reduced.

- Socket send/recv path restructuring:
  - syscall wrappers for `recvmmsg`/`sendmmsg` are moved into socket subtree with ENOSYS stubs split out; resolver path (`res_send.c`) calls `__sendmmsg` directly.

- Clock API dispatch behavior:
  - `clock_*` wrappers are reorganized so aliases and symbol versions live in libc-facing paths, with compatibility glue (`rt/clock-compat.c`) and ABI-list updates.

- Math algorithm behavior changes (selected):
  - `pow/powl/powf`: tiny-exponent saturation and helper-path changes.
  - `fma/fmal`: extensive edge-case handling for exponent scaling, rounding, exact cases.
  - `clog/clog10*`, `ctan/ctanh*`, `csqrt*`, `atanl`, `hypotl`, `expm1l`, `k_rem_pio2f`, `k_tanf`: multiple numeric-stability and exception-behavior fixes.
  - many changes pair implementation edits with new/updated tests, implying behavior-level changes rather than pure refactor.

- I/O and libio semantics:
  - `_IO_fwrite`/`fwrite_unlocked` return semantics on EOF/error are tightened.
  - `_IO_new_file_write`, `_IO_padn`, `_IO_wpadn`, and related formatting paths updated to propagate write errors correctly.

- Miscellaneous correctness and UB hardening:
  - type-punning removals (union/use of helper functions) in unwind and tests.
  - pointer/integer cast helper macros added for atomic/loader code paths.
  - various `__attribute__((unused))` and compile-time warning fixes to keep strict builds clean.

## Dependencies And Coupling

- ABI changes are tightly coupled across:
  - `Versions*` maps,
  - `syscalls.list`,
  - architecture `libc.abilist` files,
  - and corresponding implementation symbol names/aliases.

- Math changes require synchronized updates among:
  - core implementations in `sysdeps/ieee754/*` and `math/*`,
  - `math/libm-test.inc`,
  - per-arch ULP baseline files (`sysdeps/*/fpu/libm-test-ulps`).

- Test harness refactor couples top-level `Makeconfig`/`Rules` changes with many shell test drivers in `elf`, `iconvdata`, `intl`, `malloc`, `posix`, etc.

- Multiarch/ifunc additions couple arch-specific assembly/C implementations with resolver lists and `GLIBC_PRIVATE` helper exposure (`__libc_ifunc_impl_list`).

## Risks / Regression Hotspots

1. ABI drift risk:
- Renames/aliases (`secure_getenv`, `__sendmmsg`, `__madvise`, clock symbol relocation) depend on correct version maps and abilists across many architectures.

2. Math conformance risk:
- Dense cluster of floating-point corner-case changes can introduce architecture-specific rounding, exception, or errno regressions despite updated tests.

3. Loader/linker risk:
- Changes in `dl-*`, ELF flags, and link-map ownership (`l_free_initfini`) are high-impact and may cause subtle startup/unload regressions.

4. Cross-build/test execution risk:
- New wrapper/env indirection variables for tests can silently alter invocation context, especially in cross or staged builds.

5. Multiarch dispatch risk:
- Rapid growth of ifunc/multiarch implementations (x86/SPARC/S390) increases resolver consistency and fallback-path complexity.

## Unresolved Cross-Chunk References

1. Leading truncation:
- Initial `ment.` fragment and immediate `init-arch.h` bullet likely complete an entry started in the previous chunk.

2. Trailing truncation:
- Final visible BZ #14277 entry for `intl/dcigettext.c (_nl_find_msg)` is incomplete (`Simplify list man...`) and continues in the next chunk.

3. Long “Likewise” chains:
- Multiple bulk commits (copyright, generated files, abilists, test-script updates) depend on preceding bullets for full meaning; adjacent chunks may hold the semantic anchor lines.

4. Symbol/version rollouts across dates:
- Some rollouts span many entries (e.g., clock symbol migration, `secure_getenv` renaming). Full causal sequence may begin or end outside this byte slice.
