# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.13

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.13`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.13/chunk-c07f5fe3070d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.13/chunk-c07f5fe3070d-00002-of-00003_research.md` |
| 3 | 524288-527717 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.13/chunk-c07f5fe3070d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c07f5fe3070d-00001-of-00003`

# Chunk Research Report

- Worker slot: `24`
- Chunk id: `chunk-c07f5fe3070d-00001-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.13`
- Byte range: `0-262144`
- Extracted chunk size: `262144` bytes

## Scope And Evidence Type
- This chunk is changelog prose (not implementation source code), so all findings are derived from recorded edits and file/function mentions.
- Parsed chunk-local coverage:
  - `6552` lines in this byte range.
  - `421` dated changelog entries.
  - First visible entry date: `2002-10-03`.
  - Last visible entry date in this chunk: `2002-05-16`.
- The last line is truncated mid-path (`* soft-fp/op-`), so this chunk ends in the middle of an entry.

## Visible APIs, Config, And Data Surfaces

### Public/Internal API and symbol surfaces explicitly mentioned
- Syscall and libc entry points repeatedly touched:
  - `__xstat`, `__fxstat`, `__lxstat`, `__xstat64`, `__fxstat64`, `__lxstat64`
  - `sendfile`, `sendfile64`, `readahead`
  - Internal syscall aliases like `__fork_internal`, `__fcntl_internal`, `__close_internal`, `__dup2_internal`, `__connect_internal`, `__chown_internal`
- Dynamic loader interfaces and internals:
  - `_dl_start`, `_dl_start_final`, `dl_main`, `_dl_addr`, `_dl_map_object_from_fd`
  - machine relocation paths such as `elf_machine_rela` and `elf_machine_rel`
- TLS-facing symbols/macros and relocation classes:
  - `USE_TLS`, `HAVE___THREAD`, `TLS_INIT_TP`, `__libc_setup_tls`
  - relocation constants including `R_X86_64_DTPMOD64`, `R_X86_64_DTPOFF64`, `R_X86_64_TPOFF64`
  - temporary ld.so handling notes for `R_ALPHA_NONE` and `R_IA64_NONE`
- Locale and extended-locale APIs mentioned in versioning/moves:
  - `__uselocale`, `strptime_l`, `__strptime_l`, `strftime_l`, `__strftime_l`, `wcsftime_l`, `__wcsftime_l`
- Regex and iconv internals with correctness fixes:
  - regex internals such as `re_string_realloc_buffers`, `parse_bracket_exp`, `sift_states_bkref`
  - iconv loop handlers and `iso-2022-jp` conversion logic

### ABI/version script and release metadata
- Heavy version-script churn across `Versions` files and `Versions.def`.
- Repeated mentions of nodes `GLIBC_2.0`, `GLIBC_2.1`, `GLIBC_2.2`, `GLIBC_2.2.6`, `GLIBC_2.3`, and `GLIBC_PRIVATE`.
- Explicit exports in this chunk include:
  - `sysdeps/unix/sysv/linux/Versions`: export `readahead` and `sendfile64`.
  - `ctype/Versions`: export `isctype`/`__isctype` for `GLIBC_2.3`.
  - `sunrpc/Versions`: export `__libc_tsd_RPC_VARS` (`GLIBC_PRIVATE`).
- `version.h (VERSION)` bumps appear multiple times in this chunk (`2.2.91` -> `2.2.92` -> `2.2.93` -> `2.2.94` -> `2.3` in changelog chronology ordering).

### Build/configuration controls
- Configure/config macros explicitly mentioned:
  - `NO_HIDDEN`, `HAVE_HIDDEN`, `HAVE_PROTECTED`
  - `DO_STATIC_NSS` for `--disable-shared`
  - `PI_STATIC_AND_HIDDEN` checks on IA-64
- Build-system files frequently touched:
  - `configure.in`, generated `configure`, `config.h.in`, many `Makefile` updates.

### Architecture/data-layout surfaces
- Cross-arch data layout and compat markers:
  - `__WORDSIZE_COMPAT32`, `bits/wordsize.h` splits/moves, `utmp/utmpx` additions, route/stat/ipc struct adjustments.
- Large architecture spread in this chunk:
  - `x86_64`, `i386`, `ia64`, `alpha`, `s390`, `sparc`, `powerpc` (including `powerpc64`), `mips`, `hppa`, `sh`, `hurd/mach`.

## Control Flow And Behavioral Notes (Inferred From Changelog Text)
- No executable control flow is directly present in this file; behavior is inferred from change descriptions.
- Inferred high-impact control-flow themes:
  - Dynamic loader startup path refactoring around `_dl_start` / `_dl_start_final` / `dl_main`, especially TLS initialization timing and bootstrap-map handling.
  - Conditionalized runtime behavior on feature/arch gates such as `USE_TLS && HAVE___THREAD` and `STAT_IS_KERNEL_STAT`.
  - Syscall wrapper routing changes (`sendfile*`, `readahead`, stat-family wrappers) including aliasing/version-node placement and architecture-specific syscall list rewiring.
  - Regex execution-path and buffer-management fixes indicating parser-state/edge-condition corrections.
  - Iconv loop error-path hardening and bounds/safety checks.

## Dependency And Coupling Signals
- Strong `sysdeps` coupling dominates this chunk, indicating platform- and kernel-dependent behavior changes.
- Notable subsystem couplings:
  - `elf/` + `sysdeps/*/dl-*` + TLS machinery (`libc-tls.c`, `dl-tls.c`, rtld).
  - `locale/`, `time/`, `ctype/` linked by `_l` APIs and versioned symbol exposure.
  - `io/` + Linux syscall lists for `sendfile64`/`readahead` rollout.
  - `nss/`, `resolv/`, `sunrpc/` touching TLS and symbol-version surfaces.
- Evidence of broad mechanical propagation (`Likewise.` waves) increases dependency on consistent multi-arch edit replication.

## Risks Identified (Chunk-Local)

### 1) ABI compatibility risk
- Frequent symbol movement between version nodes and `GLIBC_PRIVATE` can create compatibility regressions if inconsistently applied across architectures/libraries.

### 2) Loader/TLS startup fragility
- Repeated rtld + TLS initialization edits suggest historically unstable early-startup paths with high crash potential if ordering/regression occurs.

### 3) Cross-architecture divergence risk
- Extensive arch-specific duplicates (many `Dist`, `Versions`, `syscalls.list`, and per-arch source files) create risk of partial propagation.

### 4) Data-layout mismatch risk
- Wordsize, stat, utmp, ipc, route structure adjustments imply binary-interface sensitivity for 32/64-bit interoperability.

### 5) Input/bounds safety risk
- Multiple mentions of buffer overrun/overflow prevention and conversion/parser fixes indicate historically vulnerable boundary logic.

## Unresolved Cross-Chunk References
- Tail truncation is explicit in this chunk:
  - Final visible line ends at `* soft-fp/op-` after entries defining `_FP_FRAC_CLEAR_OVERP_1`, `_2`, `_4`.
  - Completion of this entry is in `chunk-c07f5fe3070d-00002-of-00003`.
- Additional unresolved continuity items to confirm in later chunks:
  - Any unfinished `Likewise` propagation blocks cut by this boundary.
  - Full closure of the final `2002-05-16` entry set.

## High-Signal Summary
- This chunk captures a major transition window toward `GLIBC_2.3`, with concentrated churn in TLS/rtld startup, symbol versioning, arch ports (notably powerpc64/x86_64-era bring-up), syscall wrapper/export surfaces (`sendfile64`, `readahead`), and parser/conversion correctness hardening (regex/iconv).
- Because source code bodies are not included here, implementation truth for these changes must be validated in the referenced files, while this report records the change-intent and coupling/risk map from this byte range only.

### Chunk 2: `chunk-c07f5fe3070d-00002-of-00003`

# Chunk Research Report

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.13`
- Chunk id: `chunk-c07f5fe3070d-00002-of-00003`
- Byte range: `262144-524288` (exactly 262144 bytes)
- Line count in extracted chunk text: ~7179
- Date span visible in this chunk: `2002-05-20` down to `2001-08-16`
- Entry count (date headers matched): ~610

## Boundary Integrity Notes
- The chunk **starts mid-entry** (first visible lines are continuation text for soft-fp macro work in `soft-fp/op-common.h` such as `_FP_PACK_CANONICAL` / `_FP_FROM_INT` behavior changes).
- The chunk **ends at/near a boundary** with a trailing date line (`2001-08-16  Ulrich Drepper`) that appears incomplete relative to normal full entry structure.
- Therefore, some “Likewise” and continuation statements at both ends may depend on neighboring chunks.

## High-Level Change Themes In This Chunk
- Dynamic loader / rtld rework dominates (`elf/*`, `sysdeps/*/dl-*`, `include/link.h`, `sysdeps/generic/ldsodefs.h`).
- Major TLS introduction and stabilization in the loader/runtime.
- Symbol versioning policy changes (`GLIBC_2.2.5`, `GLIBC_2.2.6`, `GLIBC_2.3`, `GLIBC_PRIVATE`) across many components.
- Broad architecture enablement and churn, notably very large x86_64 bring-up plus ia64/s390/sparc64/powerpc/sh updates.
- libio/stdio consolidation and stdio tree removal in favor of `libio`/`stdio-common` layout.
- Large iconv and locale expansion (new charsets/modules/tests, locale archive machinery).
- Hurd/Mach compatibility and ABI maintenance work is extensive.

## Approximate Subsystem Footprint (by touched path prefix in this chunk)
- `sysdeps/*`: highest by far (architecture, ABI, loader, syscalls)
- `elf/*`: very high (loader and TLS internals)
- `iconvdata/*`, `locale/*`, `libio/*`, `sunrpc/*`, `nss/*`, `hurd/*`, `mach/*`, `resolv/*`: all heavily active

## Visible APIs, ABI, Config, and Data Changes

### Public/Exported ABI and Versioning
- Version sets added/updated repeatedly:
  - `Versions.def` adds/adjusts `GLIBC_2.2.5`, `GLIBC_2.2.6`, `GLIBC_2.3`, and `GLIBC_PRIVATE` handling.
  - `elf/Versions`, `hurd/Versions`, `mach/Versions`, `string/Versions`, `iconv/Versions`, `nss/Versions`, `resolv/Versions`, etc. updated.
- Movement of numerous symbols to `GLIBC_PRIVATE` is explicitly documented (notably loader, iconv internals, NSS internals, various subsystem-private hooks).
- Explicit export additions include (examples visible in chunk):
  - `__tls_get_addr` in `ld` versions.
  - `_dl_allocate_tls`, `_dl_deallocate_tls`, `_dl_tls_symaddr` (internal/export surface transitions noted).
  - `__strsep` export under `GLIBC_2.2.5`.
  - Hurd/Mach symbol additions (`__errno_location`, `_hurd_*`, `__mach_msg_destroy`, `mig_strncpy`, etc.).

### Loader/Internal API Surface and Alias Policy
- Frequent conversion to hidden/internal aliases (`INTDEF`, `INTUSE`, `attribute_hidden`, `_internal` aliases).
- Loader call/prototype changes are explicitly tracked:
  - `_dl_lookup_symbol`/`_dl_lookup_symbol_skip` signature and use-path updates.
  - `_dl_map_object_deps` prototype changed to include new mode/open semantics.
  - `_dl_map_object_from_fd`, `_dl_new_object`, `_dl_relocate_object`, `_dl_close`, `dl_main`, `_dl_start`, `_dl_start_final` repeatedly adjusted.
- Many syscall wrappers add internal aliases via `syscalls.list` updates (e.g., internal `__foo` forms), tightening internal call routing.

### Build/Configure Flags and Policy
- `configure.in`: removal of `--enable-libio` and associated `@stdio@` substitution path.
- `configure.in`: addition of `--without-tls` (with follow-on build logic and conditional code paths).
- Platform-specific configure checks expanded (Mach header/feature probing, architecture checks, unwind features).
- Linux configure warns against installation under `/usr/local`.

### Data / Tables / Charset Assets
- Major charset expansion and maintenance in `iconvdata`:
  - New modules and testdata for `ISO-2022-JP-3`, `EUC-JISX0213`, `SHIFT_JISX0213`, `TCVN5712-1`, `ARMSCII-8`, IBM11xx/IBM9xx variants.
  - Added `.precomposed` and `.irreversible` data files.
  - `gconv-modules`, `TESTS`, table test scripts updated heavily.
- Locale archive infrastructure introduced:
  - `locale/locarchive.h` and `locale/programs/locarchive.c` added.
  - `localedef` gains archive-related options (`--no-archive`, `--list-archive`) and refactored archive flow.

## Control-Flow and Runtime Behavior Changes (Visible)

### Dynamic Loader Object Lifecycle
- `dlopen`/`dlclose` and dependency graph management evolve significantly:
  - `dl_open_worker` and `_dl_close` modifications for TLS-aware lifecycle, generation handling, and cleanup conditions.
  - `_dl_map_object_deps` behavior changes around scope initialization, filter handling, and local-scope/prelink logic.
  - `_dl_map_object_from_fd` repeatedly adjusted for SONAME handling, PT_TLS parsing/assignment, scope handling, and object-list behavior.
- Link-map and scope structures are actively refactored (`struct link_map` fields added/removed/renamed around scope, lookup cache, TLS metadata).

### TLS Initialization and Access Path
- New TLS framework files and runtime paths are added and then iteratively corrected:
  - `sysdeps/generic/dl-tls.c`, `dl-tls.h`, `tls.h`; arch `dl-tls.h` files.
  - `_dl_determine_tlsoffset`, `_dl_next_tls_modid`, `_dl_allocate_tls`, `_dl_deallocate_tls`, `_dl_tls_symaddr`, `__tls_get_addr` paths adjusted across many entries.
- Loader startup sequencing changes:
  - `dl_main` / `_dl_start_final` move TLS-related setup earlier and adjust DTV/static TLS initialization semantics.
  - Generation counters and slotinfo list behavior are revised to avoid stale/incorrect DTV state.
- Extensive TLS tests (`elf/tst-tls*`, `tst-tlsmod*`, `tls-macros.h`) are introduced and expanded.

### Relocation/Lookup/Conflict Paths
- Lookup and relocation performance/safety updates include:
  - cache handling changes in `_dl_lookup_symbol` and `_dl_relocate_object`.
  - conflict handling updates in `dl-conflict`/`dl-reloc`/`do-lookup` paths.
  - several architecture `dl-machine.h` implementations corrected (rela/rel relative handling, lazy relocation, runtime setup).

### stdio/libio Flow
- Legacy `stdio/*` tree removal and migration toward `libio`/`stdio-common` changes behavior surfaces and internal call points.
- `libio` functions (`_IO_new_file_close_it`, `_IO_new_fdopen`, `_IO_file_underflow_mmap` etc.) receive correctness and visibility updates.

### Hurd/Mach Signal/RPC/Startup Paths
- Significant Hurd/Mach control-path maintenance:
  - signal/exception translation paths (`exc2signal`, `sigwait`, `_hurd_internal_post_signal`, fault catchers).
  - startup/init paths (`init-first.c`, `set-init` move, environment/argc setup).
  - MIG-related build/header/prototype handling and message-type correctness.

## Dependencies and Coupling Visible In Chunk
- `elf` loader core is tightly coupled with:
  - `include/link.h` structures,
  - `sysdeps/generic/ldsodefs.h` global state,
  - arch `sysdeps/*/dl-machine.h` semantics,
  - `syscalls.list` and syscall wrapper aliasing.
- TLS support couples loader core with arch-specific ABI hooks (`dl-tls.h`, reloc macros, calling conventions).
- Version scripts (`Versions.def`, per-subdir `Versions`) are cross-cutting constraints across libc/ld/auxiliary libs.
- Locale and iconv expansions couple code generation/tests/modules/data tables.
- Hurd/Mach path depends on generated interfaces (MIG) and platform headers detected in configure.

## Risks and Potential Regression Areas
- ABI/version-script churn risk:
  - Symbol moves into `GLIBC_PRIVATE` and version set reshuffling can break consumers expecting older visibility/version bindings.
- Loader/TLS correctness risk:
  - Frequent sequencing and state-management changes (`dl_tls_generation`, slotinfo lists, DTV/static TLS sizing, dlopen/dlclose interaction) indicate high fragility.
- Multi-architecture drift risk:
  - Simultaneous updates across ia64/s390/sparc64/powerpc/sh/x86_64 increase probability of architecture-specific regressions.
- x86_64 bring-up risk:
  - Massive initial import of sysdeps and ABI headers/syscalls implies immature edge-case coverage at this point.
- stdio/libio consolidation risk:
  - Removal/moves of many stdio files may introduce behavior changes in buffering, locking, and corner-case I/O flows.
- Charset/locale data risk:
  - Large additions and table rewrites (JISX0213, IBM variants, TCVN, ARMSCII, GB18030 updates) carry conversion-correctness and reversibility risks.
- Hurd/Mach compatibility risk:
  - Many low-level signature/type/fallback changes suggest ongoing ABI cleanup where subtle breakage is plausible.

## Notable Concrete Artifacts Visible In This Chunk
- New/removed files (selected examples):
  - New: `sysdeps/generic/dl-tls.c`, `sysdeps/generic/dl-tls.h`, `sysdeps/generic/tls.h`, `elf/tls-macros.h`, many `elf/tst-tls*` tests.
  - New: huge `sysdeps/unix/sysv/linux/x86_64/*` and `sysdeps/x86_64/*` file sets (syscall ABI, headers, fpu/math, startup, loader pieces).
  - Removed: large `stdio/*` set and some legacy sysdeps stdio glue files.
  - New locale archive files: `locale/locarchive.h`, `locale/programs/locarchive.c`.
  - New iconv modules/data for several encodings; corresponding tests and module definitions.

## Unresolved Cross-Chunk References
- Beginning fragment references soft-fp macro logic without full surrounding entry context.
- End-of-chunk final date heading likely truncates entry details.
- Many “Likewise” or continuation references may rely on earlier/later chunk context for full rationale.
- Full causal chains for some large refactors (e.g., complete stdio migration narrative, full x86_64 bring-up sequence) span beyond this byte range.

## Worker Constraints Compliance
- Researched only the specified byte range from `ChangeLog.13`.
- No web browsing used.
- Output written only to chunk report path requested.
- No merged per-file report generated.

### Chunk 3: `chunk-c07f5fe3070d-00003-of-00003`

# Chunk Research Report

- Worker slot: `16`
- Chunk id: `chunk-c07f5fe3070d-00003-of-00003`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.13`
- Byte range: `524288-527717`
- Method: byte-bounded extraction of exactly this range only.
- Boundary note: the chunk starts mid-entry (leading line fragment is ` <drepper@redhat.com>`), so the first entry header/date is not fully visible in this chunk.

## Visible APIs / Config / Data

### API-level changes recorded
- `posix/regex.c` under `_LIBC`:
  - `convert_mbs_to_wcs`: `mbrtowc` -> `__mbrtowc`.
  - Also uses internal symbols `__iswctype`, `__wcslen`, `__wcscoll` instead of public counterparts.
- `sysdeps/unix/sockatmark.c`:
  - `sockatmark`: `ioctl` -> `__ioctl`.
- `sysdeps/unix/sysv/linux/gai_sigqueue.c`:
  - `__gai_sigqueue`: `getuid` -> `__getuid`.
- `stdio-common/perror.c`:
  - `perror`: `close` -> `__close` in one entry.
  - Later entry: implementation changed to standard-conformant orientation behavior.
- `iconv/gconv_cache.c`:
  - `__gconv_load_cache`: `close` -> `__close`.
  - `find_module`: adds `#ifndef STATIC_GCONV`.
- `libio/freopen.c`, `libio/freopen64.c`:
  - switch to `__close`.
- `include/wchar.h`:
  - adds prototypes for `__fwprintf` and `__vfwprintf`.
- `libio/fwprintf.c`:
  - defines `__fwprintf`.
- `stdio-common/vfprintf.c` with `COMPILE_WPRINTF`:
  - defines `__vfwprintf`.
- `libio/tst-ungetwc2.c`:
  - `main`: `str` declared `const`.
- s390 context handling:
  - `sysdeps/unix/sysv/linux/s390/s390-32/getcontext.S` and `s390-64/getcontext.S`: `__getcontext` stores access registers in `ucontext`.
  - `.../setcontext.S`: `__setcontext` loads access registers from `ucontext`.
  - `.../ucontext_i.h`: adjusts `SC_xxx` offsets.
  - `.../sys/ucontext.h`: fixes `ucontext` layout.

### Build/config and test changes
- `iconv/Makefile`: fixes `gconv_cache.c` CFLAGS.
- `stdio-common/Makefile`: adds test `tst-perror`.
- New file referenced: `stdio-common/tst-perror.c`.
- Conditional/config symbols visible: `_LIBC`, `COMPILE_WPRINTF`, `STATIC_GCONV`.

### Data/localization/platform data points
- `po/it.po`: updated from translation team.
- `sysdeps/unix/sysv/aix/Makefile`: adds rule to import kernel symbols.
- `sysdeps/unix/sysv/aix/bits/types.h`: fixes types for `__id_t`, `__useconds_t`, `__intptr_t`.

## Control Flow / Behavior Implications

- Internal-call routing shift:
  - Replacing public functions with `__*` internal variants changes libc-internal call paths and reduces reliance on externally interposable symbols.
- `stderr` wide-orientation handling propagation:
  - One explicit change (`misc/error.c`) plus many `Likewise` entries indicate broad updates so code paths writing diagnostics to `stderr` account for wide-oriented streams.
- `perror` semantics tightened:
  - Explicitly states behavior should follow standard: if stream is previously unoriented, call must not change orientation just because `perror` runs.
- s390 context save/restore flow altered:
  - Access register save/restore is now part of `getcontext`/`setcontext`, with corresponding structure/offset updates; execution state restoration behavior on s390 is materially affected.

## Dependencies and Coupling

- Private libc interfaces are heavily involved:
  - `__mbrtowc`, `__iswctype`, `__wcslen`, `__wcscoll`, `__ioctl`, `__getuid`, `__close`, `__fwprintf`, `__vfwprintf`.
- Stdio/wchar coupling:
  - Wide-orientation fixes touch many components (`argp`, `assert`, `misc`, `sunrpc`, `wordexp`, etc.), implying shared dependency on consistent stdio orientation behavior.
- Architecture coupling on s390:
  - Assembly context code depends on exact `ucontext` C layout and offset macros.
- Build-mode coupling in iconv:
  - `STATIC_GCONV` and adjusted per-file CFLAGS suggest different behavior/compile paths between static and dynamic gconv builds.

## Risks / Regression Surface

- Internal symbol migration risk:
  - Any missing/mismatched internal symbol declarations/visibility could cause link or runtime issues in specific build modes.
- Stream orientation regressions:
  - Broad "Likewise" changes across many modules increase chance of subtle stderr formatting/output differences.
- Standard-conformance behavior shift:
  - `perror` orientation handling changes observable runtime behavior; legacy assumptions may fail.
- s390 ABI/state correctness risk:
  - If kernel/user-space expectations for `ucontext` diverge, signal/context operations could malfunction.
- Platform-specific build risk (AIX/iconv):
  - Makefile/type adjustments may address one environment while exposing another edge case.

## Unresolved Cross-Chunk References

- Truncated entry header at chunk start:
  - Date and full author line for the initial block are not fully present in this byte range.
- Extensive use of `Likewise`:
  - Full per-file behavioral detail is implicit; exact mechanics require earlier lines or source diffs outside this chunk.
- `See ChangeLog.12 for earlier changes.`:
  - Historical dependency explicitly points outside this file segment.
- ChangeLog-only visibility:
  - No code diff in this chunk, so verification of exact control paths requires corresponding source files.

## Entries explicitly visible in this chunk

- `2001-08-14 Tom Rix` (iconv static-guard and CFLAGS fix).
- `2001-08-13 Tom Rix` (AIX rule/types fixes).
- `2001-08-15 Martin Schwidefsky` (s390 getcontext/setcontext/ucontext updates).
- `2001-08-15 Ulrich Drepper` (`error`/`error_at_line` wide `stderr`, `perror` standard behavior, adds `tst-perror`).
