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
