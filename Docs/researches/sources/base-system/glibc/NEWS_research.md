# Research: sources/base-system/glibc/NEWS

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/NEWS`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/NEWS/chunk-dd76d1f1ce5c-00001-of-00002_research.md` |
| 2 | 262144-410641 | `Docs/researches/chunks/sources/base-system/glibc/NEWS/chunk-dd76d1f1ce5c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dd76d1f1ce5c-00001-of-00002`

# Chunk Research Report: `sources/base-system/glibc/NEWS` (`chunk-dd76d1f1ce5c-00001-of-00002`)

## Scope
- Source path: `sources/base-system/glibc/NEWS`
- Analyzed byte range: `0-262144`
- File size: `410641` bytes
- Chunk size: `262144` bytes
- This chunk is non-EOF and ends mid-line/mid-entry.
- Analysis is strictly limited to this chunk.

## Executive Summary
This chunk is a long, release-ordered changelog for glibc (from `Version 2.44` down through a partial `Version 2.25` section in this slice). It is documentation, not executable code, but it defines a high-value compatibility surface: newly added APIs, deprecated/removed interfaces, tunables, configure/build knobs, architecture support status, and security/CVE notes.

The dominant structure is repeated per release:
1. `Major new features`
2. `Deprecated and removed features, and other changes affecting compatibility`
3. `Changes to build and runtime requirements` (not always present in older entries)
4. `Security related changes`
5. `The following bugs are/were resolved with this release` (BZ IDs)

## Document Control Flow (Structural)
No runtime control flow exists. The only actionable flow is document parsing flow:
1. Parse top-level release headers: `Version X.YY`.
2. Within each release, parse standard subsection headers.
3. Read bullet points (`* ...`) as normative change statements.
4. Parse bug lists as issue metadata (`[BZID] component: summary`).

Chunk-local version ranges (line numbers within decoded chunk text):
- `Version 2.44` lines `9-62`
- `Version 2.43` lines `63-286`
- `Version 2.42` lines `287-479`
- `Version 2.41` lines `480-763`
- `Version 2.40` lines `764-982`
- `Version 2.39` lines `983-1243`
- `Version 2.38` lines `1244-1372`
- `Version 2.37` lines `1373-1474`
- `Version 2.36` lines `1475-1657`
- `Version 2.35` lines `1658-2000`
- `Version 2.34` lines `2001-2346`
- `Version 2.33` lines `2347-2583`
- `Version 2.32` lines `2584-2877`
- `Version 2.31` lines `2878-3106`
- `Version 2.30` lines `3107-3325`
- `Version 2.29` lines `3326-3578`
- `Version 2.28` lines `3579-3998`
- `Version 2.27` lines `3999-4576`
- `Version 2.26` lines `4577-5007`
- `Version 2.25` lines `5008-5319` (truncated at chunk boundary)

## Visible APIs / ABI / Interface Changes
The chunk contains many user-visible interface announcements. Key examples visible in this range:

### Added APIs / interfaces (examples)
- Linux/syscall wrappers and process/thread APIs:
  - `mseal`, `openat2`, `pthread_gettid_np`, `pidfd_open`, `pidfd_getfd`, `pidfd_send_signal`, `pidfd_spawn`, `pidfd_spawp`, `pidfd_getpid`, `process_madvise`, `process_mrelease`, `epoll_pwait2`, `execveat`, `close_range`, `closefrom`.
- POSIX/spawn/thread helpers:
  - `posix_spawn_file_actions_addtcsetpgrp_np`, `posix_spawn_file_actions_addclosefrom_np`, `pthread_clockjoin_np`.
- libc/libm/string/time APIs:
  - `_Fork`, `timespec_getres`, `twalk_r`, `strlcpy`, `strlcat`, `mallinfo2`, `explicit_bzero`, `getentropy`, `getrandom`, `arc4random*` family.
- Feature-test macro/API surface extensions:
  - C23/C2X/C2Y related macro families and optional function-family exposure, including `_ISOC23_SOURCE`, `_ISOC2X_SOURCE`, `_ISOC2Y_SOURCE`, TS 18661 related opt-in macros, and many TS/C23 math family additions.
- Dynamic linker user-facing options/tunables interfaces:
  - `ld.so --list-diagnostics`, `--list-tunables`, `--argv0`, `--help`, `--preload`.

### Deprecated/removed or compatibility-changed interfaces (examples)
- Deprecated thread/network APIs:
  - `pthread_mutex_consistent_np`, `pthread_mutexattr_getrobust_np`, `pthread_mutexattr_setrobust_np`, `pthread_yield`, `inet_neta`.
