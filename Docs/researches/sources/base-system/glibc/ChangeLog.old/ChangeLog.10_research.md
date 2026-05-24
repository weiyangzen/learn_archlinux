# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.10

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.10`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.10/chunk-03cf2ec0e5dd-00001-of-00002_research.md` |
| 2 | 262144-477635 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.10/chunk-03cf2ec0e5dd-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-03cf2ec0e5dd-00001-of-00002`

# Chunk Research Report

- Worker slot: 64
- Chunk id: `chunk-03cf2ec0e5dd-00001-of-00002`
- Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.10`
- Byte range analyzed: `0-262144` (strictly this chunk only)
- Source type: historical ChangeLog entries (metadata about code changes, not implementation bodies)

## Scope and Boundary

- Starts at file byte 0 with dated entry: `2000-02-28  Ulrich Drepper  <drepper@redhat.com>`.
- Ends mid-line/mid-entry at: `* sysdeps/mips/mips64/dl-machine.h (elf_machi`.
- This chunk contains 7,426 lines and 655 dated ChangeLog headers in descending time order, reaching into `1999-07-21` before truncation.

Boundary impact:
- End-of-chunk context is incomplete; final entry details must be completed from chunk `00002-of-00002`.

## Visible APIs / Config / Data Surfaces

Because this file is a ChangeLog, all items below are inferred from change records visible in this chunk.

### 1) API and ABI-facing surfaces

Frequent header/prototype/type/symbol-map edits are recorded for:

- Dynamic linking APIs and internals:
  - `dlfcn/dlfcn.h` (`RTLD_DEFAULT` representation, `DL_CALL_FCT` movement to `bits/dlfcn.h`)
  - `elf/do-lookup.h`, `elf/dl-lookup.c`, `elf/dl-reloc.c`, `elf/ldsodefs.h`, `elf/dynamic-link.h`, `elf/elf.h`
- Signal/resource/time/types headers:
  - `signal/signal.h`, arch-specific `bits/siginfo.h`
  - `resource/sys/resource.h`, `posix/sys/types.h`, `time/time.h`, `io/sys/statvfs.h`
- SysV IPC headers/types:
  - `sysdeps/unix/sysv/linux/*/bits/{sem.h,shm.h,msg.h}` and `ipc_priv.h` (`shmatt_t`, struct/prototype updates)
- Symbol version maps:
  - `Versions.def`, `math/Versions`, `malloc/Versions`, `string/Versions`, `sunrpc/Versions`, `resolv/Versions`, `sysdeps/unix/sysv/linux/*/Versions`

Observed ABI-risk signal in this chunk:
- Multiple references to `GLIBC_2.1`, `GLIBC_2.1.3`, `GLIBC_2.2` reclassification/remapping.

### 2) Build/config surfaces

Change records show recurring updates to build metadata:

- `configure.in`, generated `configure`
- many subdir `Makefile` edits (e.g., `math`, `posix`, `elf`, `malloc`, `nss`, `iconvdata`, `locale`, Linux sysdeps arch dirs)
- `shlib-versions`
- subdir routine lists (`routines`, `sysdep_routines`, `sysdep_headers`, distribution lists)

### 3) Data surfaces

Major data-driven areas edited in this chunk:

- Conformance datasets/scripts:
  - `conform/conformtest.pl`, broad `conform/data/*` additions/updates
- Locale and localedata tables/compiler inputs:
  - `locale/programs/ld-*`, various locale source and generated-table pathways
  - digit and collation-related data tables
- Iconv converter/module tables:
  - `iconvdata/gconv-modules` and multiple conversion modules (including UTF-16 related entries)
- Timezone data refresh:
  - `timezone/*` updates referencing tzdata refresh
- Resolver code imports/refreshes:
  - `resolv/*` updates including Bind-derived sync points

## Control Flow and Runtime-Behavior Signals

Inferred control-flow/runtime changes explicitly called out by entries in this chunk:

### 1) Loader/linker paths (`elf/*`)

- Symbol lookup flow refactor:
  - `_dl_lookup_symbol*` family drops `reference_name` parameter and adds `undef_map` threading.
- Visibility-sensitive relocation behavior:
  - logic references for `STV_HIDDEN` and `STV_PROTECTED` handling.
