# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.28

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.28`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.28/chunk-bea9aa241206-00001-of-00002_research.md` |
| 2 | 262144-307618 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.28/chunk-bea9aa241206-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bea9aa241206-00001-of-00002`

# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-bea9aa241206-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.28`
- Byte range analyzed: `0-262144` (only)
- Output: `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.28/chunk-bea9aa241206-00001-of-00002_research.md`

## 1) Scope and Boundary

This chunk is a **historical ChangeLog slice** for glibc, not direct implementation code. It records commit-level file/symbol changes.

Observed boundaries in this byte range:
- First visible entry: `2024-01-31`.
- Last visible entry header: `2023-08-29`.
- Chunk ends **mid-entry** with a truncated line (`COMMIT: 1`), so the final entry is incomplete and must continue in chunk 2.

Quantitative context from this chunk:
- Approximate dated entries/commits visible: `451`.
- Date span inside this chunk: `2023-08-29` through `2024-01-31`.
- Dominant touched area by file paths: `sysdeps/` (architecture and Linux-specific code).

## 2) What This Chunk Contains (High-Level)

Major themes visible:
- glibc 2.39 release prep and documentation refresh (`version.h`, `include/features.h`, `NEWS`, manuals, translations).
- Security fixes and advisories (notably `syslog` CVE fixes and advisory tooling updates).
- Linux process/spawn API expansion (pidfd-related APIs, cgroup-related spawn attributes, clone3 wrappers).
- Dynamic loader and TLS behavior corrections (constructor/destructor ordering, TLS access/performance, CET/PLT behavior).
- Cross-architecture syscall and ABI synchronization (Linux 6.7 syscall list updates, widespread `libc.abilist` updates).
- Architecture-specific correctness fixes (sparc/s390/riscv/sh/x86_64/hurd/etc).

Representative directory coverage:
- `sysdeps/*`, `elf/*`, `posix/*`, `stdlib/*`, `misc/*`, `string/*`, `nss/*`, `resolv/*`, `localedata/*`, `manual/*`, `scripts/*`, `advisories/*`.

## 3) Visible APIs, Config Surfaces, and Data Surfaces

Because this is a ChangeLog, API/config extraction is inferred from symbol and file annotations.

### 3.1 Public or user-visible API additions/changes explicitly listed

- Version macros:
  - `__GLIBC_MINOR__` modified; release/version bumped to 2.39.
- Linux pidfd/process APIs:
  - `pidfd_getpid` (new function; `sys/pidfd.h` updated).
  - `pidfd_spawn`, `pidfd_spawnp` (new functions behind `__USE_MISC`; Linux-specific spawn extensions).
- Spawn attribute extensions:
  - `POSIX_SPAWN_SETCGROUP` (new flag under `__USE_GNU`).
  - `posix_spawnattr_{get,set}cgroup_np` implementation added (`spawnattr_getcgroup_np.c`, `spawnattr_setcgroup_np.c`).
- Clone3 capability plumbing:
  - clone3 wrappers added for architectures (e.g., ARM, MIPS) plus `HAVE_CLONE3_WRAPPER`/`__ASSUME_CLONE3` surface adjustments.

### 3.2 ABI/versioning/config data surfaces

- `sysdeps/unix/sysv/linux/Versions` updated repeatedly in pidfd/spawn-related changes.
- Extensive multi-arch `libc.abilist` updates indicate exported symbol set/version-map churn across many Linux architectures.
- `scripts/build-many-glibcs.py` and syscall header lists updated for Linux 6.7 and toolchain behavior.

### 3.3 Security/advisory data surfaces

- Advisory records and formatting/tooling changed:
  - advisory files under `advisories/GLIBC-SA-*` updated/added.
  - `advisories/README` added.
  - `scripts/process-advisories.sh` added, `scripts/process-fixed-cves.sh` removed.
- CVEs explicitly referenced in this chunk include:
  - `CVE-2023-6246`, `CVE-2023-6779`, `CVE-2023-6780`, `CVE-2023-4527`, `CVE-2023-4806`, `CVE-2023-4911`, `CVE-2023-5156`.

## 4) Control Flow and Behavioral Changes (Inferred)

Key runtime/control-flow impact areas called out by function-level log entries:

- `misc/syslog.c::__vsyslog_internal`
  - multiple fixes for overflow classes (heap buffer overflow and integer overflow), implying changed bounds/size handling and message formatting control flow.

- `stdlib/qsort.c`
  - significant algorithm-path changes:
  - stable mergesort reinstated for `qsort` flow (`__qsort_r` path reworked, new `msort_with_tmp` and indirect sorting helpers).
  - heapsort two-element edge-case fix (`heapsort_r`), and cleanup of unused helpers.

