# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.12

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.12`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.12/chunk-b6822b4b6f54-00001-of-00002_research.md` |
| 2 | 262144-358581 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.12/chunk-b6822b4b6f54-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b6822b4b6f54-00001-of-00002`

# Chunk Research Report

## Scope
- Worker slot: 20
- Chunk id: `chunk-b6822b4b6f54-00001-of-00002`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.12`
- Byte range analyzed: `0-262144`
- Nature of source: historical GNU libc changelog entries (not executable code itself), used to infer codebase changes.

## Coverage Summary
- Approximate lines in this chunk: 7,225
- Date span visible in this chunk: `2001-08-15` down to `2001-01-26`
- Entry headers in range: ~677
- Dominant subsystems mentioned by file refs:
  - `sysdeps` (arch/OS-specific implementations)
  - `iconvdata`, `iconv`, `locale`, `intl`
  - `elf`/dynamic loader
  - `math`, `posix`, `libio`, `stdlib`, `string`, `time`, `sunrpc`, `resolv`

This chunk captures intense pre/post `glibc 2.2.4` evolution (version bumps, symbol version exports, new tests, ABI/header cleanup, architecture ports/adjustments).

## Visible APIs / Config / Data

### 1) Public or semi-public API surface changes (visible in changelog statements)
- `stdio`/`libio` behavior and related entry points:
  - `_IO_fwide`, `perror`, `_IO_vswprintf`, `ungetwc`, `_IO_new_fgetpos`, `_IO_wfile_underflow` and wide-char stream handling fixes.
- `time` parsing/locale interactions:
  - `_nl_parse_alt_digit` (new function), `strptime_internal`, `__getdate_r` handling adjustments.
- `sunrpc` additions:
  - `svctcp_rendezvous_abort`, `svcunix_rendezvous_abort` new functions.
- `iconv` internals with behavior implications:
  - `__gconv_compare_alias_cache` added; `__gconv_lookup_alias` removed; cache/lookup/release flow touched (`__gconv_lookup_cache`, `__gconv_close_transform`, `__gconv_find_shlib`).
- Loader/runtime interfaces:
  - `dl_iterate_phdr` support added (files and symbol versioning updates mention it).
  - `sockatmark` added in socket subsystem (`socket/sys/socket.h`, `socket/Versions`).
  - `getgrouplist` added (`grp/Versions`).

### 2) Header/macro/type contract changes
- Macro/constant definitions adjusted or introduced:
  - `MATH_ERRNO`, `MATH_ERREXCEPT`, `_POSIX_TZNAME_MAX`, `__MAX_BAUD`, `HAVE_XCOFF`, `USE_NONOPTION_FLAGS`, `__ABI_TAG_VERSION`.
- Type/prototype conformance fixes:
  - `nfds_t` usage in poll API family; `hostent.h_length` type correction; `getnameinfo` flags as `unsigned int`; `sigev_notify_attr` typing fixes in Linux `siginfo` headers.
- Namespace/feature-test-guard cleanup across headers:
  - `poll.h`, `tcp.h`, `netdb.h`, `if.h`, `math.h`, X/Open and POSIX limit headers.

### 3) ABI/version map and release metadata changes
- Version bumps and symbol map activity are frequent:
  - `version.h (VERSION)` bumped (including to `2.2.4` within this range).
  - `Versions.def` adds `2.2.4` and other version-map adjustments.
  - Subsystem version files touched: `elf/Versions`, `socket/Versions`, `grp/Versions`, `stdio/Versions`, `sunrpc/Versions`, etc.
- `shlib-versions` and `Makerules/Makeconfig` edits indicate shared object build/link policy updates.

### 4) Data/config assets
- Locale/charmap/transliteration datasets and generators changed heavily:
  - New/updated iconv modules and aliases (`ISO-IR-209`, `MAC-SAMI`, `GEORGIAN-PS`, `GEORGIAN-ACADEMY`, `KOI8-T`, `CP10007`, etc.).
  - Locale data correctness/coverage updates (`C-monetary`, transliteration tables, collate/ctype/messages/time builders).
- Timezone and conformance datasets are touched repeatedly.

## Control Flow / Behavioral Themes

Because this is a changelog chunk, control flow is inferred from described edits rather than direct code execution traces.