- Relocation error path normalization:
  - `_dl_reloc_bad_type` introduced and used by machine backends instead of asserts.
- SUID-sensitive behavior hardening:
  - `dl_open_worker` / `expand_dst` entries mention refusing/punting on DST expansion in SUID contexts.

### 2) Linux syscall-wrapper dispatch

- Old/new syscall split-and-dispatch patterns are recorded (notably IPC control paths and `*rlimit*` families).
- Repeated per-arch wrapper updates (`i386`, `alpha`, `arm`, `mips`, `powerpc`, `sparc`, etc.) suggest active control-flow divergence management.
- `kernel-features.h` and `syscalls.list` churn indicates runtime branch decisions based on kernel capability/version.

### 3) Locale/iconv execution flow

- Locale compilation pipeline functions (`ld-ctype`, `ld-collate`, `ld-monetary`, `ld-numeric`) were repeatedly corrected for ordering/allocation/output semantics.
- Locale load/unload paths mention mmapped locale handling and associated cleanup behavior.
- `printf` i18n digit pathways and ctype/wctype table usage were expanded/adjusted.

### 4) Resolver/getaddrinfo behavior

- `gaih_inet` / `gaih_local` related entries indicate behavior changes for IPv6 and numeric-host parsing modes.
- Resolver internals updated alongside versioned symbol exports.

## Dependencies and Couplings (Visible in this chunk)

- Linux kernel syscall ABI and feature availability assumptions.
- Architecture-specific assembly/ABI backends (`sysdeps/*` dominant, especially `sysdeps/unix/sysv/linux/*`).
- External resolver lineage (Bind synchronization points in `resolv/*`).
- Standards conformance frameworks (POSIX/XOPEN feature-test gating and generated conformance data).
- Data-table generation pipelines for locale/iconv/timezone influencing runtime behavior.

## Risks Identified from This Chunk

1. ABI/versioning regression risk:
- Heavy edits to `Versions*` files and symbol version assignments across subsystems/arches.

2. Cross-arch behavioral skew:
- Large volume of per-arch `sysdeps` wrapper and asm updates can create inconsistent behavior between targets.

3. Loader/security correctness risk:
- `ld.so` symbol-lookup and relocation visibility updates plus SUID-related path restrictions are high-sensitivity areas.

4. Header/type compatibility risk:
- Frequent typedef/prototype/struct-field corrections can break strict or mixed-build consumers.

5. Data-driven runtime risk:
- Locale/iconv/resolver/timezone behavior depends on generated/imported data and module tables; subtle regressions are plausible.

## Unresolved Cross-Chunk References

Requires chunk `chunk-03cf2ec0e5dd-00002-of-00002` to resolve:

- Completion of final visible `1999-07-21` entry truncated at `sysdeps/mips/mips64/dl-machine.h (elf_machi...`.
- Any additional files/functions listed after that truncation point.
- All older entries beyond byte `262144`.

## Notes

- This report intentionally does not produce a merged per-file conclusion.
- Only the specified chunk byte range was analyzed.

### Chunk 2: `chunk-03cf2ec0e5dd-00002-of-00002`