- ELF loader lifecycle ordering and TLS:
  - destructor execution ordering changed to reverse constructor order (`_dl_close_worker`, `_dl_fini`, `call_init` related edits; `_dl_init_called_list` lifecycle changes).
  - TLS access and slot update behavior adjusted across `dl-open`, `dl-close`, `dl-tls`, and architecture-specific TLS routines.

- Spawn/pidfd execution path:
  - `__spawni`/spawn internal paths modified to support pidfd return and cgroup attributes, with broad new test coverage indicating behavioral branching for feature-detection/fallback paths.

- Architecture-specific dispatch/ifunc/control stubs:
  - s390/sparc/riscv/x86_64/sh entries show control-path adjustments in low-level assembly/glue and feature-conditional selection.

## 5) Dependencies and Couplings

Visible coupling layers in this chunk:

- Kernel and syscall surface coupling:
  - Linux 6.7 syscall list updates across many `arch-syscall.h` files.
  - pidfd/clone3/cgroup spawn behavior depends on kernel support and architecture wrappers.

- Toolchain/build coupling:
  - `build-many-glibcs.py` updates (binutils branch/version usage, UTC handling, pie defaults) reflect sensitivity to toolchain versions and configuration matrices.

- Architecture matrix coupling:
  - broad `sysdeps` and `libc.abilist` edits across aarch64/arm/mips/powerpc/riscv/s390/sparc/x86_64/etc imply high cross-arch integration coupling.

- Security process coupling:
  - advisory format automation scripts and advisory metadata become part of release/security workflow dependencies.

## 6) Risks and Maintenance Signals

Risk signals observable from this chunk:

- Memory safety and overflow surfaces:
  - repeated `syslog` CVE fixes in the same internal function suggest historically fragile formatting/allocation paths.

- ABI consistency risk:
  - very large simultaneous `libc.abilist`/`Versions` touch points across architectures increase risk of symbol drift/regression if any arch lags.

- Feature-gating complexity:
  - clone3/pidfd/cgroup additions introduce runtime and build-time conditionality; fallback behavior correctness is critical.

- Loader/TLS ordering sensitivity:
  - destructor ordering and TLS update logic are global runtime concerns; subtle ordering errors can produce hard-to-debug process lifecycle bugs.

- Architecture-specific assembly changes:
  - low-level sparc/s390/riscv/sh/x86_64 modifications carry platform-specific regression risk and often require targeted testing not visible in ChangeLog alone.

## 7) Unresolved Cross-Chunk References

Items requiring chunk 2 for completion:

- Final visible entry is truncated (`2023-08-29 ... COMMIT: 1`), so commit ID, message, and file/symbol list are incomplete.
- Any additional entries older than this truncation boundary are outside this chunk.
- Several entries suppress detailed file-level lists (for example, localedata mass updates), so complete impacted-file enumeration may continue in later bytes/entries.

## 8) Notes for Eventual Per-File Merge (Not Produced Here)

When combining chunk reports later:
- Treat this chunk as the 2.39 release-prep and security/API-expansion window.
- Preserve separation between:
  - public API/ABI surface changes (`pidfd_*`, spawn extensions, version macros),
  - internal control-flow/runtime changes (loader/TLS/qsort/syslog),
  - process/documentation metadata (advisories, NEWS/manuals/translations).
- Resolve the truncated `2023-08-29` entry from chunk 2 before any final conclusions.

### Chunk 2: `chunk-bea9aa241206-00002-of-00002`

# Chunk Research Report

- Worker slot: 8
- Chunk id: `chunk-bea9aa241206-00002-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.28`
- Byte range analyzed: `262144-307618`
- Scope note: This report is derived only from visible ChangeLog content in this byte slice.

## Coverage Snapshot

- Entry count in slice: 92
  - 91 dated entries (`2023-07-31` to `2023-08-29`)
  - 1 undated partial preamble entry at start of slice (cross-chunk carry-over)
- File touch lines in slice: 344
- Unique files mentioned: 218
- Symbol/function/macro lines mentioned: 455

## High-Level Change Themes

1. LoongArch multiarch/ifunc expansion across string/memory routines.
2. HTL/Hurd pthread symbol movement from `libpthread` forwarding into `libc`.
3. Linux UAPI constant updates (kernel 6.3/6.4 constants in glibc headers).
4. Build/config pipeline updates (`-Wall` defaults, warning option removal, toolchain minimums).
5. Ongoing `alloca` removals in parser/stdio/resolver tooling paths.
6. Runtime/linker diagnostics and nscd correctness fixes.
7. `malloc` memalign algorithm/control-flow changes (bug 30723 evolution).

## Visible APIs, Config, and Data Changes

