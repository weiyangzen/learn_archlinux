# Research: sources/base-system/glibc/malloc/memusagestat.c

Source group: `group-002409-6a8814d82e78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/malloc/malloc.c`
- Purpose: Core glibc allocator implementation (`ptmalloc2` lineage) for `malloc`/`free`/`realloc`/alignment APIs, with multi-arena concurrency, bin-based fit algorithms, mmap/brk backends, and allocator statistics/tuning.
- Important symbols/configuration: `malloc_chunk`, `malloc_state`, `malloc_par`; bin/tcache constants (`NBINS`, `TCACHE_*`), size/flag bits (`PREV_INUSE`, `IS_MMAPPED`, `NON_MAIN_ARENA`), tunables (`M_TRIM_THRESHOLD`, `M_MMAP_THRESHOLD`, `M_ARENA_*`), memory-tagging helpers (`tag_*`), safe-linking macros (`PROTECT_PTR`/`REVEAL_PTR`).
- Dependencies: Pulls in `morecore.c`, `arena.c`, `hooks.c`; relies on libc internals (`__libc_lock_*`, probes, `GLRO(dl_pagesize)`, THP helpers, random/getrandom, mmap/sbrk wrappers).
- Integration role: Exposes internal entry points (`__libc_malloc`, `__libc_free`, etc.) and exports public ABI via aliases (`malloc`, `free`, `mallinfo2`, `mallopt`, etc.); central node used by debugging/profiling layers.
- Risks: Extremely macro-heavy and invariant-sensitive; corruption checks are defensive but subtle. Tunable changes can shift fragmentation/perf behavior. Mixed paths (tcache, bins, mmap, arenas, memory tagging, THP) increase edge-case complexity.
- Study notes: Trace allocation lifecycle through `_int_malloc`/`_int_free_*`/`sysmalloc`/`systrim` first, then tcache fast paths, then `mallopt` and stats APIs. Chunk layout + flag semantics are the key mental model.

## `sources/base-system/glibc/malloc/malloc.h`
- Purpose: Public allocator header declaring standard and GNU malloc-family APIs plus structures/options for runtime tuning and stats.
- Important symbols/configuration: Prototypes for `malloc/calloc/realloc/reallocarray/free`, alignment allocators, `mallinfo`/`mallinfo2`, `mallopt` option constants (`M_TRIM_THRESHOLD`, `M_MMAP_THRESHOLD`, etc.), `malloc_info`, `malloc_trim`, `malloc_stats`.
- Dependencies: Standard headers (`features.h`, `stddef.h`, `stdio.h`) and glibc attribute macros for allocation/deallocation annotations.
- Integration role: User-facing ABI contract consumed by applications and tools; maps directly to implementations/aliases in `malloc.c`.
- Risks: `mallinfo` uses `int` fields (overflow-prone), `mallinfo2` preferred for large heaps; some historical knobs exist but are effectively deprecated/no-op in modern internals.
- Study notes: Compare this API surface with actual behavior in `malloc.c` (e.g., handling of `M_MXFAST`, `realloc(…,0)`, alignment semantics).

## `sources/base-system/glibc/malloc/mallocbug.c`
- Purpose: Small reproducer for a historical GNU malloc bug involving top-chunk/info-table interaction.
- Important symbols/configuration: Hardcoded allocation pattern and sizes (`0x3fa000`, `0x3000`, `0x7000`) with memory content checks via `memset`.
- Dependencies: Uses `<malloc.h>`, `malloc/free`, `memset`, `printf`.
- Integration role: Regression-style diagnostic program, not allocator runtime logic.
- Risks: `#define size_t unsigned int` is intentionally odd/legacy and non-portable; scenario is tightly layout-dependent.
- Study notes: Useful as historical context for why allocator boundary/integration checks were hardened.

## `sources/base-system/glibc/malloc/mcheck-impl.c`
- Purpose: Implements `mcheck` debug hooks that wrap allocations with guard metadata and poisoning to detect head/tail corruption and double-free.
- Important symbols/configuration: `struct hdr` sentinel header, magic constants (`MAGICWORD`, `MAGICFREE`, `MAGICBYTE`), pedantic global scan mode, hook flow (`*_mcheck_before/after`).
- Dependencies: `malloc-internal.h` debug infrastructure (`__debug_malloc`, `__malloc_debug_enable`, `debug_initialized`), `mcheck.h`, libc fatal/error paths.
- Integration role: Backend for standalone `mcheck` mode; validates blocks on free/realloc/probe and can abort via configurable callback.
- Risks: Must be initialized before normal allocations; intrusive wrapping changes allocation layout and performance; pedantic mode is expensive.
- Study notes: Read `checkhdr` and link/unlink logic first; they define corruption detection semantics.

## `sources/base-system/glibc/malloc/mcheck-init.c`
- Purpose: Auto-enable `mcheck` when linked with `-lmcheck`.
- Important symbols/configuration: `turn_on_mcheck()` and `__malloc_initialize_hook` assignment; compatibility symbol wiring.
- Dependencies: `malloc.h`, `mcheck.h`, `shlib-compat.h`.
- Integration role: Legacy activation mechanism for debug allocator checking without source changes.
- Risks: Depends on hook-era behavior; hook-based paths are historical and compatibility-focused.
- Study notes: Minimal glue layer; behavior is mostly in `mcheck-impl.c`/`mcheck.c`.

