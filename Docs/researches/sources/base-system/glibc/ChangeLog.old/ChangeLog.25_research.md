# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.25

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.25`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.25/chunk-f91317f76bd0-00001-of-00002_research.md` |
| 2 | 262144-377313 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.25/chunk-f91317f76bd0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f91317f76bd0-00001-of-00002`

# Chunk Research Report

- Worker slot: 16
- Chunk id: `chunk-f91317f76bd0-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.25`
- Byte range analyzed: `0-262144` (only)
- Output: `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.25/chunk-f91317f76bd0-00001-of-00002_research.md`

## 1) Scope and Boundary

This chunk is a historical `glibc` ChangeLog segment (commit metadata), not executable code.

Boundary facts from this exact byte slice:
- First visible entry: `2022-07-29` (`Prepare for glibc 2.36 release`, commit `f94b70bd...`).
- Last visible entry starts at `2022-04-04` (`sparc: Remove s_abs implementations`, commit `1c225a2d...`) but is truncated mid-path at `sysdeps/sparc/sparc32/fpu/s...`.
- Approximate visible scale in this chunk: `407` commit headers (`COMMIT:` lines).
- The chunk clearly ends mid-entry and continues in chunk `00002`.

## 2) High-Level Content Map

Dominant subsystems and themes in this chunk:
- Release/process updates for 2.36 (`version.h`, `features.h`, `NEWS`, `INSTALL`, `libc.pot`).
- Large LoongArch port bring-up (new `sysdeps/loongarch/*`, Linux LoongArch ABI/syscall/TLS/fenv/ELF data).
- Linux API expansion for new mount API wrappers (`fsopen`, `fsconfig`, `fsmount`, `move_mount`, `open_tree`, `fspick`, `mount_setattr`) with broad abilist updates.
- `arc4random` introduction and immediate redesign/simplification (including Chacha20 backend removal and no-cancel helper changes).
- Major x86/x86_64 multiarch/IFUNC refactoring for explicit ISA-level builds and rtld-specific variants.
- Resolver changes (`RES_NOAAAA` option, resolver path changes/tests).
- Locale and character-conversion updates (`char8_t`, `mbrtoc8`, `c8rtomb`, UTF-8 handling in localedef parser, locale data changes).
- Internal signal handling refactor and single-thread state internalization (`__libc_single_threaded` work).
- Toolchain/build hygiene cleanup (`-z combreloc` removal; Make/build scripts, configure/config updates).
- Math/arch cleanup (copysign implementation removals in multiple arch-specific files).

## 3) Visible APIs / Config / Data Surfaces

## 3.1 New or changed API symbols visible in ChangeLog entries

Public/Linux-facing syscall wrapper additions in this chunk:
- `fsopen`
- `fsconfig`
- `fsmount`
- `move_mount`
- `open_tree`
- `fspick`
- `mount_setattr`

Public resolver-facing addition:
- `RES_NOAAAA` (`resolv.h`) with supporting resolver path updates.

Character/stdlib/wcs additions:
- `char8_t` typedef conditionally exposed in `wcsmbs/uchar.h`.
- `mbrtoc8`, `c8rtomb` additions and tests.

arc4random family surface appears and then is revised:
- New symbols introduced in one phase: `arc4random_buf`, `arc4random_uniform`, internal helpers.
- Subsequent redesign commit removes dedicated internal chacha/tls helper files and some internal arc4random helper routines.

Other visible interfaces/behavior points:
- `process_madvise` declaration refinement via forward declaration of `struct iovec`.
- `__closefrom_fallback` bug fix path for Linux fallback behavior.

## 3.2 Config/macros/constants added/changed

Major macro/constant families added/changed include:
- Mount API flags and structures in `sys/mount.h`:
  - `FSOPEN_CLOEXEC`, `FSMOUNT_CLOEXEC`, `OPEN_TREE_*`, `FSPICK_*`, `MOVE_MOUNT_*`, `MOUNT_ATTR_*`, `MOUNT_ATTR_SIZE_VER0`, and `mount_attr` struct.
- LoongArch ELF and relocation constants in `elf/elf.h`:
  - `EM_LOONGARCH`, `EF_LARCH_ABI*`, many `R_LARCH_*` relocation definitions.
- x86 ISA-level configuration additions and moves:
  - e.g., `SSE4_1_X86_ISA_LEVEL`, `SSE4_2_X86_ISA_LEVEL`, `AVX_X86_ISA_LEVEL`, `AVX512F_X86_ISA_LEVEL`, `MOVBE_X86_ISA_LEVEL`, and feature check macro relocations to `isa-level.h`.
- Single-threading internal usage migration:
  - movement away from `__libc_multiple_threads` usage toward `__libc_single_threaded` internals/aliases.

## 3.3 Data and ABI surface changes

- Heavy architecture-wide `libc.abilist` churn across many Linux ports for syscall/API additions.
- New LoongArch ABI list files (e.g., `libc.abilist`, `libpthread.abilist`, `libm.abilist`, etc.).
- Locale data updates:
  - new locale `rif_MA`.
  - `de_DE` conversion and localedef parser UTF-8 processing changes.
- Test data/baseline adjustments:
  - riscv and loongarch `libm-test-ulps` updates/additions.

## 4) Control-Flow and Behavioral Changes (Inferred)

Given this is ChangeLog metadata, control-flow conclusions are inferred from named symbol/file changes:

- Resolver query/answer flow now branches on `RES_NOAAAA`, introducing filtering/handling path for AAAA suppression (`res_send`, `res_query`, `dns-host.c`, `res-noaaaa.c`).
- Linux mount operation flows gain libc wrappers and test scaffolding around modern mount-fd APIs; expected runtime paths depend on kernel support and fallback handling.
- arc4random behavior is refactored for safety/simplicity, including removal of standalone chacha20 architecture backends and rework of fork/TLS interaction paths.
- x86 IFUNC dispatch/control paths are heavily reworked for explicit ISA-level builds and rtld/libc split usage, changing resolver selection and assembly entrypoint routing.
- Internal signal handling is refactored from older helper naming to `internal_sig*` abstractions, affecting how thread creation/spawn/timer/abort paths manipulate internal signal sets.
- Single-thread fast-path logic migrates to `__libc_single_threaded` conventions, altering internal branch conditions used by allocation, fork/cancel, and setxid-sensitive paths.
- Localedef parser control flow around token/string processing shifts from macro-heavy (`ADDC`/`ADDS`) to helper functions with explicit UTF-8 decode/validation stages.

## 5) Dependencies and Couplings

Visible dependency patterns in this chunk:
- Strong Linux kernel ABI coupling for new mount syscalls and associated constants.
- Dynamic linker/ELF coupling for LoongArch enablement (`elf.h`, `dl-machine.h`, loader relocation handling).
- Architecture-specific coupling across `sysdeps` trees (x86_64, aarch64, riscv, loongarch, sparc, powerpc, alpha, ia64, etc.).
- Extensive IFUNC and multiarch coupling in x86 string/memory routines; changes touch both core libc and rtld-specific objects.
- Resolver stack coupling across `resolv/*`, `nss_dns/*`, tests, and support formatting helpers.
- ABI policy/tooling coupling via widespread `.abilist` updates and `Versions`/`syscalls.list` edits.

## 6) Risks and Maintenance Signals

Notable risk signals from this chunk:
- Very high regression surface in x86 multiarch assembly/IFUNC churn (many entry points, ISA-level gating, rtld variants).
- High compatibility risk around large syscall wrapper additions due to kernel-version behavior differences and const-flag correctness.
- LoongArch port landing introduces broad new architecture surface in one window (TLS, ABI, syscalls, fenv, loader), increasing integration risk.
- arc4random redesign/removal cycle in close succession suggests correctness/safety hardening but also potential behavior-change risk.
- Internal signal and single-thread refactors affect low-level runtime invariants; subtle threading/fork/signal interaction regressions are plausible.
- Resolver no-AAAA option changes query behavior; can alter application-visible DNS resolution outcomes.
- Build/config cleanups (`-z combreloc` removal and related loader path edits) may surface latent toolchain/environment edge cases.

## 7) Unresolved Cross-Chunk References

Items requiring chunk `00002` to complete:
- Final visible entry is truncated:
  - `2022-04-04` commit `1c225a2dd16f20d7fb04157b4ac8a3f284bd686a` (`sparc: Remove s_abs implementations`) cuts off mid file path (`sysdeps/sparc/sparc32/fpu/s...`).
  - Full file list and any subsequent symbol details are outside this chunk.
- Any commits older than the truncation point are not visible here and must be read from `chunk-f91317f76bd0-00002-of-00002`.
- Some very broad refactors (x86 IFUNC restructuring, arc4random lifecycle, mount API series) may have continuation/follow-up commits in the next chunk that are not visible in this byte range.

## 8) Merge Anchors for Per-File Synthesis (Later)

Useful anchors from this chunk for eventual full-file merge:
- Time span covered (visible): `2022-07-29` down to truncated `2022-04-04`.
- Dominant themes: glibc 2.36 release prep, LoongArch port introduction, Linux mount API wrappers, x86 ISA-level IFUNC restructuring, resolver `RES_NOAAAA`, arc4random redesign, locale/UTF-8 parser modernization.
- Structural note: chunk ends mid-entry, so final conclusions for April 2022 tail require chunk `00002` before full-file synthesis.

### Chunk 2: `chunk-f91317f76bd0-00002-of-00002`

# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-f91317f76bd0-00002-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.25`
- Byte range analyzed: `262144-377313` (only)
- Output: `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.25/chunk-f91317f76bd0-00002-of-00002_research.md`

## 1) Scope and Boundary

This chunk is a historical `glibc` ChangeLog segment (metadata of commits), not executable source itself.

Boundary observations from this exact byte slice:
- Start is **mid-entry** (continuation of a previous `2022-04-04` sparc fabs cleanup commit).
- First complete dated entry visible: `2022-04-04`.
- Last entry visible: `2022-02-03` (`Open master branch for glibc 2.36 development`).
- Approximate visible scale: `~344` dated entries, with very dense per-entry file/symbol annotations.

## 2) High-Level Content Map

Dominant themes in this chunk:
- Cross-architecture cleanup/removal of redundant math/string memory assembly variants:
  - `fabs/fabsf` removals on multiple architectures.
  - broad `bzero`/`bcopy` removal or consolidation.
- Intensive x86/x86_64 string/memory optimization and IFUNC dispatch churn:
  - add AVX2/EVEX `str{n}casecmp` paths.
  - remove old AVX or SSE2-specific variants in favor of generic/shared paths.
  - bug-fix and test expansion around `strncmp`/`wcsncmp` and RTM code paths.
- `getaddrinfo`/NSS refactor wave (many commits around lookup actions, allocation behavior, and failure handling).
- Dynamic linker/ELF loader transitions:
  - prelink support removal.
  - auxiliary vector parsing consolidation, then revert, then redo.
- Test framework and build-system maintenance:
  - nested container test support for unprivileged environments.
  - `.d` dependency generation fixes.
  - kernel version bumps in build/test scripts.
- Linux ABI and time64 fixes:
  - `__convert_scm_timestamps` conditional build logic corrected.

## 3) Visible APIs / Config / Data

## 3.1 Visible API and behavior surfaces

From visible commit annotations, user- or ABI-observable surfaces include:
- `realpath` behavior restoration for GNU extension cases (`ENOENT`, `EACCES`) in `stdlib/canonicalize.c`.
- `getaddrinfo` behavior adjustments:
  - explicit `EAI_MEMORY` handling on allocation failure.
  - leak/flow fixes in `AI_ALL` and NSS action handling.
- AArch64 hardware capability constants in `bits/hwcap.h`:
  - `HWCAP2_AFP`
  - `HWCAP2_RPRES`
- Resolver and NSS behavior hardening (errno preservation and action flow correctness).

Mostly-internal but important runtime surfaces:
- rtld/linker internals (`_dl_*`, relocation conflict logic, auxv parsing path).
- IFUNC selectors and implementation lists (`__libc_ifunc_impl_list`, `IFUNC_SELECTOR`) for x86 string routines.
- Linux timestamp conversion helper `__convert_scm_timestamps` compile-time gating.

## 3.2 Config/macros/constants visible

Notable conditional/config symbols in this chunk:
- `__TIMESIZE != 64` replaces older gating in `convert_scm_timestamps.c`.
- `RESOLVE_MAP` used widely in loader relocation path updates during prelink removal.
- `HAVE_AUX_VECTOR`, `SHARED`, `IS_IN (libc)` and related rtld/libc split guards in auxv/parser work.
- test/build knobs and fixes in `Makefile`/`Makerules`/`configure*` updates.

## 3.3 Data/metadata changes

- Widespread `Makefile` and benchmark metadata updates (`benchtests/*`, `sysdeps/*/Makefile`).
- `NEWS` and `version.h` updates for branch/version transition (`2.36` development opening).
- New test fixture roots/files for NSS and containerized test scenarios.

## 4) Control Flow and Behavioral Changes (Inferred)

Because this file is a ChangeLog, control-flow points are inferred from function/file notes:

- `getaddrinfo` pipeline is repeatedly reshaped:
  - lookup loops separated (`get_nss_addresses` extracted),
  - merge/continue actions adjusted,
  - allocation and error exits tightened (`EAI_MEMORY` cases),
  - NSS action tests added (`tst-nss-gai-actions*`).
- rtld startup/auxv path changes materially alter early process initialization flow:
  - `_dl_sysdep_start` argument parsing split and merged,
  - `dl-parse_auxv.h` introduced, removed (revert), then reintroduced (redo).
- Prelink removal simplifies relocation/conflict flow:
  - conflict-specific functions/files dropped (`dl-conflict.c`, `_dl_resolve_conflicts`, `_dl_build_local_scope`).
- x86 IFUNC dispatch/control paths for case-insensitive compare family changed multiple times:
  - AVX cleanup/removal,
  - AVX2/EVEX additions,
  - selector and implementation-list rewiring,
  - accompanying test/bench coverage increases.
- Test harness flow for containerized tests now detects/protects `/proc` assumptions via new support helper (`support_need_proc`) and container mount handling updates.

## 5) Dependencies and Couplings

Visible dependency structure in this chunk:
- Heavy architecture coupling under `sysdeps` (`x86_64`, `i386`, `s390`, `powerpc`, `sparc`, `alpha`, `ia64`, `hppa`, etc.).
- Tight rtld <-> arch machine header coupling during prelink and auxv work (`elf/*`, `sysdeps/*/dl-machine.h`, `dl-sysdep.c`).
- NSS/getaddrinfo logic coupled across `sysdeps/posix/getaddrinfo.c`, `nss/*`, and dedicated tests.
- Linux kernel interface coupling via:
  - updated syscall lists and kernel version references,
  - time64 handling conditions,
  - CPU feature / hwcap constant updates.
- Build-system coupling through `Makerules` + many per-subdir `Makefile` changes to dependency generation.

## 6) Risks and Maintenance Signals

Risk indicators visible in this slice:
- **Regression risk (high) in optimized assembly paths**:
  - repeated changes to `strcmp/strncmp/strcasecmp` AVX2/EVEX/RTM code and fallback glue.
- **Startup/loader fragility risk**:
  - auxv parsing got consolidate -> revert -> redo sequence in a short span, signaling complexity and sensitivity.
- **Behavioral compatibility risk**:
  - `realpath` GNU extension restoration and getaddrinfo action/error flow changes can alter observable outcomes for existing callers.
- **Cross-arch cleanup risk**:
  - removing many arch-specific `bzero/bcopy/fabs` implementations assumes generic paths preserve both performance and corner-case correctness.
- **Test environment sensitivity**:
  - explicit nested-container fixes imply existing tests were environment-fragile; infra assumptions remain a risk area.

## 7) Unresolved Cross-Chunk References

Unresolved because this worker was constrained to this byte range only:
- The chunk starts mid-entry (`<partial-from-previous-chunk>`), specifically a sparc `fabs` removal sequence. Full context/file list start is in chunk `00001`.
- Any causal chain preceding `2022-04-04` entry start is only partially visible at the boundary.
- Older historical context before `2022-02-03` is out of range and must be sourced from earlier bytes/chunks (if any).

## 8) Merge Notes for Later Per-File Synthesis

For eventual full-file merge (not performed here):
- Time span in this chunk: `2022-04-04` down to `2022-02-03`.
- Major thematic anchors:
  - x86 string/memory IFUNC and asm churn,
  - rtld prelink removal,
  - auxv parser transition/revert/redo,
  - NSS/getaddrinfo refactor and failure handling,
  - broad arch cleanup of legacy specialized routines,
  - test/build hardening and 2.36 branch-open metadata.