## Public/ABI or Header-Level Additions

- `sysdeps/unix/sysv/linux/bits/fcntl-linux.h`
  - New `F_SEAL_EXEC` under `__USE_GNU`.
- `sysdeps/unix/sysv/linux/netpacket/packet.h`
  - New `PACKET_VNET_HDR_SZ`.
- `sysdeps/unix/sysv/linux/bits/in.h`
  - New `IP_PROTOCOL`.
- `sysdeps/unix/sysv/linux/*/sys/ptrace.h` + shared ptrace headers
  - Added `PTRACE_SET_SYSCALL_USER_DISPATCH_CONFIG` and `PTRACE_GET_SYSCALL_USER_DISPATCH_CONFIG`.
  - Added `__ptrace_sud_config` in `bits/ptrace-shared.h`.
- `elf/elf.h` (LoongArch relocations)
  - Added relocation constants `R_LARCH_DELETE`, `R_LARCH_ALIGN`, `R_LARCH_PCREL20_S2`, `R_LARCH_CFA`, `R_LARCH_ADD6`, `R_LARCH_SUB6`, `R_LARCH_ADD_ULEB128`, `R_LARCH_SUB_ULEB128`, `R_LARCH_64_PCREL`.

## Symbol/ABI Movement (HTL/Hurd)

A sequence of commits moves pthread-related entry points into `libc` from HTL forwarding/libpthread plumbing:

- `pthread_attr_setdetachstate`
- `pthread_attr_getdetachstate`
- `pthread_attr_setschedpolicy`
- `pthread_attr_getschedpolicy`
- `pthread_attr_setinheritsched`
- `pthread_attr_getinheritsched`
- `pthread_attr_getschedparam`
- `pthread_setschedparam`
- `pthread_getschedparam`
- `pthread_equal`

Consistent touched files across this sequence:

- `htl/Makefile`, `htl/Versions`, `htl/forward.c`, `htl/pt-initialize.c`
- `sysdeps/htl/pthread-functions.h`
- `sysdeps/mach/hurd/*/libpthread.abilist`

Observed intent from changelog text:

- `FORWARD` macros reduced/removed in `htl/forward.c`.
- `__pthread_*` function table entries removed/updated in `pthread-functions.h`.
- ABI list adjustments for Hurd i386/x86_64 indicate exported-symbol surface changes.

## Internal API/Macro and Config Changes

- LoongArch asm/config:
  - Redefined `LEAF`/`ENTRY`; new `LEAF_IMPL`, `LEAF_NO_ALIGN`, `ENTRY_NO_ALIGN` in `sysdeps/loongarch/sys/asm.h`.
  - `INIT_ARCH` additions/updates in LoongArch and PowerPC paths.
  - LoongArch minimum binutils requirement introduced (NEWS/configure/configure.ac/config.h.in/dl files).
- PowerPC hwcap tunables:
  - `sysdeps/powerpc/cpu-features.{c,h}` deleted and rehomed under `sysdeps/unix/sysv/linux/powerpc/`.
  - Tunable path updates (`dl-tunables.list`, `hwcapinfo.c`, `ifunc-impl-list.c`, `init-arch.h`).
- Build flags/configure:
  - `--enable-all-warnings` removed.
  - `-Wall` restored to default CFLAGS.

## Data/Locale/Charset Assets

- `localedata/charmaps/GB18030` modified for GB18030-2022 support.
- Emoji transliteration support introduced:
  - New `localedata/locales/translit_emojis`
  - `translit_neutral` updated
  - New test `localedata/tst-iconv-emojis-trans.c`

## Control-Flow and Behavioral Changes (Visible from ChangeLog)

## Memory allocation path (`malloc/malloc.c`)

- `bug 30723` appears in two opposite-direction commits:
  - `2023-08-11`: enable remainder merging in memalign, adding helper flow:
    - `_int_free_merge_chunk`
    - `_int_free_create_chunk`
    - `_int_free_maybe_consolidate`
  - `2023-08-15`: remove bin scanning from memalign and remove `chunk_ok_for_memalign`.
- Inferred control-flow impact:
  - Allocation/remainder handling path in `_int_memalign` and `_int_free` was restructured rapidly within days, indicating active stabilization/refinement.

## nscd behavior

- `nscd: Do not rebuild getaddrinfo (bug 30709)`:
  - `nscd/gai.c` deleted.
  - Netlink timestamp bump logic moved so nscd owns it in `nscd/connections.c` (`__bump_nl_timestamp` new there).
  - nscd-specific definitions removed from `check_pf` headers/impls.
- `nscd: Skip unusable entries in first pass in prune_cache (bug 30800)`:
  - `prune_cache` modified to ignore unusable entries in first pass.