## `sources/base-system/glibc/malloc/mcheck.c`
- Purpose: Public `mcheck` API surface (`mcheck`, `mcheck_pedantic`, `mprobe`, `mcheck_check_all`).
- Important symbols/configuration: Conditional behavior via `IS_IN(libc)`; in-libc builds return disabled/failure, non-libc builds include `mcheck-impl.c`.
- Dependencies: `mcheck.h` and, outside libc, the full implementation unit.
- Integration role: Dispatch layer separating libc build constraints from standalone debug allocator mode.
- Risks: Surprising behavior: inside libc, `mcheck` APIs are effectively inert (`-1`/`MCHECK_DISABLED`).
- Study notes: Key is understanding build-context split, not algorithmic complexity.

## `sources/base-system/glibc/malloc/mcheck.h`
- Purpose: Public declarations for mcheck/mtrace debugging interfaces and status enum.
- Important symbols/configuration: `enum mcheck_status` (`MCHECK_OK`, `MCHECK_FREE`, `MCHECK_HEAD`, `MCHECK_TAIL`), APIs `mcheck`, `mcheck_pedantic`, `mprobe`, `mtrace`, `muntrace`.
- Dependencies: `features.h` and C linkage macros.
- Integration role: Header contract used by apps and by `mcheck.c` implementation.
- Risks: Must call `mcheck` early; API documents runtime checks but actual enablement depends on build/runtime path.
- Study notes: Pair with `mcheck-impl.c` to map each status to concrete guard checks.

## `sources/base-system/glibc/malloc/memusage.c`
- Purpose: `LD_PRELOAD` interposer (`libmemusage.so`) to profile heap/stack usage and optionally mmap-family calls at runtime.
- Important symbols/configuration: Wrapped `malloc/realloc/calloc/free/mmap/mremap/munmap`; per-call statistics in atomics; `struct header` magic tagging; peak tracking; buffered binary trace records (`struct entry`).
- Dependencies: `dlsym(RTLD_NEXT)`, atomics, timers/signals, `machine-sp.h` stack pointer helpers, file I/O; environment controls (`MEMUSAGE_*`).
- Integration role: Runtime instrumentation toolchain producer for `memusagestat`; emits summary on destructor and optional trace file.
- Risks: Interposer reentrancy/initialization ordering is delicate; only tracks allocations carrying its own header (passes others through); timer/signal sampling may affect determinism/perf.
- Study notes: Follow `me()` initialization and `update_data()` first; then each wrapped function’s accounting rules.

## `sources/base-system/glibc/malloc/memusage.sh`
- Purpose: CLI wrapper around `libmemusage.so` profiling and optional PNG generation.
- Important symbols/configuration: Sets `LD_PRELOAD`, `MEMUSAGE_OUTPUT`, `MEMUSAGE_PROG_NAME`, `MEMUSAGE_BUFFER_SIZE`, `MEMUSAGE_NO_TIMER`, `MEMUSAGE_TRACE_MMAP`; calls `memusagestat`.
- Dependencies: Bash, installed `libmemusage.so` and `memusagestat`; environment-variable contract with `memusage.c`.
- Integration role: User-facing orchestration entrypoint that runs target program with profiling and post-processes output.
- Risks: Uses `eval` for environment+command execution; argument parsing supports many abbreviated forms, increasing ambiguity handling paths.
- Study notes: Useful map of operational knobs and expected workflow (`run -> data -> optional png`).

## `sources/base-system/glibc/malloc/memusagestat.c`
- Purpose: Converts memusage binary trace data into PNG graphs (heap/stack/optional total, call-based or time-based x-axis).
- Important symbols/configuration: `struct entry` file format reader, argp options (`-t`, `-T`, `-x`, `-y`, `-s`), gd drawing pipeline, startup metadata repair logic for incomplete runs.
- Dependencies: `argp`, `gd` graphics library (`gdImage*`, fonts), file/stat APIs, gettext/version macros.
- Integration role: Visualization backend consumed by `memusage.sh`.
- Risks: Tight coupling to binary trace format from `memusage.c`; repair path assumes certain file invariants; graph scaling can mislead if maxima are corrupted.
- Study notes: First understand file header semantics (first two records) and how axes/scales are derived before reading drawing code.

## `sources/base-system/glibc/malloc/morecore.c`
- Purpose: Wrapper for allocator “morecore” backend, defaulting to `__sbrk`, with optional forced-failure mode.
- Important symbols/configuration: `__glibc_morecore(ptrdiff_t increment)`, static `__always_fail_morecore`, compatibility symbol `__default_morecore`.
- Dependencies: `__sbrk` and glibc compat symbol machinery.
- Integration role: Included by `malloc.c`; provides the `MORECORE` function pointer target used by `sysmalloc`/`systrim`.
- Risks: Backend failure/contiguity assumptions directly affect allocator growth path and mmap fallback behavior.
- Study notes: Small file but central to brk-path behavior; read together with `sysmalloc` and `MORECORE_*` macro logic in `malloc.c`.