- Removed/retired hooks/interfaces (release-dependent context):
  - malloc hooks and debug behaviors migrated/de-scoped over releases (`__malloc_hook` family, `__morecore` hooks, `malloc_get_state`/`malloc_set_state` handling changes across versions).
- Resolver and nameser cleanup/removals:
  - removal/deprecation of legacy resolver options and obsolete DNSSEC-era declarations.
- Header/API removals/deprecations in older entries:
  - `sysctl` header/function deprecation/removal path, `vtimes`, `cfree`, and other obsolete interfaces.

### ABI/signature/behavior compatibility notes
- Multiple entries explicitly warn about ABI-affecting type behavior changes (e.g., `float_t/double_t` behavior under some targets/options).
- Dynamic linker behavior and symbol-placement changes are described in several releases (including library merge and relocation/tunable behavior updates).
- Architecture de-support/deprecation entries can materially affect ABI availability per target.

## Visible Config / Tunables / Build Knobs
This chunk explicitly references many configure/runtime knobs.

### Runtime tunables (observed in this chunk)
- `glibc.malloc.hugetlb`
- `glibc.malloc.tcache_max`
- `glibc.malloc.tcache_count`
- `glibc.malloc.check`
- `glibc.pthread.stack_hugetlb`
- `glibc.pthread.stack_cache_size`
- `glibc.rtld.execstack`
- `glibc.rtld.enable_secure`
- `glibc.rtld.dynamic_sort`
- `glibc.cpu.plt_rewrite`
- `glibc.cpu.hwcaps`
- `glibc.cpu.aarch64_bti`
- `glibc.cpu.aarch64_gcs`
- `glibc.cpu.x86_ibt`
- `glibc.cpu.x86_shstk`
- `glibc.mem.decorate_maps`
- plus historical namespace transitions (`glibc.tune` -> `glibc.cpu`)

### Configure/build options and flags (observed tokens in text)
- Hardening/build features: `--enable-stack-protector`, `--enable-cet`, `--enable-fortify-source`, `--enable-sframe`
- Compatibility/legacy toggles referenced historically: `--enable-crypt`, `--disable-crypt`, `--enable-obsolete-rpc`, `--enable-obsolete-nsl`, `--disable-scv`, `--enable-tunables` (and later removal notes)
- Build mode/diagnostic options and related documentation mentions: `--enable-default-pie`, `--disable-default-pie`, `--with-cpu`, `--with-rtld-early-cflags`, `--enable-bind-now`, `--enable-gnu-indirect-function`, `--enable-kernel`, and others appearing in changelog prose/bug text.

Important: because this is a historical NEWS file, some options listed are later removed/deprecated; automation must treat them as time-scoped, not current-state guarantees.

## Visible Data Formats / Metadata Schema
- Release-level headings: `Version <major>.<minor>`
- Section headings: fixed prose labels noted above.
- Bulleted change records with wrapped continuation lines.
- Security entries often include explicit `CVE-...` tags.
- Bug-resolution entries follow `[BZID] area: summary` format.

Chunk-local observed counts:
- Decoded lines in chunk: `5319`
- Release headers in chunk: `20`
- CVE-tagged lines in chunk: many (100+ mentions across historical entries; includes repeated references across security and bug sections).

## Dependency Signals Captured in This Chunk
Although non-code, the text documents concrete external dependencies:

### Toolchain dependencies
- GCC minimums rise over time (examples in this chunk: GCC 4.9+, 5+, 6.2+, 7.1+, 7.4+, 10.1+, 12.1+, architecture-specific caveats).
- Binutils minimums are raised in several releases (examples: 2.25+, 2.39+, and newer for specific targets).
- Clang support appears with explicit minimum expectations in newer entries.
- Test/build tool dependencies include Python and GNU awk notes.

### Kernel/runtime dependencies
- Linux minimum runtime and syscall availability shifts are documented repeatedly (examples include kernel 3.2+ baseline for some releases; later features requiring significantly newer kernels).
- Security/hardening features (CET, BTI, GCS, pkeys, rseq extensions, etc.) rely on kernel + toolchain + arch support alignment.

### Architecture/platform dependency state
- Repeated additions/removals/deprecations across targets (`AArch64`, `x86/x86_64`, `RISC-V`, `PowerPC`, `s390`, `SPARC`, `ARC`, `ia64`, `nios2`, etc.).
- These entries signal portability risk for downstream packaging/build matrices.

## Risks and Engineering Concerns
1. Historical-state ambiguity risk
- NEWS aggregates many versions; old and new guidance coexist. Treating all statements as current policy would produce incorrect build/runtime assumptions.