- Inferred control-flow impact:
  - Cache pruning and addrinfo invalidation/update paths were tightened to avoid unnecessary work and improve correctness.

## ld.so/ELF diagnostics

- Added documentation and syntax-check test for `ld.so --list-diagnostics` output.
- Follow-up Linux fix avoids conflicting types in diagnostics auxv printing (`print_auxv`).
- ELF proxy-object constructor behavior updated (`Do not run constructors for proxy objects`).

## Multiarch dispatch / IFUNC

Heavy LoongArch and PowerPC updates indicate control-flow changes in runtime dispatch:

- LoongArch: introduction/extension of ifunc resolver selection for:
  - `strlen`, `strnlen`, `strcmp`, `strncmp`
  - `memcpy`, `memmove`, `memset`, `memcmp`
  - `memchr`, `memrchr`, `rawmemchr`
- PowerPC: tunables-driven hwcap influence changes resolver/environment behavior.

## Dependencies and Integration Points

## External Toolchain/Kernel Dependencies

- Binutils dependency tracking in this chunk:
  - LoongArch minimum binutils version requirement added.
  - Build automation switched to binutils 2.41 branch (`build-many-glibcs.py`).
- Kernel UAPI sync level moved to Linux 6.4 in tests/constants:
  - Affects ptrace, packet, INET constants, and const validation scripts.
- Math build dependency updates:
  - `build-many-glibcs.py` updated to GMP 6.3.0 and MPFR 4.2.1.

## Internal Cross-Subsystem Dependencies

- IFUNC expansion couples:
  - arch feature detection (`cpu-features`, `INIT_ARCH`) with resolver lists (`ifunc-impl-list.c`) and assembly variants.
- HTL symbol moves couple:
  - forwarding tables (`htl/forward.c`), version scripts, abi lists, and initialization routines.
- nscd changes couple:
  - `inet/check_pf.c`, `sysdeps/unix/sysv/linux/check_pf.c`, and `nscd`-local timestamp handling.

## Risk Assessment

## Functional/Behavioral Risk

- Rapid sequence on `malloc` memalign behavior (enable merge then remove bin scanning) indicates churn in sensitive allocator logic; regression risk exists for corner-case alignment/free patterns.
- nscd cache invalidation/pruning changes can affect stale-entry behavior and cache coherency.
- ELF constructor/diagnostics changes alter startup/tooling-observability paths; potential compatibility risk with scripts parsing diagnostics output.

## ABI/API Risk

- HTL pthread symbol migration into `libc` with `libpthread.abilist` edits is ABI-sensitive for Hurd targets.
- New Linux constants are additive but can surface header mismatch expectations in mixed-kernel/header environments.

## Architecture-Specific Risk

- LoongArch IFUNC proliferation introduces resolver correctness and feature-detection dependency risk (especially LASX/LSX path selection and fallback semantics).
- PowerPC hwcap/tunable refactor changes CPU capability interpretation path and can alter selected implementations.

## Build/Toolchain Risk

- LoongArch minimum binutils and static PIE configure logic changes may break older bootstrap/toolchains.
- `-Wall` default re-introduction can surface new warnings as build failures in warning-as-error environments.

## Unresolved or Cross-Chunk References

1. **Partial preamble commit at slice start**
   - Commit ID visible: `493622f4f9048ffede3fbedb64695efa49d662a`.
   - Subject/files visible, but date/author header is missing in this chunk.
   - Requires previous chunk to fully attribute and contextualize.

2. **Potentially truncated middle content in raw terminal print**
   - A prior direct print was truncated by tool output limits.
   - Structured re-parse of the same byte range was used to recover commit list and file/symbol metadata.
   - No additional out-of-range data was consulted.

3. **Bug/intent context depends on neighboring chunks or full repo history**
   - Examples: `BZ #30723`, `BZ #30709`, `BZ #30643`, `BZ #30694`, `BZ #30243`.
   - This chunk names the fixes but not full rationale/test outcomes; deeper root-cause narratives likely span other changelog regions/commits.

## Notable Commit Groups in This Slice

- LoongArch multiarch ifunc rollout and follow-up (Aug 14, 17, 24, 29).
- HTL pthread-forwarding unwind into libc (dense batch on Aug 24).
- Kernel 6.4 UAPI/header refresh (Aug 1 and Aug 8).
- `alloca` elimination sweep across argp/gencat/resolv/stdio/fxprintf (Aug 1-28).
- `malloc` memalign bug 30723 iterative adjustments (Aug 11 and Aug 15).

## Constraints Compliance

- Research limited to the specified byte range only.
- No web browsing used.
- Output written only to chunk report path under `Docs/researches/chunks/...`.
- No per-file merged report created.
