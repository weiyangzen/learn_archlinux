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