2. Option/API lifecycle churn
- Same feature families appear as introduced, deprecated, then removed across releases (especially malloc hooks, resolver flags, architecture support). Consumers need release-aware interpretation.

3. Security triage complexity
- CVE mentions appear both in dedicated security sections and mirrored bug-fix lists. Deduplication is needed for vulnerability indexing.

4. Parsing fragility
- Wrapped bullets and varied wording ("has been added", "is added", "deprecated", "removed") complicate naive extraction.

5. Cross-component impact breadth
- Changes span dynamic linker, malloc, NPTL/pthreads, resolver/NSS, locales, math, architecture backends. Downstream integration testing must be broad.

## Unresolved Cross-Chunk References
Requires `chunk-dd76d1f1ce5c-00002-of-00002` to complete:
1. Completion of `Version 2.25` bug list; this chunk ends at truncated line:
   - `... [20750] build: Build fails with default PIE enab`
2. Any remaining `Version 2.25` text after byte `262144`.
3. Older release entries beyond this boundary (if present in tail chunk).
4. Full-file aggregation tasks (global API/config/CVE counts and final consistency pass).

## Conclusion
Within bytes `0-262144`, `NEWS` is a structured, release-by-release compatibility and change log that exposes a large documented interface surface (APIs, tunables, configure options, deprecations/removals, and security notices). The key operational requirement is release-aware interpretation and robust parsing, especially because this chunk ends mid-entry and historical statements are intentionally mixed with current releases.

### Chunk 2: `chunk-dd76d1f1ce5c-00002-of-00002`

# Chunk Research Report: `sources/base-system/glibc/NEWS` (`chunk-dd76d1f1ce5c-00002-of-00002`)

## Scope
- Source path: `sources/base-system/glibc/NEWS`
- Analyzed byte range: `262144-410641`
- Byte count analyzed: `148497`
- Decoded line count in this chunk: `3476`
- This chunk starts mid-line (carry-over from previous chunk) and ends at EOF.
- Analysis is strictly limited to this chunk range.

## Executive Summary
This chunk is a historical release-news slice (documentation, not executable code) spanning from the end of a `Version 2.25` bug list into full sections for `Version 2.24` down to `Version 1.04`, followed by the document trailer (`Copying conditions`, editor locals).

Even though this is non-code, it defines compatibility-facing project data:
- visible API lifecycle signals (added/deprecated/removed interfaces),
- configuration and feature-test knobs,
- kernel/toolchain baseline changes,
- security advisories (CVE references),
- port/architecture support evolution.

## Structural Control Flow (Document Parsing Flow)
There is no runtime/program control flow. The chunk has deterministic document flow:
1. Initial continuation of an earlier bug list (first line is truncated: `led gcc-6.x`).
2. Repeated release sections headed by `Version X.Y`.
3. Each release uses bullets (`* ...`) for major features and compatibility changes.
4. Most releases include bug-resolution records in `[BZID] component: summary` format.
5. File ends with non-release trailer text (`Copying conditions`, local variables).

Release headers visible in this chunk:
- `Version 2.24` through `Version 2.0` (including patch releases like `2.3.6`, `2.2.6`, etc.)
- `Version 1.09` down to `Version 1.04`
- Total version headers in this chunk: `51`

## Visible APIs, Config, and Data

### API / ABI / Interface Signals
Representative interface changes explicitly visible in this chunk:
- `Version 2.24`:
  - Added math APIs: `nextupl`, `nextup`, `nextupf`, `nextdownl`, `nextdown`, `nextdownf`.
  - Deprecated: `readdir_r`, `readdir64_r`.
  - Removed: `union wait`, `__malloc_initialize_hook`.
  - Added NSS action semantics for `/etc/nsswitch.conf`: `SUCCESS=merge` (MERGE action).
- `Version 2.23`:
  - `fts.h` becomes usable with `-D_FILE_OFFSET_BITS=64`.
  - Removed obsolete `<regexp.h>` (directs users to `<regex.h>`).
  - Removed obsolete Linux interfaces: `bdflush`, `create_module`, `get_kernel_syms`, `query_module`, `sysfs`, `_sysctl`, `uselib`.
- `Version 2.21`:
  - Removed obsolete `sigvec`.
- `Version 2.19/2.20`:
  - Feature-test behavior shift: `_BSD_SOURCE` / `_SVID_SOURCE` moved toward `_DEFAULT_SOURCE` semantics.
- `Version 2.18`:
  - Added `pthread_getattr_default_np` and companion default-thread-attribute APIs.
- `Version 2.17`:
  - Added `secure_getenv`.