### 1) Loader and startup path
- Multiple changes in `elf/rtld.c`, `elf/dl-load.c`, `elf/dl-open.c`, `elf/dl-reloc.c`, arch-specific `dl-machine.h` and startup assembly suggest loader control-flow stabilization:
  - Environment-variable processing (`_dl_next_ld_env_entry`, `process_envvars`) tuned.
  - SUID/rpath/hwcaps behavior tightened.
  - Static/shared and architecture-specific startup linkage evolved.

### 2) Locale/iconv resolution path
- Alias lookup/cache flow was refactored:
  - older alias lookup routine removed, replacement comparator/cache path introduced.
  - `findlocale` now routes through updated alias logic.
- Charset conversion table generation and loading test flow expanded, indicating increased conversion-path coverage and deterministic module behavior.

### 3) Stdio/wide-char and scan/format path
- Repeated fixes around wide-stream orientation, file position, seek/underflow, scanf/swscanf/vswprintf indicate previously fragile control paths for mixed narrow/wide operations and buffer-size edge cases.

### 4) Regex/fnmatch/getopt/test-driven loop
- `regex.c` and `fnmatch` loop logic plus many `bug-regex*` tests indicate iterative bug-fix loops driven by new regression tests.
- `getopt` non-option environment flag behavior gets conditionalized and cleaned, including environment sanitization behavior in Hurd init code.

## Dependencies and Build/Toolchain Signals
- Build-system/config dependencies changed broadly:
  - `configure.in`, `config.h.in`, `Makeconfig`, `Makerules`, subsystem `Makefile`s.
  - Toolchain checks and policies updated (GCC 3.x handling, gettext/makeinfo/bison checks, linker option probes).
  - AIX/XCOFF support paths added or refined.
- Cross-subsystem coupling visible:
  - `locale` <-> `iconv` alias/conversion dependency.
  - `elf` loader behavior tied to arch `sysdeps` and link rules.
  - Conformance data (`conform/data/*`) updated alongside headers to keep tests/spec alignment.

## Risks and Regression Hotspots (from visible changes)
- ABI risk:
  - Frequent symbol version map edits and exported symbol additions/removals can break downstream binary assumptions if mismatched.
- Loader/runtime risk:
  - Security-sensitive paths (SUID handling, env var parsing, relocation/global scope handling) were actively modified.
- Locale/iconv correctness risk:
  - Charset alias/cache and generated table changes can silently alter conversion results and locale resolution.
- Wide-char stdio risk:
  - Multiple fixes in stream orientation and scanning/formatting imply prior edge-case instability.
- Portability risk:
  - High churn across `sysdeps` for IA64, S390, MIPS, SPARC, ARM, Hurd, AIX can introduce architecture-specific regressions.
- Test fragility risk:
  - Many new tests were added to pin bugs; test environment conditionals (`perl`, shared/static gating, env vars like `TZDIR`) indicate nontrivial CI/runtime dependencies.

## Notable Test and Verification Additions in This Chunk
- Extensive additions/updates of regression tests:
  - `posix/bug-regex*.c`, `posix/tst-regex.c`, `posix/tst-fnmatch*`
  - `libio/tst-*` wide-char and fopen locale tests
  - `time/tst-strptime.c`, `time/tst-getdate.c`
  - `iconvdata/tst-table*.{c,sh}` and table-loading tests
  - `string/bug-strcoll1.c`, `string/tst-strxfrm.c`, `string/tst-strtok.c`
  - `stdlib/tst-setcontext.c`, `stdlib/bug-strtod.c`
  - `elf/restest2.c`, `dlfcn/tststatic.c`

This indicates strong reliance on regression tests to lock in behavior after refactors.

## Unresolved Cross-Chunk References
- This is `00001-of-00002`; unresolved items that need chunk 2 for completion:
  - Any changelog entries starting near the byte boundary tail (`2001-01-26` section) may continue in chunk 2.
  - Full narrative for version/ABI transitions across the entire file is incomplete from chunk 1 alone.
  - Some rename/remove chains (e.g., files moved across `sysdeps` trees, Versions reshuffles) may have follow-up corrections in chunk 2.
  - Final consistency of test additions vs. subsequent fixes cannot be fully confirmed without chunk 2.

## Constraints Followed
- No web browsing used.
- Analysis restricted to specified byte range.
- Only chunk report output file for this chunk was created/modified.
- No merged per-file report was generated.

### Chunk 2: `chunk-b6822b4b6f54-00002-of-00002`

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
