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
