# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.11

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.11`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.11/chunk-b808edf21c7e-00001-of-00002_research.md` |
| 2 | 262144-484902 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.11/chunk-b808edf21c7e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b808edf21c7e-00001-of-00002`

# Chunk Research Report

- Worker slot: 24
- Chunk id: `chunk-b808edf21c7e-00001-of-00002`
- Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.11`
- Byte range analyzed: `0-262144` (only)
- Output file: `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.11/chunk-b808edf21c7e-00001-of-00002_research.md`

## Scope

This report analyzes only the specified byte slice of `ChangeLog.11`. The source is a historical ChangeLog (not executable code), so findings describe recorded changes to APIs/config/data/behavior rather than direct implementation code in this file.

## Coverage Snapshot (from this chunk)

- Approximate size read: 262,132 decoded characters, 7,303 lines.
- Date span visible: `2000-11-09` down to `2000-06-30`.
- Entry headers detected: ~657.
- File-bullet lines detected: ~3,020.
- Highest-change areas by prefix in this slice: `sysdeps/`, `elf/`, `iconvdata/`, `locale/`, `libio/`, `posix/`, `stdio-common/`, `intl/`, `resolv/`.

## 1) Visible APIs / ABI Surfaces

Because this is ChangeLog data, API/ABI visibility is inferred from explicit symbol/version notes.

### 1.1 Versioning and symbol export activity

Strong evidence of ABI grooming toward glibc 2.2 appears throughout:

- `version.h (VERSION)` bumps recorded in-slice: `2.1.91`, `2.1.92`, `2.1.93`, `2.1.94`, `2.1.95`, `2.1.96`, `2.1.97`, `2.2`.
- `version.h (RELEASE): Set to stable` (for 2.2 transition).
- Repeated `Versions` file edits adding/exporting symbols, e.g.:
  - `io/Versions (GLIBC_2.2): Add __open64`
  - `pwd/Versions (GLIBC_2.1.2): Add getpwnam_r`
  - `posix/Versions: Export __sysconf`
  - `elf/Versions [ld] (GLIBC_2.2): Export _dl_clktck and _dl_pagesize` (plus other ld exports in the slice)
  - `libio/Versions`: notes include adding `fmemopen` at `GLIBC_2.2`
  - Multiple arch-specific additions in `sysdeps/unix/sysv/linux/*/Versions` (large-file and syscall-family symbols)

### 1.2 Public/internal interface symbols called out by name

Examples explicitly named in this chunk include:

- Time/sysconf path: `__getclktck`, `_SC_CLK_TCK`, `AT_CLKTCK`.
- Signal/syscall path: `__libc_sigaction`, `__sysctl`.
- Resolver/NSS path: `__res_hostalias`, `_nss_dns_gethostbyname2_r`.
- Loader internals exported/versioned in places: `_dl_*` family entries.

## 2) Visible Config / Build / Data Surfaces

### 2.1 Build-system and configuration controls

- Frequent edits to `configure.in` (feature probing, build portability, toolchain behavior, warnings, pserver test, etc.).
- High churn across many `Makefile`s adding tests, distribute entries, generated artifacts, and env control.
- Environment standardization for tests is explicitly recorded (`LC_ALL=C`, `LANGUAGE=C` style entries).

### 2.2 Runtime data tables and generated resources

- Locale tables and descriptors: `locale/C-*`, `locale/categories.def`, `locale/langinfo.h`, locale compiler programs (`ld-ctype.c`, `ld-collate.c`, `ld-time.c`, `charmap.c`).
- Transliteration artifacts: `locale/C-translit.h.in`, regenerated `locale/C-translit.h`, `intl/translit.po`.
- Iconv conversion modules and maps: `iconvdata/*.c`, `iconvdata/*.h`, `gconv-modules`, `*.irreversible`, and testdata files.
- Dynamic loader cache metadata path: `sysdeps/generic/dl-cache.*`, `elf/cache.c` change records (including cache magic/version handling references).

## 3) Control-Flow / Behavioral Signals

This chunk records many behavior-level fixes and path changes:

### 3.1 Dynamic loader/linker flow (`elf/`, `sysdeps/*/dl-*`)

