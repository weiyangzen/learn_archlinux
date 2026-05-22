# Chunk Research: `sources/base-system/glibc/ChangeLog.old/ChangeLog.12` (chunk-b6822b4b6f54-00002-of-00002)

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.12`
- Byte range analyzed: `262144-358581`
- Chunk nature: historical GNU libc changelog entries (mostly dated 2000-11-06 through 2001-01-26 in this slice)
- Boundary notes:
  - Chunk begins mid-entry (`* stdlib/strfmon.c: Likewise.`), so the opening change context is partially in the previous chunk.
  - Chunk ends at file footer (`See ChangeLog.11 for earlier changes.`), so this is the terminal chunk for this file.

## High-Level Role Of This Chunk
This chunk is not implementation source; it is a dense maintenance log describing API, ABI, portability, conformance, loader/runtime, libc math/locale/stdio behavior, and architecture-specific assembly updates. It documents what changed and where, including symbol-version and header/prototype work that directly affects external and internal interfaces.

## Visible APIs, Config, And Data

### Public API surface changes called out
- Locale/header structure:
  - Introduction of `bits/locale.h` and remapping of locale category constants through `__LC_*`.
  - `locale.h` / `langinfo.h` reorganization and corrected `YESSTR`/`NOSTR` preprocessor logic.
- POSIX/XPG6 conformance-visible changes:
  - `unistd.h` feature gating for APIs removed by XPG6.
  - Corrected return types for `usleep` and `sync`.
  - Exposure of `seteuid`/`setegid` for XPG6.
  - Added/updated `_SC_*` and `_PC_*` constants in `bits/confname.h`, with matching `sysconf/pathconf/fpathconf` handling.
- Word expansion:
  - `wordexp.c` moved to generic sysdeps with arch overrides (alpha/ia64/sparc64), and version map updates for those ports.
- Filesystem stats API plumbing:
  - `statvfs64`/`fstatvfs64` internal renaming to `__statvfs64`/`__fstatvfs64` and creation of `include/sys/statvfs.h` internal interface.
- PTY API:
  - Added `posix_openpt` declarations and implementations (`getpt.c` variants) plus symbol version export in `login/Versions`.
- Exit handler APIs:
  - Changelog shows churn/revert/reintroduction around `__cxa_on_exit` and related exit machinery (`ef_cxa2`), indicating active ABI coordination.
- NSS internal APIs:
  - Added internal helper interfaces such as `__nss_hostname_digits_dots`, `__nss_setent`, `getnssent`, `getnssent_r` and related macro/plumbing updates.
- RPC/SunRPC headers:
  - Added internal/public prototypes across `rpc/*.h`; introduced `include/rpc/des_crypt.h`.
- Kernel/syscall exposure:
  - Added `pivot_root` to Linux syscall tables and symbol versions.

### ABI/versioning and symbol-map changes
- New version tags and map edits appear repeatedly:
  - `GLIBC_2.2.2`, `GLIBC_2.2.1`, `GLIBC_2.2` added/updated in various `Versions` and `Versions.def` files.
  - Example removals/relocations: `lockf64` removal from `io/Versions`, movement of `getitimer` versioning for alpha Linux, sunrpc symbol removals.
- Multiple entries explicitly adjust aliasing and symbol compat behavior (`strto*`, `wcsto*`, NSS versioned symbol handling, AIX alias assembly rules).

### Configuration/build-system and toolchain data
- Conformance test infrastructure evolution:
  - `conformtest.pl` gained new options/behaviors (`--headers`, recursive includes, optional constants, macro string handling, XPG6 test handling).
  - Added conformance data for `stdint.h`, expanded `inttypes.h` expectations, and many correction passes in `conform/data/*`.
- Toolchain constraints:
  - Binutils version checks adjusted/commented/reintroduced.
  - GCC requirement raised to 2.95+.
  - Added `--enable-all-warnings` and `--with-oldest-abi=ABI` configuration paths.
  - `abi-versions.awk` and make rules updated to support oldest ABI derivation.
- Build/data updates:
  - Extensive iconv module/testdata additions (IBM932/943/922/1124/1129 etc.), locale alias/timezone data refreshes, and test suite growth in many subsystems.

### Internal data-structure and macro changes visible from notes
- Use of `__flexarr` introduced/expanded in internal structs (e.g., locale/iconv internals).
- Dynamic loader cache/hwcap data widened and normalized (`uint64_t` usage, `_DL_HWCAP_COUNT`, platform handling).
- Resolver state gained `nsinit` field in `struct __res_state` with matching init/send changes.
- Multiple header-level prototype mass-additions for internal interfaces to satisfy stricter compiler checks.

## Control Flow And Behavioral Impacts
Because this is a changelog, control flow is inferred from described behavior changes in runtime paths:

1. Dynamic loader (`elf/`) initialization/open/close/error paths were heavily reworked
- `_dl_open`, `_dl_close`, dependency mapping, profiling start, static-init hooks, auxv discovery, cache lookup, hwcap filtering, and init/fini dispatch macros were repeatedly adjusted.
- Several entries indicate ordering fixes (e.g., open count increments, NODELETE handling, object name/error-string ownership), which affect DSO lifecycle and unloading semantics.

2. Name/service resolution flows (`nss/`, `resolv/`, `inet/`)
- `getaddrinfo`/`getnameinfo` had a cluster of protocol/socktype/IPv6 scope-id correctness fixes.
- NSS enumeration and lookup macro paths (`getXX*`) were revised for h_errno handling and versioned symbols.
- Resolver initialization state handling updated via `nsinit`.

3. Locale/iconv/text processing flows
- `setlocale` adjusted to free category names consistently and bump message catalog counters appropriately.
- gconv module discovery/config/transliteration logic reworked (const-correctness, module replacement policy, built-in ASCII definitions, warning cleanup that often accompanies real signature tightening).
- `catgets` gained multibyte/SJIS catalog handling and dedicated tests.

4. Math/stdio/string behavior correctness
- Numerous edge-case fixes for `nextafter*`, `frexp*`, `scalb*`, `printf` floating/hex formatting, `strtod` thousands separator parsing, `mbrtowc` flush behavior, and `freopen` mode reset behavior.
- Many were paired with new tests (`tst-*`, `bug-*`, libm test adjustments), indicating behavior stabilization efforts.

5. Architecture-specific runtime paths
- Substantial assembly/sysdep updates across ia64, alpha, mips, s390, sh, powerpc, sparc, hurd, and aix for startup, setjmp/longjmp, mmap variants, syscall wrappers, FPU helpers, and relocation/runtime probing.

## Dependencies And Coupling
- Kernel/OS dependencies:
  - Linux-specific headers/syscalls/features (`mmap2`, `pivot_root`, auxv, errqueue, socket ancillary layout), plus parallel changes for Hurd and AIX.
- Toolchain dependencies:
  - GCC/binutils feature expectations drive many macro/prototype/attribute and build-rule changes.
- Cross-subsystem coupling is high:
  - Header/prototype edits in `include/` propagate into `elf/`, `nss/`, `sunrpc/`, `stdio`, `math`, and `sysdeps/*` trees.
  - Symbol map/version script changes are coupled to implementation file moves and alias rewrites.

## Risks And Potential Regressions
- ABI risk:
  - Frequent version-map edits, alias renames, and symbol exposure/removal can break compatibility if mismatched with binaries or ports.
- Loader/runtime fragility:
  - `_dl_*` lifecycle sequencing fixes suggest prior edge-case failures; subtle regressions in unload/init/error paths are plausible.
- Name resolution correctness/security risk:
  - Repeated `getaddrinfo/getnameinfo` fixes around protocol, flags, and scope IDs indicate historically fragile logic with user-visible failure modes.
- Port divergence risk:
  - Many per-arch assembly/sysdep changes done in parallel; behavior parity across architectures may drift.
- Conformance gating risk:
  - XPG6/POSIX visibility toggles can silently alter API availability depending on feature macros.
- Warning-cleanup side effects:
  - Large-scale prototype/signature/const edits may hide functional refactors; without full code context some are non-trivial semantic changes.

## Unresolved Cross-Chunk References
- Opening truncation:
  - First entry lines are continuation-only (`Likewise` style), so their initiating bullet and rationale are in `chunk-b6822b4b6f54-00001-of-00002`.
- Revert/follow-up chains:
  - Multiple entries reference “revert last patch”, typo follow-ups, and iterative fixes whose first cause may be outside this chunk.
- Version-story completeness:
  - Some ABI/symbol-map decisions likely began in earlier ranges; full causal timeline requires the first chunk.

## Chunk-Only Conclusion
This chunk captures intensive late-stage stabilization and portability work in glibc around early 2001: conformance gating (XPG6/POSIX), ABI/version-map choreography, dynamic loader correctness, resolver/NSS behavior hardening, and broad architecture-specific runtime assembly updates. The highest-impact items are those touching symbol versions, loader control paths, and network/name-resolution semantics, which have the greatest downstream compatibility and regression surface.