- `Version 2.16`:
  - Added `<sys/auxv.h>` and `getauxval`.
  - Added configure option `--enable-obsolete-rpc`.

Historical high-volume API inventory (within this chunk, `Version 2.0` section):
- A structured list of `NEW` / `REMOVED` interfaces appears at chunk lines `2539-2868`.
- Parsed count from this chunk: `313` entries.
- Categories explicitly tagged in-list include: `ISO C 9x`, `Secure RPC`, `GNU ext.`, `Unix98`, `LFS`, `IPv6`, `STREAMS`, `POSIX.1b`, `iconv`, etc.

This inventory is data for release-history mapping, not a statement that all listed interfaces remain current in newer glibc.

### Configuration / Build Knobs and Feature Flags
Config/build knobs visible in this chunk include:
- `--disable-timezone-tools`
- `--disable-werror`
- `--disable-nscd`
- `--disable-build-nscd`
- `--enable-lock-elision=yes`
- `--enable-obsolete-rpc`
- `--enable-systemtap`
- `--enable-kernel=X.Y.Z` (historical compatibility-stripping note)
- `--with-bugurl`, `--with-pkgversion`

Feature-test and build-surface signals:
- `_DEFAULT_SOURCE`
- `_BSD_SOURCE`
- `_SVID_SOURCE`
- `-D_FILE_OFFSET_BITS=64`

### Security Data Signals
- CVE-tagged references in this chunk: `43` (line-level occurrences).
- Notable CVE-bearing areas in this chunk include resolver/NSS, `glob`, `getaddrinfo`, SunRPC, `strftime`, `wordexp`, `printf`-family behavior, and pointer-guard hardening changes.
- CVE references appear both in narrative bullets and bug lists, so dedup is required for tooling.

### Structured Bug Metadata
- Bug record format: `  [<id>] <area>: <summary>`.
- Parsed bug-list entry lines in this chunk: `422`.
- Major affected subsystems in visible entries: `libc`, `dynamic-link`, `network`/resolver/NSS/SunRPC, `math`, `nptl`, `localedata`, `locale`, `string`, `build`, `time`, `stdio`.

## Dependency Signals

### Kernel Baselines
Explicit minimum-kernel statements visible in this chunk include:
- `Version 2.24`: minimum Linux kernel generally `3.2`; `i[4567]86` and `x86_64` can use `2.6.32`.
- `Version 2.20`: minimum Linux kernel `2.6.32`.
- `Version 2.17`: minimum Linux kernel `2.6.16`.
- `Version 2.16`: compatibility code for kernels before `2.4` removed (and statement that running before `2.6` is not expected).

### Toolchain / Build Dependencies
- `Version 2.23`: minimum GCC version raised to `4.7`.
- `Version 2.21`: minimum GCC version `4.6`; default `-Werror` build behavior (with `--disable-werror` escape hatch).
- Multiple entries reference binutils/assembler behavior and architecture-specific build constraints.

### External and Subsystem Dependencies
Dependency coupling is documented against:
- Linux headers/kernel syscall surface,
- NSS/resolver behavior,
- locale/Unicode/CLDR data,
- architecture-specific optimized backends,
- lock elision / HTM capability on supported CPUs.

## Risks and Engineering Concerns
1. Historical-state ambiguity
- This slice includes many releases across decades. Statements are version-scoped; using them as present-tense truth is risky.

2. API lifecycle churn
- Same interface families appear across added/deprecated/removed states (e.g., `readdir_r`, legacy headers, RPC-related compatibility switches).

3. Security dedup complexity
- CVEs and bug IDs are repeated across prose and list sections; extraction pipelines need dedup and version association.

4. Parser fragility
- The chunk starts mid-line and uses wrapped bullets; naive line-based parsers can mis-associate entries.

5. Mixed metadata density
- New-feature bullets and bug lists have very different granularity; downstream indexing should treat them as separate record types.

## Unresolved Cross-Chunk References
1. Start-boundary truncation (requires chunk `00001` context)
- This chunk begins with a partial line (`led gcc-6.x`) and continued bug entries from `Version 2.25`.
- Correct full sentence/topic for that first line exists only in the previous chunk.

2. Carry-over bug list completion context
- Early lines in this chunk continue the tail of the previous chunk’s bug-resolution list before `Version 2.24` begins.

3. No forward unresolved references
- This chunk reaches EOF and includes the trailer, so there is no missing forward file content.

## Output Constraints Check
- No web browsing used.
- Analysis performed only for the requested byte range.
- Only this chunk output file was modified.
- No final merged per-file report created.
