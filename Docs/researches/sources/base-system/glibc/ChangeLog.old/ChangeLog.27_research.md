# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.27

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.27`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.27/chunk-6be56eeae3ca-00001-of-00002_research.md` |
| 2 | 262144-393855 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.27/chunk-6be56eeae3ca-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6be56eeae3ca-00001-of-00002`

# Chunk Research Report

- Worker slot: 16
- Chunk id: `chunk-6be56eeae3ca-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.27`
- Byte range analyzed: `0-262144`
- Scope note: This report covers only this chunk. The source is a changelog, so findings are inferred from commit log metadata (files/symbol tags/function tags), not full code bodies.

## 1) Chunk Overview

This chunk contains 2023 changelog entries (newest to older within this range), from **2023-07-30** down to **2023-03-14** (tail is cut mid-entry, so the last commit in this chunk is incomplete).

Observed scale in this chunk:
- Approx. 478 commit entries.
- ~1998 file-reference bullets (~1398 unique paths).
- 555 `Modified function` markers, 244 `New function` markers.
- 628 `: New.` symbol markers, 541 `: Remove.` symbol markers.
- 12 `Delete file.` markers.
- 78 `Move to...` markers.

High-level concentration:
- `sysdeps/*` dominates (architecture/OS-specific runtime behavior).
- Heavy activity in `x86`, `hurd/mach`, `elf`, `stdio/wcsmbs`, `malloc`, `configure`/build knobs.
- Several user-visible standard/API updates (C2x, `strlcpy/strlcat`, `wcslcpy/wcslcat`, cpu feature flags), plus platform enablement and hardening work.

## 2) Visible APIs, Config, and Data Surfaces

## 2.1 Public/header API surface changes

From changelog symbols and header targets in this chunk:

- x86 CPU/platform feature exposure expanded in `<sys/platform/x86.h>` and related feature tables:
  - Example commit: `1547d6a64f4b...` (APX support).
  - New feature metadata symbols shown: `bit_cpu_APX_F`, `index_cpu_APX_F`, `reg_APX_F`, `bit_APX_state`.
  - Many additional x86 feature additions also appear in this chunk (e.g., AMX/AVX-related and other CPUID flags).

- C2x related interfaces/macros evolved:
  - `C2x scanf %b support` (`2d88df541132...`): updates include new scanning macros (`SCNb*`) and test/documentation updates.
  - `C2x printf %wN, %wfN support` (`5f83b2674e42...`) plus `printf %b/%B` updates.
  - `wcstofN/wcstofNx` declaration gating changed in `wcsmbs/wchar.h` from GNU-only gates to C2x/IEC 60559 conditional gates.

- New string/wstring functions surfaced:
  - `strlcpy`/`strlcat` implementation and docs/tests integration (`454a20c8756c...`).
  - `wcslcpy`/`wcslcat` added (`b54e5d1c9257...` with surrounding integration updates).
  - Fortify companion checks introduced for wide-string variants (e.g., `__wcslcpy_chk`, `__wcslcat_chk`) under `__USE_MISC` paths.

- ELF constant namespace update:
  - `PT_GNU_SFRAME` added to `elf/elf.h` (`2fa7fd1af733...`).

- Linux syscall wrapper availability expanded by arch:
  - `clone3` wrappers added for s390 and riscv (`721f30116ce6...`, `a1950a07583f...`).

- Hurd GNU extensions/constants added in headers:
  - `MAP_EXCL`, `MAP_TRYFIXED`, `MAP_FIXED_NOREPLACE` in Hurd `bits/mman_ext.h` (`27cb2bb93d61...`).
  - `MAP_32BIT` in Hurd `bits/mman_ext.h` (`70b9173caa3a...`).

## 2.2 Build/configuration surface changes

This chunk records notable configure-option removals and build-policy shifts:

- Removed configure options:
  - `--enable-tunables` removed (`33237fe83d55...`).
  - `--disable-experimental-malloc` removed (`6384171fa0ce...`).
  - `--with-default-link` removed (`91fc5b999076...`).

- Fortify build policy:
  - `Allow glibc to be built with _FORTIFY_SOURCE` (`64d9580cdf7e...`) plus related redirect/plumbing commits around `sys/cdefs.h`, `stdio2` declarations, and Makefile filtering for specific objects.

- Architecture config probes updated:
  - LoongArch static PIE check rewrite (`0567edf1b2de...`).
  - LoongArch vector-asm capability probe added (`HAVE_LOONGARCH_VEC_ASM`, `0d341d09f27f...`).

## 2.3 Data/layout/test asset changes

- Large benchmark input relocation:
  - libmvec bench input files moved from `sysdeps/x86_64/fpu/` to `benchtests/libmvec/` (`e4d336f1ace7...`), indicating test-data reorganization without necessarily changing benchmark semantics.

- ABI list and per-arch test expectation files are frequently updated in this chunk (especially around Hurd x86_64 bring-up and math/vector additions), which implies runtime surface and symbol-export synchronization across architectures.

- Multiple file deletions indicate cleanup/structural shifts (examples):
  - i386 fortify nonshared asm fragments deleted.
  - arch-local helper headers removed in AArch64 vector area.
  - `time/datemsk` deleted.
  - `sysdeps/posix/Makefile` deleted.

## 3) Control-Flow and Behavioral Changes (Inferred)

Because this is a changelog, control flow is inferred from function-level tags (`Modified function`, `New function`, etc.) and commit subjects.

Key behavior-affecting themes in this chunk:

- Dynamic loader / ELF behavior:
  - `_dl_map_object_from_fd`, `_dl_open`, `dl_open_worker_begin` adjusted for error/assert path behavior and side effects.
  - ldconfig and readelf logic touched across x86/LoongArch and generalized path handling.
  - Hurd-specific dynamic loader path (`dl-sysdep`, trampoline/signal/TLS pieces) sees substantial refactoring and x86_64 enablement.

- CPU feature activation paths:
  - `update_active` and test probes repeatedly modified for x86 feature detection/activation, including APX and FSGSBASE-related behavior.

- Input parsing / stdio safety:
  - `vfscanf` internals modified to avoid potentially unbounded stack allocation patterns.
  - C2x parsing/format handling introduces parser changes in `printf-parse*` and scan tests/macros.

- Memory mapping behavior:
  - Hurd `__mmap` paths updated for `MAP_EXCL`, `MAP_32BIT`, tunable-driven map preferences, and edge fixes (`MAP_FIXED` address-0 case, validity checks, deallocation handling).

- Memory lifecycle/free hooks:
  - Large `libc_freeres` model change: movement away from pointer-set style (`libc_freeres_ptr` / `symbol_set` style markers removed) toward hidden/weak free functions distributed across subsystems.

- Alloca-to-scratch-buffer hardening:
  - Multiple codepaths (Linux/Hurd/posix helpers like `ifaddrs`, `readv`, `writev`, etc.) replaced `alloca` use with safer buffer patterns, impacting stack/cleanup control flow.

## 4) Dependency and Coupling Signals

## 4.1 Internal dependencies

Strong coupling patterns visible in this chunk:

- Arch feature headers <-> runtime detection code <-> tests:
  - `sysdeps/x86/bits/platform/x86.h`
  - `sysdeps/x86/include/cpu-features.h`
  - `sysdeps/x86/cpu-features.c`
  - `sysdeps/x86/tst-*cpu-features*`

- Configure/autoconf <-> installed docs/news <-> per-arch make rules:
  - `configure`, `configure.ac`, `config.make.in`, `Makeconfig`, `INSTALL`, `manual/install.texi` updated together for option-policy changes.

- libc APIs <-> fortify wrappers <-> debug/tests:
  - `misc/sys/cdefs.h`, `libio/bits/stdio2-decl.h`, `include/*`, `debug/*_chk.c`, and multiple Makefiles move in lock-step.

- Hurd porting work ties together:
  - `sysdeps/mach/hurd/*`, `sysdeps/mach/*`, `htl/*`, some shared `sysdeps/posix/*`, and architecture-specific x86/x86_64 files.

## 4.2 External/toolchain/runtime dependencies (as implied)

- Binutils/ELF constant sync pressure (MIPS/ELF header churn, `PT_GNU_SFRAME`).
- Compiler-version compatibility fixes (several GCC-version-targeted build/test fixes).
- Kernel capability/runtime-dependent behavior checks (FSGSBASE activation rules, `clone3`, map flags, `personality`/namespace-related tests).

## 5) Risk Notes (Chunk-Scoped)

Potential risk areas visible from this chunk’s changeset patterns:

- Header/API gating churn risk:
  - C2x and feature-test-macro transitions (`wcstofN`, `SCNb*`, `%wN/%wfN`, `%b/%B`) can cause subtle compatibility shifts depending on macro definitions and compiler modes.

- Loader/runtime feature detection risk:
  - x86 feature activation and loader path changes can introduce architecture-specific regressions that only appear on particular CPUs/kernels.

- Hurd portability and x86_64 bring-up risk:
  - Very high volume of low-level signal/TLS/trampoline/mmap edits; cross-file sequencing errors are plausible.

- Fortify internal redirect risk:
  - Rewiring `_FORTIFY_SOURCE` redirects and hidden aliases affects symbol resolution and PLT behavior; may regress if alias visibility/linknamespace assumptions are inconsistent per arch.

- Freeres model migration risk:
  - Removing centralized pointer-set style in favor of distributed weak/hidden cleanup functions can miss cleanup coverage or alter order-of-destruction behavior.

- Large constant-set churn/revert risk:
  - MIPS `elf.h` “sync then revert” pattern in close proximity suggests instability in installed header compatibility expectations.

## 6) File Moves/Deletes and Structural Refactors

Representative structural signals in this chunk:

- 78 move operations, including:
  - x86/x86_64 loader/readelf pieces moving out of Linux-only paths to more generic arch paths.
  - x86_64 map-32bit tunable/test files moved into non-Linux-specific `sysdeps/x86_64/64` location.
  - Hurd/i386/x86 shared code relocations.
  - libmvec benchmark input corpus moved to `benchtests/libmvec`.

- 12 delete operations, including cleanup of obsolete asm/helper files and old path variants.

Interpretation: this chunk includes active subsystem decoupling and path normalization work, not only bug fixes.

## 7) Unresolved / Cross-Chunk References

Because this is chunk `00001-of-00002`, several items require chunk-2 context for completion:

- Final entry truncation:
  - This chunk ends at `2023-03-14` with `Update printf %b/%B C2x support` and a cut line (`* manual/`), so impacted files/symbols for that commit are incomplete here.

- Semantics of large symbolic edits:
  - Many entries only list symbol/function tags; full behavioral impact requires corresponding source diffs (possibly spread beyond this chunk’s visible entries and definitely beyond changelog metadata).

- Multi-commit sequences needing full continuity:
  - Hurd x86_64 bring-up sequence (signal/TLS/trampoline/reply-port handling).
  - Fortify internal redirect sequence (several commits in tight succession).
  - Freeres migration sequence across many directories.
  - MIPS `elf.h` sync/revert context and final state across adjacent entries.

- Build-option removals:
  - `--enable-tunables`, `--disable-experimental-malloc`, `--with-default-link` removals should be confirmed against remaining changelog chunk to ensure no follow-up adjustments/partial reversions appear there.

## 8) Practical Takeaways for Repository Research

For downstream synthesis (after all chunks are present), prioritize correlation across these hotspots:

- `x86` feature exposure + loader activation + tests.
- Hurd `mmap`/signal/TLS changes and new x86_64 files.
- C2x format/scanning and wide-char conversion declarations.
- `_FORTIFY_SOURCE` internal redirection framework and per-arch build rules.
- `libc_freeres` cleanup architecture migration.
- Configure-option removals and updated installation/build guidance.

This chunk alone already indicates a release-period mix of API additions, porting work, hardening, and build-system policy simplification.

### Chunk 2: `chunk-6be56eeae3ca-00002-of-00002`

# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.27`
- Chunk id: `chunk-6be56eeae3ca-00002-of-00002`
- Byte range analyzed: `262144-393855`
- Extracted chunk size: ~131711 bytes, 3224 lines.
- Chronological coverage visible in this chunk: mostly `2023-03-13` down to `2023-01-31`.
- Complete commit entries visible: 179 (`COMMIT:` markers).
- Boundary condition: the chunk starts mid-entry (no date/author header for the first block).

## High-Level Content Map
This chunk is a dense glibc changelog segment focused on:
- Linux `clone3` internalization and `posix_spawn` optimization across architectures.
- C2X/C23 binary constant enablement (`scanf`/`strtol`/`wcstol` paths) and new `inttypes.h` binary format macros.
- Major string subsystem refactors (generic algorithm rewrites, test harness updates, architecture helper header unification).
- Hurd and HTL x86_64 bring-up work (TLS, startup, type/layout fixes, syscall wrappers, arch split cleanup).
- Kernel interface updates (Linux 6.2 constants/syscall tables/hwcaps) and architecture enablement (LoongArch, ARC, s390, powerpc).
- Tooling/tests hardening (`gmon`, `ldconfig`, time64 tests, benchtests simplification).

## Visible APIs, Config, and Data

### Public or quasi-public API surface changes
- `stdlib/inttypes.h`: new C2X-gated binary formatting macros were introduced in the visible chunk fragment:
  - `PRIb8`, `PRIb16`, `PRIb32`, `PRIb64`
  - `PRIbLEAST*`, `PRIbFAST*`, `PRIbMAX`, `PRIbPTR`
  - uppercase variants `PRIB*` family
- C2X/C23 string-to-integer parsing additions and wiring:
  - Feature macro usage: `__GLIBC_USE_C2X_STRTOL`
  - New symbol family in `strtol`/`wcstol` implementation paths (for example `__isoc23_strtol`, `__isoc23_strtol_l`, and wordsize aliases for `strtoll`/`strtoull`/wide-char variants).
- `clone3` internal API expansion:
  - `include/clone_internal.h` adds/internalizes `__clone3`, `__clone3_internal`, and `__clone_internal_fallback`.
  - Architecture wrappers added (new `clone3.S` in `aarch64`, `arc`, and `powerpc64`).
  - `HAVE_CLONE3_WRAPPER` appears in arch `sysdep.h` gating.
- Linux clone flags added in internal header `sysdeps/unix/sysv/linux/clone3.h`:
  - `CLONE_CLEAR_SIGHAND`
  - `CLONE_INTO_CGROUP`
- Network/socket constants surfaced in headers:
  - PMTU discovery constants (`IP_PMTUDISC_*`, `IPV6_PMTUDISC_*`) are added in visible entries.
- Hardware capability constants updated:
  - New AArch64 `HWCAP2_*` constants (Linux 6.2 additions).
  - New ARM `HWCAP_*` constants (Linux 6.2 additions).

### Configuration/tunable/data-path changes
- New/updated glibc tunables behavior appears in entries:
  - `x86-64`: `glibc.cpu.prefer_map_32bit_exec` tunable.
  - `s390`: hwcaps/stfle influenced via `GLIBC_TUNABLES` and new s390 tunables list files.
- Linux baseline and syscall metadata updates:
  - Header constant tests moved to Linux 6.2.
  - Syscall list consolidation for `getpeername`/`getsockname` and kernel feature assumptions (`__ASSUME_*`).
  - Linux generic sysdeps cleanup/removal entries visible.
- Loader/cache data model updates:
  - LoongArch ldconfig cache support files and cache flags (`FLAG_LARCH_FLOAT_ABI_SOFT`, `FLAG_LARCH_FLOAT_ABI_DOUBLE`).
  - LoongArch relocation constant additions in `elf/elf.h` (`R_LARCH_*` family entries).
- Time64 test/data support expansion:
  - New `support/dtotimespec*.c` and `time/tst-strftime4*.c` entries.

## Control Flow and Behavioral Changes (Inferred from Changelog)
- `posix_spawn` execution path on Linux was reworked to prefer optimized `clone3` usage, with explicit fallback paths and signal handler handling refinements (`__spawni_child`, `__spawnix`, clone internal helpers).
- Arch-specific `clone`/`clone3` assembly path adjustments were made (ARC child start block split, stack alignment handling changes, x86_64 clone3 stack alignment behavior adjustment).
- String core routines (`strlen`, `strchr`, `strcmp`, `strncmp`, `memchr`, `memrchr`, `strcpy`, `stpcpy`, `strnlen`) were reworked toward generic helper abstractions (`string-fz*`, `string-shift.h`, `memcopy`-parameterized types/thresholds), with corresponding test harness default-implementation hookups.
- Hurd startup/thread control flow was significantly refactored around x86/x86_64 TLS and init paths (`init-first`, `_hurd_tls_new`, thread state helper movement, machine/sysdep split).
- `gmon` flow for bookkeeping/overflow checks and cleanup was hardened (multiple bugfix entries plus new overflow tests).

## Dependency and Integration Signals
- `clone3` changes are cross-cutting:
  - Shared internal API headers (`include/clone_internal.h`) + Linux generic implementation (`clone-internal.c`) + arch stubs + spawn path code.
- String refactor introduces shared headers across many architectures (`sysdeps/generic/string-fz*.h`, arch-specific `string-fz*.h`) and removes legacy `string_private.h` variants.
- Hurd/HTL x86_64 enablement spans `sysdeps/mach/*`, `sysdeps/x86_64/htl/*`, and Hurd core files, indicating coordinated ABI/layout dependencies.
- ldconfig/loader changes tie together `elf/cache.c`, generic ldconfig flags, and LoongArch-specific reader/cache definitions.
- Linux kernel feature assumptions and syscall list files indicate dependency on synchronized `sysdeps/unix/sysv/linux/*/kernel-features.h` and syscall metadata.
- Test/build dependencies were explicitly adjusted (`elf/Makefile` dependency fixes, new tests for spawn/ldconfig/time64/gmon/string/C2X).

## Risk Assessment
- ABI/semantic compatibility risk:
  - C2X/C23 parsing and new formatting macros can alter observable behavior under feature-test macro combinations.
- Process creation risk:
  - `clone3` introduction and fallback restructuring across multiple arches can regress spawn/clone semantics on older kernels or unusual signal setups.
- Arch-portability risk:
  - Hurd x86_64 and HTL type/layout/startup changes can introduce subtle ABI alignment and TLS initialization regressions.
- Low-level string routine risk:
  - Broad algorithmic rewrites in hot paths risk correctness/performance regressions, especially with arch-specific helper headers and ifunc/test wiring.
- Loader/cache risk:
  - LoongArch cache/relocation additions and ldconfig behavior restoration could affect runtime linker compatibility and cache interpretation.
- Tunables/kernel-assumption risk:
  - New tunables and `__ASSUME_*` transitions can cause behavior drift when running against kernels/distros with divergent feature support.

## Unresolved Cross-Chunk References
- The first 34 lines of this chunk are a continuation of a prior commit entry (no date/author/commit hash in-range). The originating commit header is outside this byte range and must be sourced from the previous chunk.
- Because this file is a changelog summary (not full code diffs), many entries reference behavior changes whose exact implementation details require opening the listed source files/commits outside this chunk.
- No trailing partial entry was detected at the end of this chunk; the final visible entry (`2023-01-31`, version branch opening) appears complete within range.

## Notable File-Level Hotspots in This Chunk
- High-churn areas by path prefix in this chunk:
  - `sysdeps/*` (dominant share)
  - `string/*`, `benchtests/*`
  - `hurd/*` and `sysdeps/mach/hurd/*`
  - `stdlib/*`, `elf/*`, `gmon/*`, `support/*`
- New files are numerous (80 in-range changelog lines marked `New file`), including arch support files, new tests, and helper headers.
- File removals include legacy arch-specific string/private/sysdep pieces and deprecated Linux generic scaffolding.
