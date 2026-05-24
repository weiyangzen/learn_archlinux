# Research: sources/base-system/glibc/elf/dl-machine-reject-phdr.h

Source group: `group-002274-617636aeb145`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/elf/dl-deps.c`
- **Purpose:** Builds a flattened, unique dependency graph (`l_searchlist`, `l_initfini`) for one object, including `DT_NEEDED`, `DT_AUXILIARY`, and `DT_FILTER`.
- **Key symbols/config:** `expand_dst`, `preload`, `_dl_map_object_deps`, mark bit `l_reserved`, tags `AUXTAG`/`FILTERTAG`, exception path via `_dl_catch_exception`.
- **Dependencies:** `_dl_map_object`, `_dl_dst_count`/`_dl_dst_substitute`, `_dl_sort_maps`, `scratch_buffer`, `atomic_write_barrier`.
- **Integration role:** Core loader step before relocation/init order; enforces breadth-first dependency ordering and auxiliary-object precedence.
- **Risks/edge cases:** Complex in-place list surgery for AUX/FILTER reordering; mixed fatal/non-fatal DST behavior; uses `alloca` heavily; subtle error propagation (`errno_reason` + deferred `_dl_signal_exception`).
- **Study notes:** Trace `runp/orig/tail` mutations and the two lists (`l_searchlist` vs `l_initfini`) separately.

## `sources/base-system/glibc/elf/dl-diagnostics-cpu.c`
- **Purpose:** Stub CPU diagnostics hook.
- **Key symbols:** `_dl_diagnostics_cpu`.
- **Dependencies:** `dl-diagnostics.h`.
- **Integration role:** Called by `_dl_print_diagnostics`; arch ports can override.
- **Risks:** No output in generic build (expected).
- **Study notes:** Compare with sysdeps overrides for real CPU dump behavior.

## `sources/base-system/glibc/elf/dl-diagnostics-kernel.c`
- **Purpose:** Stub kernel diagnostics hook.
- **Key symbols:** `_dl_diagnostics_kernel`.
- **Dependencies:** `dl-diagnostics.h`.
- **Integration role:** Invoked by `_dl_print_diagnostics`.
- **Risks:** Generic build provides no kernel details.
- **Study notes:** Arch/platform files likely provide concrete implementation.

## `sources/base-system/glibc/elf/dl-diagnostics.c`
- **Purpose:** Emits ld.so diagnostic key-value output and exits.
- **Key symbols/config:** `_dl_print_diagnostics`, environment filtering (`unfiltered_envvar`), path/version printers.
- **Dependencies:** `GLRO` loader globals, hwcaps globals, build-time paths (`PREFIX`, `RTLD`, `SYSTEM_DIRS`), `_exit`.
- **Integration role:** Backend for `ld.so --list-diagnostics` style mode.
- **Risks/edge cases:** Filtered env vars still leak variable names; quoted-output logic is custom.  
  Notable code smell: octal escaping in `print_quoted_char` sets `buf[1]` and `buf[2]` from the same shift.
- **Study notes:** Output format stability matters for tooling/parsers.

## `sources/base-system/glibc/elf/dl-diagnostics.h`
- **Purpose:** Internal interface for ld.so diagnostics printing.
- **Key symbols:** `_dl_diagnostics_print_*`, `_dl_diagnostics_kernel`, `_dl_diagnostics_cpu`.
- **Dependencies:** `<stdint.h>`, hidden visibility conventions.
- **Integration role:** Contract between generic diagnostics and platform-specific emitters.
- **Risks:** Minimal; ABI is internal but format consumers may depend on behavior.
- **Study notes:** Keep symbol visibility (`attribute_hidden`) in mind for rtld internals.

## `sources/base-system/glibc/elf/dl-dst.h`
- **Purpose:** Macro helper to estimate buffer size needed for `$ORIGIN/$LIB/$PLATFORM` expansion.
- **Key symbols:** `DL_DST_REQUIRED`.
- **Dependencies:** `trusted-dirs.h`, `GLRO(dl_platformlen)`, `_dl_get_origin`, `is_rtld_link_map`.
- **Integration role:** Used before DST substitution to allocate scratch/output buffers safely.
- **Risks/edge cases:** Depends on lazy `l_origin` initialization semantics; macro side-effect complexity.
- **Study notes:** Read together with `_dl_dst_count`/`_dl_dst_substitute` in `dl-load.c`.

## `sources/base-system/glibc/elf/dl-early_allocate.c`
- **Purpose:** Early allocator wrapper for loader bootstrap.
- **Key symbols:** `_dl_early_allocate`.
- **Dependencies:** `__sbrk`.
- **Integration role:** Supplies memory before full allocator/runtime state is ready.
- **Risks:** `sbrk` portability/interaction constraints; returns `NULL` on `-1`.
- **Study notes:** Generic fallback; some platforms may override.

## `sources/base-system/glibc/elf/dl-environ.c`
- **Purpose:** Loader-side environment scanning and `unsetenv` implementation.
- **Key symbols:** `_dl_next_ld_env_entry`, `unsetenv`, hidden `__environ`.
- **Dependencies:** string ops only.
- **Integration role:** Parses `LD_*` knobs early; strips vars when needed for security/behavior.
- **Risks:** `unsetenv` always returns 0 and does linear compaction; intentionally simpler than libc public semantics.
- **Study notes:** `_dl_next_ld_env_entry` returns pointer after `"LD_"` prefix.

## `sources/base-system/glibc/elf/dl-exception.c`
- **Purpose:** Constructs/frees loader error objects (`struct dl_exception`) safely across bootstrap states.
- **Key symbols:** `_dl_exception_create`, `_dl_exception_create_format`, `_dl_exception_free`, `_dl_error_free`.
- **Dependencies:** malloc/free availability state, `_itoa`, fatal path `_dl_fatal_printf`.
- **Integration role:** Central error transport for `_dl_catch_exception` and dlerror-like flows.
- **Risks/edge cases:** Manual format parser only supports `%s`, `%x`, `%lx`/`%zx`; strict length accounting with fatal abort on mismatch.
- **Study notes:** `message_buffer` freeability depends on relocation/malloc readiness (`adjust_message_buffer`).

## `sources/base-system/glibc/elf/dl-execstack-tunable.c`
- **Purpose:** Applies `glibc.rtld.execstack` tunable policy at runtime.
- **Key symbols/config:** `_dl_handle_execstack_tunable`, modes `disable`/`force`, `GL(dl_stack_prot_flags)`.
- **Dependencies:** tunables infra, `_dl_make_stack_executable`, `__libc_stack_end`.
- **Integration role:** Enforces hard policy around executable stack during loader startup.
- **Risks:** `force` can hard-fail if platform cannot toggle stack permissions.
- **Study notes:** Behavior differs by architecture due to `_dl_make_stack_executable` backend.

## `sources/base-system/glibc/elf/dl-execstack.c`
- **Purpose:** Generic stub for making stack executable.
- **Key symbols:** `_dl_make_stack_executable`.
- **Dependencies:** `errno.h`.
- **Integration role:** Default backend when architecture-specific implementation is absent.
- **Risks:** Always returns `ENOSYS`; paired with tunable `force` implies fatal error.
- **Study notes:** Real behavior is sysdeps-dependent.

## `sources/base-system/glibc/elf/dl-find_object.c`
- **Purpose:** Implements `_dl_find_object` lookup from PC address to loaded object metadata, including async-signal-safe fast path.
- **Key symbols/config:** `_dlfo_main`, `_dlfo_nodelete_mappings`, segmented mutable structure `_dlfo_loaded_mappings[2]`, version counter `_dlfo_loaded_mappings_version`.
- **Dependencies:** atomic ops/fences, `link_map` namespace lists, conversion helpers from `dl-find_object.h`.
- **Integration role:** Supports unwind/introspection APIs and audit scenarios with dynamic `dlopen`/`dlclose`.
- **Risks/edge cases:** Concurrency model is subtle (transactional read + dual-copy updates); acknowledged quadratic tendencies on growth; tombstoning on dlclose via zero-length range.
- **Study notes:** Distinguish immutable startup arrays vs mutable segmented chain used after `dlopen`.

## `sources/base-system/glibc/elf/dl-find_object.h`
- **Purpose:** Internal data model and helpers for find-object subsystem.
- **Key symbols:** `struct dl_find_object_internal`, `_dl_find_object_internal_copy`, `_dl_find_object_from_map`, `_dl_find_object_to_external`.
- **Dependencies:** atomic relaxed loads/stores, optional fields gated by `DLFO_STRUCT_HAS_*`.
- **Integration role:** Boundary between `link_map` and exported `struct dl_find_object`.
- **Risks:** Requires careful memory-order assumptions upheld by caller logic.
- **Study notes:** `_dl_find_object_from_map` also marks `l_find_object_processed`.

## `sources/base-system/glibc/elf/dl-fini.c`
- **Purpose:** Runs destructors (`fini`) for remaining objects across namespaces in dependency order.
- **Key symbols:** `_dl_fini`, `_dl_sort_maps`, `_dl_call_fini`, audit hooks.
- **Dependencies:** loader lock, namespace tables, audit interfaces.
- **Integration role:** Ordered process teardown respecting dependency semantics and auditing phases.
- **Risks/edge cases:** Complex lock choreography (collect under lock, execute without lock); handles proxy maps/audit namespaces specially.
- **Study notes:** Namespace iteration is reverse order; base namespace finalized last among loops due ordering logic.

## `sources/base-system/glibc/elf/dl-hwcaps-subdirs.c`
- **Purpose:** Generic “no hwcaps subdirs” implementation.
- **Key symbols:** `_dl_hwcaps_subdirs = ""`, `_dl_hwcaps_subdirs_active() -> 0`.
- **Dependencies:** `dl-hwcaps.h`.
- **Integration role:** Baseline fallback for architectures without defined glibc-hwcaps dirs.
- **Risks:** None; explicit no-op behavior.
- **Study notes:** Arch ports override to enable optimized subdir selection.

## `sources/base-system/glibc/elf/dl-hwcaps.c`
- **Purpose:** Builds prioritized glibc-hwcaps directory list and priority table.
- **Key symbols/config:** `_dl_important_hwcaps`, `_dl_hwcaps_priorities`, masked splitting via `_dl_hwcaps_split_masked`.
- **Dependencies:** malloc/error signaling, prefix `GLIBC_HWCAPS_PREFIX`, active-bitmask provider.
- **Integration role:** Feeds loader search path selection and cache priority decisions.
- **Risks:** Allocation failures are fatal loader errors; insertion-sort/linear splitting expected small-N.
- **Study notes:** Output includes terminal empty entry (base dir) and parallel name-priority table.

## `sources/base-system/glibc/elf/dl-hwcaps.h`
- **Purpose:** Shared types/helpers/APIs for hwcaps parsing and prioritization.
- **Key symbols:** split iterators, `_dl_hwcaps_subdirs_build_bitmask`, `struct dl_hwcaps_priority`.
- **Dependencies:** tunables headers, fixed 32-bit subdir mask model.
- **Integration role:** Contract used by hwcaps computation, split utilities, and cache logic.
- **Risks:** 32-subdir cap from `uint32_t`; callers must respect mask/list semantics.
- **Study notes:** `MASK == NULL` means allow all names; `BITMASK == -1` means no bit filtering.

## `sources/base-system/glibc/elf/dl-hwcaps_split.c`
- **Purpose:** Implements colon-separated hwcaps splitting and filtering.
- **Key symbols:** `_dl_hwcaps_split`, `_dl_hwcaps_split_masked`, `_dl_hwcaps_contains`.
- **Dependencies:** `strchr`, `strlen`, `memcmp`.
- **Integration role:** Primitive iterator reused by hwcaps counting/copying/priorities.
- **Risks:** Assumes subject entries are non-empty for masked API contract.
- **Study notes:** Splitter skips empty segments caused by repeated `:`.

## `sources/base-system/glibc/elf/dl-init.c`
- **Purpose:** Executes constructors for loaded objects in dependency-correct order.
- **Key symbols:** `call_init`, `_dl_init`, handles `DT_PREINIT_ARRAY`, `DT_INIT`, `DT_INIT_ARRAY`.
- **Dependencies:** `l_initfini`, debug mask `DL_DEBUG_IMPCALLS`.
- **Integration role:** Runtime startup/init phase after relocation and dependency sorting.
- **Risks/edge cases:** Circular deps rely on `l_init_called` guard; proxy maps skipped.
- **Study notes:** Main executable preinit runs before dependency init traversal.

## `sources/base-system/glibc/elf/dl-is_dso.h`
- **Purpose:** Heuristic filename classifier for likely DSO names.
- **Key symbols:** `_dl_is_dso`.
- **Dependencies:** string matching.
- **Integration role:** Utility heuristic (not authoritative ELF validation).
- **Risks:** False positives/negatives by design; name-based only.
- **Study notes:** Recognizes `lib*.so*`, `ld-*.so*`, `ld.so.*`, `ld64.so.*`.

## `sources/base-system/glibc/elf/dl-iterate_cpu.h`
- **Purpose:** Inline iterator to walk CPUs for diagnostics by attempting affinity pinning.
- **Key symbols:** `struct dl_iterate_cpu`, `_dl_iterate_cpu_init`, `_dl_iterate_cpu_next`.
- **Dependencies:** `_dl_getaffinity`, `_dl_setaffinity`, `_dl_getcpu`.
- **Integration role:** Shared helper for CPU diagnostics emitters.
- **Risks/edge cases:** Fixed bitmap capacity (8192 CPUs); affinity failures degrade to limited reporting; unsigned wrap trick for initial index.
- **Study notes:** Requested CPU and observed CPU/node are intentionally decoupled.

## `sources/base-system/glibc/elf/dl-iteratephdr.c`
- **Purpose:** Implements `dl_iterate_phdr` traversal over loaded objects.
- **Key symbols:** `__dl_iterate_phdr`, cancellation cleanup handler, weak alias.
- **Dependencies:** loader write lock, namespace selection using caller PC (`SHARED` case), TLS query callback.
- **Integration role:** Public introspection API for unwinders/profilers/tools.
- **Risks:** Holds loader lock while invoking callback (reentrancy expectations matter); namespace chosen by caller address heuristics.
- **Study notes:** Fills `dlpi_adds/subs` based on `GL(dl_load_adds)` and loaded count snapshot.

## `sources/base-system/glibc/elf/dl-libc.c`
- **Purpose:** libc-internal wrappers for dlopen/dlsym/dlvsym/dlclose with simplified error handling.
- **Key symbols:** `__libc_dlopen_mode`, `__libc_dlsym`, `__libc_dlvsym`, `__libc_dlclose`, `dlerror_run`.
- **Dependencies:** rtld hooks (`dl_dlfcn_hook`), catch-error machinery, symbol lookup core.
- **Integration role:** Lets libc use dynamic loading without exposing libdl-style error strings broadly.
- **Risks:** Swallows detailed dlerror text by design; hook behavior can redirect semantics.
- **Study notes:** Static-only private lookup path targets `GLIBC_PRIVATE` symbol version.

## `sources/base-system/glibc/elf/dl-libc_freeres.c`
- **Purpose:** Frees loader-owned heap allocations during `__libc_freeres`.
- **Key symbols:** `free_slotinfo`, `__rtld_libc_freeres`.
- **Dependencies:** namespace link maps, search dir lists, TLS slotinfo chains, `_dl_find_object_freeres`.
- **Integration role:** Cleanup path to reduce leak reports and release dynamic loader runtime memory.
- **Risks/edge cases:** Frees only when structures are demonstrably unused; mixed allocators/bootstrap allocations require selective freeing.
- **Study notes:** Guarded handling of initial TLS slotinfo element is important.

## `sources/base-system/glibc/elf/dl-load.c`
- **Purpose:** Central object loading pipeline: search paths, open/verify ELF, map segments, process metadata, register object.
- **Key symbols/config:** `_dl_map_new_object`, `_dl_map_object_from_fd`, `_dl_init_paths`, `open_verify`, `open_path`, DST helpers (`_dl_dst_count`, `_dl_dst_substitute`), RUNPATH/RPATH cache.
- **Dependencies:** massive integration with mmap, ELF parsing, tunables, hwcaps, audit hooks, cache, TLS assignment, debugger/audit notifications.
- **Integration role:** Core runtime linker engine for startup and `dlopen`.
- **Risks/edge cases:** Security-sensitive DST/$ORIGIN rules (especially SUID/SGID), many fallback/error branches, subtle interaction of RUNPATH/RPATH precedence and namespace behavior.
- **Study notes:** Track lifecycle phases: discover path -> verify ELF -> scan phdrs -> map -> dynamic info -> post-map policy checks -> namespace insertion.

## `sources/base-system/glibc/elf/dl-load.h`
- **Purpose:** Shared loader mapping definitions and PT_LOAD iterator utilities.
- **Key symbols:** `struct filebuf`, `struct loadcmd`, `struct dl_pt_load_iterator`, inline phdr accessors.
- **Dependencies:** ELF types, mmap flags, no-cancel I/O wrappers.
- **Integration role:** Header-level mechanics used by `dl-load.c` and mapping backends (`dl-map-segments.h`).
- **Risks:** Iterator correctness under chunked reads is foundational for mapping safety.
- **Study notes:** `FILEBUF_SIZE` heuristic optimized for common phdr table sizes, with slow-path recovery.

## `sources/base-system/glibc/elf/dl-lookup-direct.c`
- **Purpose:** Fast symbol lookup constrained to a single object with required version match.
- **Key symbols:** `_dl_lookup_direct`, local `check_match`.
- **Dependencies:** GNU hash / SysV hash tables, version tables (`l_versyms`, `l_versions`).
- **Integration role:** Specialized resolver path where dependency traversal is unnecessary.
- **Risks:** Requires versioning expectations to hold; silently returns `NULL` on mismatch.
- **Study notes:** Optimized for successful GNU-hash lookup; falls back to SysV hash if needed.

## `sources/base-system/glibc/elf/dl-lookup.c`
- **Purpose:** Full cross-scope symbol resolution engine for relocations/dlsym.
- **Key symbols/config:** `_dl_lookup_symbol_x`, `do_lookup_x`, `check_match`, unique-symbol table handling, dependency recording (`add_dependency`), NODELETE marking.
- **Dependencies:** hash functions, versioning, loader locks/GSCOPE, debug/audit flags, relocation type-class policies.
- **Integration role:** One of the most critical correctness paths for dynamic linking semantics.
- **Risks/edge cases:** High complexity around concurrency, map removal races, protected symbols, weak/global/unique binding semantics; fallback recursion if dependency target vanished.
- **Study notes:** Study in layers: match predicate -> per-map hash scan -> scope iteration -> post-lookup dependency bookkeeping.

## `sources/base-system/glibc/elf/dl-machine-reject-phdr.h`
- **Purpose:** Generic machine hook scaffold for rejecting incompatible phdr combinations.
- **Key symbols:** `struct dl_machine_phdr_info`, `elf_machine_phdr_*` inline stubs.
- **Dependencies:** none beyond ELF types/bool.
- **Integration role:** Plug-point for arch-specific phdr validation during load scan.
- **Risks:** Generic implementation accepts all (`false`), so security/compat constraints depend on overrides.
- **Study notes:** Used by `_dl_map_object_scan_phdrs` in `dl-load.c`.

## `sources/base-system/glibc/elf/dl-main.h`
- **Purpose:** Startup-mode/state definitions for ld.so command-line/environment processing.
- **Key symbols/config:** `SECURE_NAME_LIMIT`, `SECURE_PATH_LIMIT`, `struct audit_list`, `enum rtld_mode`, `struct dl_main_state`, `call_init_paths`.
- **Dependencies:** loader globals and path init interface.
- **Integration role:** Organizes early control-plane data before/around rtld main execution.
- **Risks:** Security limits are compile-time fallbacks if `NAME_MAX/PATH_MAX` absent.
- **Study notes:** Good entry point for understanding ld.so modes (`trace`, `verify`, `list_diagnostics`, etc.).

## `sources/base-system/glibc/elf/dl-map-segments.h`
- **Purpose:** Generic backend that maps PT_LOAD segments and zero-fills BSS areas.
- **Key symbols:** `_dl_map_segment`, `_dl_map_segments`, `_dl_postprocess_loadcmd`.
- **Dependencies:** mmap/mprotect/munmap, iterator from `dl-load.h`, VMA naming helper.
- **Integration role:** Low-level memory mapping phase invoked by `dl-load.c`.
- **Risks/edge cases:** Alignment > page size path is delicate; hole handling and protection transitions must be exact; BSS mapping failures are fatal.
- **Study notes:** ET_DYN case reserves whole range first, then remaps segments to maintain relative layout.

## `sources/base-system/glibc/elf/dl-minimal-malloc.c`
- **Purpose:** Tiny bootstrap allocator for loader/static init before full malloc is reliable.
- **Key symbols:** `__minimal_malloc/calloc/free/realloc`, globals `alloc_ptr/alloc_end/alloc_last_block`.
- **Dependencies:** `_end` symbol, `mmap`, loader page size, `MALLOC_ALIGNMENT`.
- **Integration role:** Early memory provider used during rtld bootstrap and some static contexts.
- **Risks/edge cases:** LIFO-only free semantics; simplistic growth strategy; assumes zeroed fresh pages and enforces via clear-on-free.
- **Study notes:** Correctness depends on callers respecting “only free last block” contract.