# Chunk Research Report: `sources/base-system/glibc/ChangeLog.old/ChangeLog.10` (chunk-03cf2ec0e5dd-00002-of-00002)

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.10`
- Byte range analyzed: `262144-477635`
- Chunk length: `215,491` bytes
- This chunk reaches file end (`477635`), so it includes the tail terminator (`See ChangeLog.9 for earlier changes.`).
- Analysis is strictly limited to content visible in this chunk.

## High-Level Summary
This chunk is a dense, reverse-chronological glibc ChangeLog section (mostly 1999-07 down to 1999-02), covering broad subsystem work:
- dynamic loader/ELF and symbol versioning evolution (`ld.so`, `GLIBC_2.1.1`, `GLIBC_2.1.2`, `GLIBC_2.2`)
- NSS/inet/resolv API and ABI adjustments (including `getipnodebyaddr`/`freehostent` related work)
- Hurd syscall and stdio I/O path refactors (`__pread`/`__pwrite`, `_hurd_fd_read`/`_hurd_fd_write` offset semantics)
- libio/stdio correctness and wide-char behavior fixes
- malloc overflow/error behavior hardening
- large math/sysdeps file moves and architecture-specific bring-up

The first line in this chunk starts mid-entry (`ne_rel): Likewise.`), confirming a cross-chunk continuation from chunk `...00001`.

## Chunk Structure and Content Model
- Total lines in chunk-local extraction: `5840`
- Changelog bullet lines (`* ...`): `3136`
- Date headers found: `474`
- First visible date header in this chunk: `1999-07-20 ...`
- Last visible date header in this chunk: `1999-02-06 ...`

Format remains canonical GNU ChangeLog:
1. Date + author header
2. One or more file bullets
3. Optional symbol/function in parentheses with a brief behavior/config/API note

## Visible APIs / ABI / Config / Data Changes

### 1) Exported interfaces and version sets
- `Versions.def` updates are frequent and include:
- addition/extension of `GLIBC_2.1.1`, `GLIBC_2.1.2`, `GLIBC_2.2`
- version nodes for `ld.so`, `libnsl`, `libnss_hesiod`, and `libdb`
- `version.h (VERSION)` bumps visible in this chunk (e.g., `2.1.90`, `2.1.1`)

Notable ABI/version mapping notes visible here:
- reentrant NSS/group/passwd/shadow interfaces explicitly mapped to `GLIBC_2.1.2`
- `elf/Versions` split between libc and `ld.so` definitions
- `elf/Makefile (ld-map)` changed to `ld.so.map`

### 2) Name service / networking APIs
- Added/introduced in this chunk’s log entries:
- `getipnodebyaddr`/`freehostent` family wiring (`inet/*`, `resolv/netdb.h`, `inet/Versions [GLIBC_2.2]`)
- `gethostbyaddr*` signature/parameter adjustments across NSS backends
- export and use of `__ns_name_unpack` and `__ns_name_ntop` (replacing risky `dn_expand` usage in user buffers)

### 3) Dynamic loading interfaces
- dlfcn split/reorganization:
- dedicated `dlfcn` directory introduced; libdl pieces moved from `elf`
- `_dl_sym` / `_dl_vsym` surfaced and versioned for `GLIBC_2.2`
- internal signatures changed (`_dl_open` return type to `void *`, `_dl_close` argument to `void *`)

### 4) libc/stdlib and type-facing APIs
- `_Exit` aliasing and declaration propagation
- `imaxdiv_t`, `imaxdiv`, `imaxabs` declarations and docs
- wordsize-specific `labs`/`llabs`/`ldiv`/`lldiv` placement updates

### 5) Build/config-distribution metadata
- multiple `Makefile`/`Dist`/`Makeconfig`/`configure.in` entries modify:
- distribution file lists (`distribute`, `headers`, `routines`, tests)
- sysdeps directory selection plumbing (`generic-dirs`, `sysdep_dirs`, `try-sysdeps`)
- cpp flag handling (`CPPFLAGS`, `-imacros` usage)
- toolchain gating (gcc version recognition including `2.95`)

## Control-Flow and Behavioral Changes (Visible)

### 1) ELF relocation and loader error paths
- `elf/do-rel.h (elf_dynamic_do_rel)` now passes map/context into lazy relocation helper paths.
- `sysdeps/*/dl-machine.*` entries indicate coordinated relocation helper adjustments (`elf_machine_rel`, `elf_machine_rela`, `elf_machine_lazy_rel`).
- PowerPC path explicitly switches from direct signaling to `_dl_reloc_bad_type`, implying a centralized bad-reloc handling path.

### 2) rtld startup sequencing
- `elf/rtld.c` notes include splitting `_dl_start` to avoid GOT usage before relocation is complete.
- `dl_main` list handling in trace mode is hardened for missing-object list/search-list asymmetry.

### 3) Hurd I/O pipeline routing
- `__libc_read`/`__libc_write` changes to route through `__pread`/`__pwrite` variants.
- `_hurd_fd_read`/`_hurd_fd_write` gain offset parameter semantics; stdio wrappers pass `-1` offset sentinel.
- `__mmap` path includes corrected arguments and fast-path logic for specific anonymous mapping conditions.

### 4) stdio/libio state handling
- underflow behavior fixes on write-only streams now set error indicators.
- file descriptor sentinel consistency changed (`-2` for cookie streams, `-1` for closed-real-file semantics), with corresponding `is_open` logic corrections.
- `vfprintf`/`vfscanf` entries include locking, mode init, parsing edge-case fixes, and non-reentrant multibyte conversion avoidance.

### 5) allocator and overflow safeguards
- `malloc/malloc.c (request2size)` repeatedly updated for overflow checking and errno behavior on failure.
- this indicates active hardening around size arithmetic and failure signaling.

## Dependencies and Coupling

### Internal subsystem coupling
- Strong cross-subsystem coupling is visible between:
- `elf` loader internals and `dlfcn` public/internal interfaces
- `nss` backends (`dns`, `nis`, `nisplus`) and shared resolver data-path contracts
- `libio` and `stdio-common` shared stream state invariants
- Hurd-specific sysdeps and generic libc wrapper expectations

### Build/deployment dependencies
- Dist/Makefile changes indicate dependency on exact file manifests during source packaging and per-subdir builds.
- Version-script and map-file generation (`scripts/versions.awk`, `ld.so.map`) are critical to ABI stability.

### Documentation/test dependencies
- Numerous manual and testsuite updates track behavior changes, showing intent to keep docs and conformance tests aligned with API/ABI adjustments.

## Risks and Potential Regression Areas
1. Cross-arch relocation logic drift risk.
- Many architecture-specific `dl-machine` updates are coordinated but distributed; inconsistent adoption could create arch-specific loader regressions.

2. ABI transition risk around versioned symbols.
- Frequent `Versions.def` and per-library `Versions` edits create risk of symbol-version mismatch if any map node or assignment is incomplete.

3. NSS resolver buffer/error semantics fragility.
- Transition away from `dn_expand` and pointer/error contract changes (`h_errnop`, alias list handling) are subtle; backend inconsistency can manifest as incorrect errors or memory misuse.

4. Hurd offset-sentinel and wrapper semantics risk.
- Read/write rerouting via pread/pwrite + `-1` offset conventions requires all call sites and implementations to agree; partial migration could break I/O behavior.

5. stdio/libio sentinel-state correctness risk.
- Distinguishing closed-stream vs. non-file stream via `_fileno` sentinels affects many code paths; stale assumptions in older code could cause false-open checks or wrong error behavior.

6. Packaging/build reproducibility risk.
- Many `distribute`/`Dist` list edits and file moves can silently drop files from tarballs or break subdir builds if manifests diverge.

## Unresolved Cross-Chunk References
1. Leading truncated entry.
- Chunk starts with continuation text (`ne_rel): Likewise.`), so the owning date/author/file bullet begins in chunk `chunk-03cf2ec0e5dd-00001-of-00002`.

2. "Likewise" chains with missing anchor context.
- Several entries in this chunk use shorthand (`Likewise.`) whose originating full rationale may be defined immediately before the chunk boundary.

3. Change narrative continuity.
- Some items refer to prior/last patch context (e.g., "Fix last patch", "Correct last patch") whose initial patch description may reside in earlier bytes/chunk.

4. Per-file comprehensive accounting.
- This report is chunk-local and does not synthesize whole-file timelines or deduplicate repeated symbol/version updates across chunk `00001`.

## Notable Files with High Change Density in This Chunk
Based on chunk-local frequency sampling of bullet targets:
- `elf/dl-load.c`, `elf/Makefile`, `elf/dl-lookup.c`, `elf/rtld.c`, `elf/Versions`
- `stdio-common/vfprintf.c`, `stdio-common/vfscanf.c`, `stdio-common/Makefile`
- `malloc/malloc.c`
- `nscd/cache.c`, `nscd/connections.c`, `nscd/nscd_gethst_r.c`
- `nss/digits_dots.c`, `nss/getXXbyYY_r.c`, `nss/getXXbyYY.c`, `nss/nsswitch.c`
- `sysdeps/*/dl-machine.*` (multi-arch relocation work)

## Conclusion
This final chunk of `ChangeLog.10` captures a high-churn stabilization and ABI-shaping period: dynamic loader modularization, symbol version expansion, NSS/resolver API rework, Hurd I/O path restructuring, and robustification patches in stdio/malloc. The dominant technical risk profile is ABI/version-map correctness and distributed cross-architecture consistency, with explicit unresolved context at the chunk start that must be read from chunk `00001` for full provenance.
