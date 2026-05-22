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