- Repeated adjustments to object loading, dependency mapping, open/close behavior, and relocation handling.
- Examples in the slice reference logic in `_dl_map_object_from_fd`, `_dl_sysdep_start`, dependency/lookup/close paths, and architecture-specific `elf_machine_rela`/`elf_machine_rel` behavior.
- Behavior hardening examples include rejecting non-`ET_DYN`/`ET_EXEC` objects in loader path checks.

### 3.2 Locale, regex, and fnmatch semantics

- `posix/fnmatch_loop.c` gains/fixes locale-sensitive behavior (equivalence classes, collating symbols, test-driven fixes).
- Multiple `tst-fnmatch*` additions/updates indicate semantic validation coverage expansion.
- Locale output/typing fixes include handling for wide string categories and string-list output correctness.

### 3.3 I/O and stdio behavior

- `fmemopen` implementation/tests introduced and then corrected (`fmemopen_read`, `fmemopen_write`, related tests).
- Stream orientation flow updates around `_IO_fwide` in libio paths.
- `vfprintf`/`vfscanf` robustness and format handling fixes recorded.

### 3.4 System-call wrapper/control logic

- Heavy `sysdeps/unix/make-syscalls.sh` and syscall list churn indicates generated wrapper signature/check behavior changes.
- Bounded-pointer and argument-checking macro propagation appears across many Linux syscall wrappers.

## 4) Dependency Map (inferred from changed areas)

### 4.1 Internal dependencies

- `elf/` runtime loader depends heavily on architecture `sysdeps/*/dl-machine*` implementations.
- Locale compiler/output (`locale/programs/*`) feeds runtime locale consumers and `posix` matching behavior.
- `iconvdata` module definitions depend on `gconv-modules`, conversion tables, and test vectors.
- Resolver/NSS behavior crosses `resolv/`, `nss/`, `netdb`-adjacent headers.

### 4.2 External/build dependencies

- Toolchain/autotools/gettext/gnulib integration points are actively maintained in this slice.
- Platform-specific behavior (Linux arch variants, Hurd/Mach entries, Solaris-related compatibility notes) indicates broad portability coupling.

## 5) Risks Observed in This Chunk

### 5.1 ABI and symbol-version risk

Frequent `Versions` edits and exports imply risk of:

- accidental ABI drift,
- symbol version mismatches between architectures,
- regressions from internal symbol exposure decisions.

### 5.2 Loader/runtime stability risk

High churn in loader/dependency/relocation paths suggests elevated risk around:

- unload ordering/lifetime bugs,
- relocation correctness on non-x86 architectures,
- edge-case object loading/verification behavior.

### 5.3 Locale/iconv correctness risk

Large, repeated updates to locale/iconv tables and parsers imply risk for:

- transliteration/collation semantic regressions,
- reversible/irreversible conversion drift,
- locale-dependent test flakiness.

### 5.4 Test determinism and portability risk

Many entries add/fix tests and enforce locale env for test runs, indicating prior nondeterminism and continued cross-platform sensitivity.

## 6) Unresolved Cross-Chunk References

This chunk ends mid-entry and cannot be fully resolved without the next chunk.

- Final visible entry truncates at:
  - `2000-06-30 ...`
  - `* sysdeps/alpha/dl-machine.h (elf_machine_rela) [r_`
- The remainder of that bullet and any subsequent bullets for the same date continue in `chunk-b808edf21c7e-00002-of-00002`.
- Any interpretation of the tail of the `2000-06-30` block must be confirmed in chunk 2.

## 7) Notes for Later Per-File Merge (not performed here)

If/when merged with sibling chunk reports, this slice contributes:

- the top-of-file side of glibc 2.2 stabilization history,
- dense ABI/version export records,
- loader/runtime and locale/iconv behavior-fix trail,
- and test/build determinism changes.

Per contract, no full-file merged report is created in this step.

### Chunk 2: `chunk-b808edf21c7e-00002-of-00002`

# Chunk Research Report

- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.11`
- Chunk: `chunk-b808edf21c7e-00002-of-00002`
- Byte range: `262144-484902`
- Scope note: this report covers only text visible in this byte range.

## 1) What this chunk contains

This chunk is the second half of `ChangeLog.11`, covering mostly Mar-Jun 2000 entries and ending with:
- `See ChangeLog.10 for earlier changes.`

Quick profile of this chunk:
- Approx lines: 6103
- Date headers: 477
- Bullet file-change lines: 2727
- Visible date span: `2000-06-30` down to `2000-02-28`

Most touched areas in this chunk are:
- `sysdeps/*` (arch/OS specific runtime behavior)
- `elf/*` (dynamic loader/linker)
- `iconv*`, `iconvdata/*`, `locale/*`, `wcsmbs/*` (encoding/locale)
- `posix/*`, `libio/*`, `stdio-common/*`, `io/*`, `time/*`

## 2) Visible APIs, config surfaces, and data formats

## 2.1 Public APIs and symbol-version surface

This chunk shows heavy public-surface expansion for glibc 2.2-era functionality:

- Real-time/time APIs in `librt` and headers:
  - `clock_getres`, `clock_gettime`, `clock_settime`, `timer_*`
  - `clock_getcpuclockid`
  - `clock_nanosleep` (added in `rt/Makefile`, `rt/Versions`, `time/time.h`)
- POSIX shared-memory APIs:
  - `shm_open`, `shm_unlink` moved into `librt` export surface and headers
- POSIX spawn APIs:
  - `posix_spawn`, `posix_spawnp`
  - file-action and spawnattr function families added and versioned
  - later renaming from `*_getdefault/setdefault` to `*_getsigdefault/setsigdefault`
- Memory mapping/alignment and file-advice APIs:
  - `posix_memalign`
  - `posix_madvise` symbol/alias reshaping
  - `posix_fadvise`, `posix_fadvise64`, `posix_fallocate`, `posix_fallocate64`
- Large-file wrappers/aliases:
  - `statfs64`, `fstatfs64`, `truncate64`, `ftruncate64`, `pread64`, `pwrite64` updates
- Socket/network type corrections in headers:
  - `socklen_t`, `in_addr_t`, `in_port_t` propagation through `unistd.h`, `netdb.h`, `arpa/inet.h`, `netinet/in.h`

ABI/versioning management appears throughout (`Versions`, `shlib-versions`, `compat_symbol`, `versioned_symbol`, SHLIB_COMPAT transitions).

## 2.2 Config/build/runtime control surfaces

- Build-system/control variables and scripts evolved significantly:
  - `SHARED` introduced and propagated to replace many `PIC` checks
  - shlib version preprocessing pipeline reworked (`soversions.i`, `firstversions.awk`, `abi-versions.awk`)
  - symbol-version compatibility macros introduced/expanded via `include/shlib-compat.h`
- Configure-time gates and policy:
  - architecture-specific minimum kernel checks (esp. Linux MIPS/IA-64)
  - `--disable-shared`/versioning behavior adjustments
  - feature probes like section-quote behavior and protected visibility test hooks
- Runtime env controls recognized/used:
  - dynamic loader env var handling (e.g., `LD_DYNAMIC_WEAK`)
  - test and tooling env hardening (`LC_ALL`, `LANGUAGE`, `GCONV_PATH`, `LOCPATH`)

## 2.3 Data structures/formats touched

- Locale and collation binary data layout changes:
  - new collate sequence tables (`_NL_COLLATE_COLLSEQMB`, `_NL_COLLATE_COLLSEQWC`)
  - alignment and field-size fixes in locale output generators (`ld-*` tools)
- Character-set and transliteration metadata evolution:
  - `default_missing`, `translit_ignore` related locale/category entries
  - gconv module config parsing and normalization behavior changes
- Loader cache format modernization:
  - old/new cache handling (`cache_file_new`, `file_entry_new`, hwcap-aware entries)
- Socket/protocol and kernel interface constants:
  - new `bits/*` defines for multiple platforms and kernel revisions

## 3) Control-flow and behavior changes

## 3.1 Dynamic linker/loader flow (`elf/*`, `sysdeps/*/dl-*`)

Major behavior-level updates include:
- constructor/destructor order moved toward dynamic topological handling
- dependency tracking (`l_initfini`, relocation-induced dependencies) made explicit
- close/fini behavior updated to account for relocation-derived references
- address/symbol resolution path generalized for function-pointer-descriptor ABIs (notably IA-64)
- visibility/lookup semantics adjusted (`STV_PROTECTED`, hidden/internal handling)
- loader path sentinel behavior for missing RPATH/RUNPATH/LD_LIBRARY_PATH standardized via `(void *) -1`

This is deep control-flow churn in the runtime linker core.

## 3.2 iconv/wcsmbs conversion pipeline

The chunk shows repeated interface and loop rewrites:
- conversion function signatures changed multiple times (`__gconv_fct`, trans context functions)
- restartable conversion/stateful semantics implemented per ISO C intent
- transliteration became module-chain capable (more than one error/trans step)
- IGNORE/translit/default-missing paths added/propagated
- unaligned memory-safe read/write access macros introduced widely (`get16/get32/put16/put32` families)
- many fixes in state flushing/reset behavior (`mbrtowc`, `wcrtomb`, `wctob`, skeleton paths)

Net effect: conversion control flow became more modular and more stateful, but also more complex.

## 3.3 locale/fnmatch/regex behavior

- collation sequence-table-driven range matching in `fnmatch` (instead of naive comparison)
- collation parser/output fixes for `<Uxxxx>` handling, ellipsis forms (`..(2)..`), spacing/symbol handling
- additional locale tests for multibyte/wide conversions and monetary formatting (`strfmon`)

## 3.4 POSIX/time/IO behavior

- time APIs shifted into `librt` and tested (`tst-clock`, `tst-shm`, `tst-timer`)
- `shm_open` mount-point detection and FD_CLOEXEC handling updated
- spawn test and implementation iteration (`tst-spawn`, `tst-exec`, `tst-fork`)
- numerous correctness fixes around error propagation, boundary conditions, and endianness in syscall wrappers

## 4) Dependencies and coupling

## 4.1 Internal coupling

- `elf` core strongly coupled with arch-specific `sysdeps/*/dl-machine*` and `ldsodefs`/`D_PTR` abstractions
- `iconv` core tightly coupled to `iconvdata/*`, `wcsmbs/*`, `libio/iofwide.c`, and locale category metadata
- locale compiler programs (`locale/programs/*`) feed runtime behavior in `fnmatch`, formatting, transliteration
- symbol-versioning infra (`shlib-compat.h`, generated ABI maps, `Versions*`) spans nearly all subsystems

## 4.2 External/kernel coupling

- Many changes mirror Linux kernel API/constant evolution (`syscalls.list`, `bits/*`, `scsi/sg.h`, `mman`, `socket`)
- Architecture ports/bring-up dependencies are explicit (IA-64 and SH especially, plus AIX scaffolding)

## 5) Risks identifiable from this chunk

## 5.1 ABI and compatibility risks

- Frequent renames/aliases/version-map edits can introduce:
  - symbol-version mismatches
  - compatibility path regressions (`GLIBC_2.0/2.1.x/2.2` coexistence)
  - architecture-specific export divergence

## 5.2 Runtime linker stability risks

- Deep refactoring of init/fini/dependency ordering and lookup behavior risks:
  - unload order bugs
  - relocation dependency leaks/dangling references
  - arch-specific runtime fixup failures

## 5.3 Encoding/locale correctness risks

- Highly iterative iconv/locale rewrites plus state-machine changes risk:
  - subtle conversion-state corruption
  - transliteration regressions
  - unaligned-access edge-case faults
  - locale-dependent parsing/matching behavior drift

## 5.4 Cross-platform porting risks

- Rapid IA-64/SH/AIX bring-up with many new files and signature/system-call adjustments raises risk of:
  - incomplete syscall ABI conformance
  - missing compatibility aliases
  - platform-specific test blind spots

## 6) Unresolved cross-chunk references

This chunk has two important continuity references:

1. **Leading truncation from prior chunk**
- The first visible line starts mid-entry:
  - `type == R_ALPHA_REFQUAD]: Use memcpy ...`
- Full context for that entry is in `chunk-b808edf21c7e-00001-of-00002`.

2. **Backward file-level pointer**
- The chunk ends with:
  - `See ChangeLog.10 for earlier changes.`
- Any historical dependency before `2000-02-28` is intentionally out of scope for this file and requires `ChangeLog.10`.

No additional forward-chunk unresolved references exist because this is the terminal chunk for `ChangeLog.11`.

## 7) Worker contract compliance note

- Researched only `sources/base-system/glibc/ChangeLog.old/ChangeLog.11` within byte range `262144-484902`.
- Wrote only the chunk report output file for this chunk.
- Did **not** create a merged per-file report.
