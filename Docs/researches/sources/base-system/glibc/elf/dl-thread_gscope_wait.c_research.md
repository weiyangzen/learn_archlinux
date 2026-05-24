# Research: sources/base-system/glibc/elf/dl-thread_gscope_wait.c

Source group: `group-002275-1f5f4b19f146`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/elf/dl-minimal.c`
- **Purpose:** Provides tiny rtld-safe replacements (malloc switching, strerror/assert/fatal, `_itoa`, `strsep`) used before full libc/runtime state is ready.
- **Key symbols/config:** `__rtld_{malloc,calloc,realloc,free}` function pointers in RELRO; `__rtld_malloc_init_stubs`, `__rtld_malloc_init_real`, `__rtld_malloc_is_complete`; weak `__assert_fail`, `__strerror_r`, `__sigjmp_save`.
- **Dependencies/integration:** Uses `_dl_lookup_symbol_x` + `_dl_sym_post` to late-bind real malloc from libc `GLIBC_2.0`; integrates with early relocation constraints and RELRO timing.
- **Risks/study notes:** Pointer swap must happen atomically for consistency; limited `__strerror_r` and partial `strsep`; early-boot assumptions are strict (no stdio, minimal allocations).

### `sources/base-system/glibc/elf/dl-misc.c`
- **Purpose:** Misc rtld utilities: mmap whole file, name matching, next-prime selection, early numeric parsing.
- **Key symbols/config:** `_dl_sysdep_read_whole_file`, `_dl_name_match_p`, `_dl_higher_prime_number`, `_dl_strtoul`.
- **Dependencies/integration:** Depends on nocancel syscalls and `link_map` naming structures; `_dl_strtoul` is used before full errno/runtime readiness.
- **Risks/study notes:** `_dl_higher_prime_number` has no hard failure path when out of range (debug-only `#if 0` abort); `_dl_strtoul` intentionally omits errno semantics.

### `sources/base-system/glibc/elf/dl-mutex.c`
- **Purpose:** Placeholder TU for generic recursive loader locking.
- **Key symbols/config:** No code; comment says init in `__tls_pre_init_tp` (`dl-tls_init_tp.c`).
- **Dependencies/integration:** Lock implementation is architecture/platform glue elsewhere.
- **Risks/study notes:** Easy to miss because file is intentionally empty; behavior comes from other rtld lock primitives.

### `sources/base-system/glibc/elf/dl-object.c`
- **Purpose:** Allocates and initializes new `link_map` objects; links them into namespace list.
- **Key symbols/config:** `_dl_add_to_namespace_list`, `_dl_new_object`; fields `l_scope`, `l_local_scope`, `l_origin`, audit state, serials.
- **Dependencies/integration:** Uses rtld locks (`dl_load_write_lock`), namespace globals `GL(dl_ns)`, loader-chain scope construction, origin derivation (`getcwd`/path handling).
- **Risks/study notes:** Complex path/origin edge cases (`origin=(char*)-1` sentinel); scope ordering/deepbind behavior is subtle and security-relevant.

### `sources/base-system/glibc/elf/dl-open.c`
- **Purpose:** Core `dlopen/dlmopen` pipeline: map, dependency load, version checks, relocation, TLS/scope/global updates, constructors, rollback.
- **Key symbols/config:** `_dl_open`, `dl_open_worker_begin`, `add_to_global_{resize,update}`, `resize/update_scopes`, `resize/update_tls_slotinfo`, `activate_nodelete`.
- **Dependencies/integration:** Coordinates loader locks (`dl_load_lock`, `dl_load_tls_lock`), debugger/audit hooks, namespace state, TLS generation, `_dl_find_object_update`, `_dl_init`.
- **Risks/study notes:** Explicit two-phase “no-failure-after-demarcation” design; known FIXME paths (e.g., bug 16134 memory-failure handling in TLS update); recursive `dlopen` and pending-global bookkeeping are tricky.

### `sources/base-system/glibc/elf/dl-origin.c`
- **Purpose:** Computes `$ORIGIN` base from `LD_ORIGIN_PATH` in this generic implementation.
- **Key symbols/config:** `_dl_get_origin`; `_dl_canonicalize` stub returns `NULL`.
- **Dependencies/integration:** Uses global `GLRO(dl_origin_path)` and allocates copy with trailing slash stripping.
- **Risks/study notes:** Limited generic behavior; canonicalization is intentionally unimplemented here and provided by sysdep variants.

### `sources/base-system/glibc/elf/dl-printf.c`
- **Purpose:** Minimal formatter for loader diagnostics/fatal output without full stdio.
- **Key symbols/config:** `_dl_debug_vdprintf`, `_dl_debug_printf`, `_dl_dprintf`, `_dl_fatal_printf`; `NIOVMAX=64`, limited format set (`%d/%u/%x/%s/%*.*` subset).
- **Dependencies/integration:** Uses `_dl_writev`, `_itoa`, direct `writev` path; tag mode prepends PID for debug logs.
- **Risks/study notes:** Strictly limited format grammar (`assert` on unsupported specifier); output truncation/behavior relies on iovec capacity and caller discipline.

### `sources/base-system/glibc/elf/dl-profile.c`
- **Purpose:** Implements `LD_PROFILE` shared profiling with mmap-backed concurrent gmon-like data.
- **Key symbols/config:** `_dl_start_profile`, `_dl_mcount`; shared counters `narcsp`, `narcs`, `froms/tos` structures, atomic increments.
- **Dependencies/integration:** Consumes `GL(dl_profile_map)` segments, writes/validates profile file format, calls `__profil` for histogram sampling.
- **Risks/study notes:** Concurrency is lock-light and race-tolerant by design; fixed-capacity arc table can saturate; format/version checks are strict and reject mismatches.

### `sources/base-system/glibc/elf/dl-readonly-area.c`
- **Purpose:** Determines whether an address range is read-only within a loaded ELF object (including RELRO handling).
- **Key symbols/config:** `_dl_readonly_area`, helper `check_relro`; returns `enum dl_readonly_area_error_type`.
- **Dependencies/integration:** Uses `_dl_find_object`, `link_map` phdrs, page alignment macros, RELRO metadata.
- **Risks/study notes:** Mixed-segment coverage logic is nontrivial; writable PT_LOAD + RELRO carve-out behavior must remain exact.

### `sources/base-system/glibc/elf/dl-reloc-static-pie.c`
- **Purpose:** Early self-relocation for static PIE executables.
- **Key symbols/config:** `_dl_relocate_static_pie`; computes `l_addr` using PT_LOAD offset-0 segment; `ELF_DYNAMIC_RELOCATE`.
- **Dependencies/integration:** Ties into `dl-machine.h`, dynamic info parsing, debugger setup (`_dl_debug_initialize`, `elf_setup_debug_entry`).
- **Risks/study notes:** Correct load-bias computation is architecture-sensitive; runs before normal runtime invariants are established.

### `sources/base-system/glibc/elf/dl-reloc.c`
- **Purpose:** Performs object relocation, RELRO protection, static TLS allocation checks, relocation-type error reporting.
- **Key symbols/config:** `_dl_relocate_object{,_no_relro}`, `_dl_protect_relro`, `_dl_try_allocate_static_tls`, `_dl_allocate_static_tls`, `_dl_reloc_bad_type`.
- **Dependencies/integration:** Uses machine-specific `ELF_DYNAMIC_RELOCATE`, symbol lookup cache in `link_map`, `mprotect` for TEXTREL and RELRO.
- **Risks/study notes:** TEXTREL path temporarily makes code writable; optional static TLS accounting affects perf/fallbacks; OOM paths vary (exception vs fatal).

### `sources/base-system/glibc/elf/dl-runtime.c`
- **Purpose:** Lazy PLT binding fast/slow paths, including auditing and profile hooks.
- **Key symbols/config:** `_dl_fixup`, `_dl_profile_fixup`; relocation result cache `l_reloc_result[reloc_index]`, IFUNC invocation.
- **Dependencies/integration:** Uses lookup in scope, GSCOPE thread flags, machine PLT fixup helpers, audit callbacks.
- **Risks/study notes:** Concurrency around `reloc_result->init` is explicitly noted as racy-but-expected (bug 23790 context); IFUNC/lazy interactions are delicate.

### `sources/base-system/glibc/elf/dl-runtime.h`
- **Purpose:** Generic helpers mapping PLT trampoline argument to relocation offset/index.
- **Key symbols/config:** `reloc_offset`, `reloc_index`.
- **Dependencies/integration:** Used by runtime fixup logic; archs may override semantics elsewhere.
- **Risks/study notes:** Generic identity/division behavior assumes matching trampoline contract.

### `sources/base-system/glibc/elf/dl-sbrk.c`
- **Purpose:** Reuses generic `sbrk.c` for loader build with hidden `__curbrk`.
- **Key symbols/config:** `extern void *__curbrk attribute_hidden;` then `#include <sbrk.c>`.
- **Dependencies/integration:** Build-time composition trick, not standalone logic.
- **Risks/study notes:** Inclusion-based reuse means behavior tracks libc `sbrk.c`; symbol visibility is the loader-specific tweak.

### `sources/base-system/glibc/elf/dl-scope.c`
- **Purpose:** Deferred/free-list based scope-array deallocation to avoid races.
- **Key symbols/config:** `_dl_scope_free`; `GL(dl_scope_free_list)`, `THREAD_GSCOPE_WAIT`.
- **Dependencies/integration:** Interacts with global scope lock/wait model and free batching.
- **Risks/study notes:** Memory may be retained until quiescent point; fallback path frees immediately after wait.

### `sources/base-system/glibc/elf/dl-scratch-buffer.c`
- **Purpose:** Implements loader scratch buffer spill allocation backend (malloc vs mmap).
- **Key symbols/config:** `_dl_scratch_buffer_allocate`, `_dl_scratch_buffer_free`; backends `INLINE/MMAP/MALLOC`; flag `DL_SCRATCH_NO_MALLOC`.
- **Dependencies/integration:** Consults `__rtld_malloc_is_complete`; uses `__set_vma_name` for mmap labeling.
- **Risks/study notes:** One-shot contract enforced by assert; early allocator state can force mmap to avoid minimal malloc/free mismatch.

### `sources/base-system/glibc/elf/dl-scratch-buffer.h`
- **Purpose:** API and rationale for loader-only scratch buffer abstraction.
- **Key symbols/config:** `struct dl_scratch_buffer`, `DL_SCRATCH_BUFFER_INLINE_SIZE=256`, inline wrappers `dl_scratch_buffer_{init,allocate,free}`.
- **Dependencies/integration:** Couples to loader allocation constraints (reentrancy, early allocator completeness).
- **Risks/study notes:** Not a growable vector; callers must know final size upfront and follow allocate-once lifecycle.

### `sources/base-system/glibc/elf/dl-setup_hash.c`
- **Purpose:** Parses/caches SYSV or GNU hash table pointers in `link_map`.
- **Key symbols/config:** `_dl_setup_hash`; fields `l_nbuckets`, `l_gnu_*`, `l_buckets/l_chain`; `ELF_MACHINE_XHASH_SETUP`.
- **Dependencies/integration:** Depends on dynamic section pointers and machine hooks (e.g., MIPS xhash handling).
- **Risks/study notes:** Assumes GNU hash bitmask word count is power-of-two (`assert`); wrong parsing breaks all symbol lookup.

### `sources/base-system/glibc/elf/dl-sort-maps.c`
- **Purpose:** Orders DSOs by dependency for init/fini processing (original vs DFS algorithm).
- **Key symbols/config:** `_dl_sort_maps_original`, `_dl_sort_maps_dfs`, `dfs_traversal`, `_dl_sort_maps_init`, tunable `glibc.rtld.dynamic_sort`.
- **Dependencies/integration:** Uses `l_initfini`, `l_reldeps`, `l_visited`; integrates with loader tunables.
- **Risks/study notes:** Cycle handling and `force_first` reinsertion can violate some edges by necessity; fini-specific second pass prioritizes static deps over reldeps.

### `sources/base-system/glibc/elf/dl-static-tls.h`
- **Purpose:** Macros/prototype for validating or allocating static TLS during relocations.
- **Key symbols/config:** `HAVE_STATIC_TLS`, `CHECK_STATIC_TLS`, `TRY_STATIC_TLS`, `_dl_try_allocate_static_tls`.
- **Dependencies/integration:** Used by relocation code paths handling TLS relocation models.
- **Risks/study notes:** Optional TLS path assumes caller fallback exists; forced dynamic TLS offsets are hard failure points.

### `sources/base-system/glibc/elf/dl-support.c`
- **Purpose:** Supplies rtld global state/init routines for static libc context.
- **Key symbols/config:** Defines core globals (`_dl_ns`, locks, `_dl_main_map`, debug flags, hwcaps/tunables state), `_dl_aux_init`, `_dl_non_dynamic_init`, `_dl_get_dl_main_map`.
- **Dependencies/integration:** Central bootstrap glue: vDSO setup, env sanitization, path init, RELRO protect, auxv parsing, lock definitions.
- **Risks/study notes:** Massive integration surface; initialization order is critical (secure mode/env stripping/paths/RELRO).

### `sources/base-system/glibc/elf/dl-sym-post.h`
- **Purpose:** Post-processes `dlsym` results (IFUNC resolve + audit hook), and robust caller-map fallback.
- **Key symbols/config:** `_dl_sym_find_caller_link_map`, `_dl_sym_post`.
- **Dependencies/integration:** Uses `_dl_find_dso_for_object`, base namespace fallback, `_dl_audit_symbind_alt`.
- **Risks/study notes:** Handles constructor tail-call-to-dlsym edge case where caller appears inside ld.so and `l_scope` is NULL.

### `sources/base-system/glibc/elf/dl-sym.c`
- **Purpose:** Implements `_dl_sym`/`_dl_vsym` lookups for `RTLD_DEFAULT`, `RTLD_NEXT`, and explicit handles.
- **Key symbols/config:** `do_sym`, `_dl_vsym`, `_dl_sym`, TLS symbol handling via `_dl_tls_symaddr`.
- **Dependencies/integration:** Relies on `dl_lookup_symbol_x`, GSCOPE locking in multithread cases, version hash (`_dl_elf_hash`), `_dl_sym_post`.
- **Risks/study notes:** `RTLD_NEXT` validation for non-dynamically-loaded callers; thread-safety hinges on exception-wrapped GSCOPE locking path.

### `sources/base-system/glibc/elf/dl-sysdep.c`
- **Purpose:** Stub indicating OS-specific support missing.
- **Key symbols/config:** `#error dl-sysdep support missing.`
- **Dependencies/integration:** Replaced by platform/sysdep implementation in real builds.
- **Risks/study notes:** Not buildable as-is; signals mandatory sysdep specialization.

### `sources/base-system/glibc/elf/dl-thread_gscope_wait.c`
- **Purpose:** Empty default marker that out-of-line `__thread_gscope_wait` is not used.
- **Key symbols/config:** Comment-only file.
- **Dependencies/integration:** Behavior is inline/arch-specific elsewhere.
- **Risks/study notes:** Placeholder can hide where actual waiting logic resides.

### `sources/base-system/glibc/elf/dl-tls.c`
- **Purpose:** Full TLS lifecycle in loader: surplus sizing, module ID assignment, DTV growth/update, `__tls_get_addr`, static/dynamic TLS allocation/init/deallocation.
- **Key symbols/config:** `_dl_tls_static_surplus_init`, `_dl_assign_tls_modid`, `_dl_determine_tlsoffset`, `_dl_allocate_tls{,_init,_storage}`, `_dl_update_slotinfo`, `__tls_get_addr`, `_dl_add_to_slotinfo`.
- **Dependencies/integration:** Deeply tied to namespace/module loading, loader locks, atomics, tunables (`rtld.nns`, `optional_static_tls`), thread list iteration for static TLS init.
- **Risks/study notes:** Highly concurrent and architecture-layout dependent (`TLS_TCB_AT_TP` vs `TLS_DTV_AT_TP`); several OOM paths still fatal (not exception-safe); reentrant TLS allocation guard exists for interposed malloc edge cases.

### `sources/base-system/glibc/elf/dl-tls_block_align.h`
- **Purpose:** Computes TLS block allocation size and aligned TCB/TLS placement.
- **Key symbols/config:** `_dl_tls_block_size_with_pre`, `_dl_tls_block_align`.
- **Dependencies/integration:** Uses global static TLS size/alignment, ABI layout macros.
- **Risks/study notes:** Alignment/zeroing rules are ABI-critical; wrong offset breaks thread pointer/TLS correctness.

### `sources/base-system/glibc/elf/dl-tls_init_tp.c`
- **Purpose:** Generic no-op hooks for post-`TLS_INIT_TP` completion.
- **Key symbols/config:** `__tls_pre_init_tp`, `__tls_init_tp` (empty).
- **Dependencies/integration:** Architectures can override or extend these hooks.
- **Risks/study notes:** Placeholder nature means lock/TLS pre-init may actually happen in arch code.

### `sources/base-system/glibc/elf/dl-trampoline.c`
- **Purpose:** Enforces requirement for arch-specific PLT trampolines.
- **Key symbols/config:** `#error "Architecture specific PLT trampolines must be defined."`
- **Dependencies/integration:** Must be replaced per target architecture.
- **Risks/study notes:** Build-time guard; no generic runtime fallback.

### `sources/base-system/glibc/elf/dl-tunable-types.h`
- **Purpose:** Internal tunable type metadata and security-level enums.
- **Key symbols/config:** `tunable_type_code_t`, `tunable_type_t`, `tunable_seclevel_t`, helper `unsigned_tunable_type`.
- **Dependencies/integration:** Included by generated tunables list/header pipeline.
- **Risks/study notes:** Type code drives bounds/parsing semantics; mismatch would corrupt tunable validation.

### `sources/base-system/glibc/elf/dl-tunables.c`
- **Purpose:** Parses env/tunable strings and initializes runtime tunable values with bounds/security handling.
- **Key symbols/config:** `__tunables_init`, `parse_tunables`, `tunable_initialize`, `__tunable_get_val`, `__tunable_set_val`, `_dl_strtoul` numeric parser usage.
- **Dependencies/integration:** Integrates with generated `tunable_list`, env aliases, secure mode (`__libc_enable_secure`), loader printf/warning path.
- **Risks/study notes:** Parser is strict; malformed `GLIBC_TUNABLES` ignored with warnings; secure-mode short-circuits env processing.

### `sources/base-system/glibc/elf/dl-tunables.h`
- **Purpose:** Public internal API/macros for tunable get/set/default/initialized access.
- **Key symbols/config:** `TUNABLE_GET*`, `TUNABLE_SET*`, `tunable_is_name`, compare helpers.
- **Dependencies/integration:** Depends on generated `dl-tunable-list.h`; consumed broadly by rtld/libc subsystems.
- **Risks/study notes:** Macro-heavy interface can obscure type/bounds expectations; namespace macros (`TOP_NAMESPACE`, `TUNABLE_NAMESPACE`) alter call style.

### `sources/base-system/glibc/elf/dl-tunables.list`
- **Purpose:** Declarative source of tunables and metadata for code generation.
- **Key symbols/config:** Namespaces (`glibc.elf`, `glibc.malloc`, `glibc.rtld`, `glibc.mem`, `glibc.gmon`), min/max/default/env_alias (e.g., `rtld.nns`, `rtld.dynamic_sort`).
- **Dependencies/integration:** Feeds generated tunable enums/list used by `dl-tunables.c`.
- **Risks/study notes:** Duplicate `rtld` blocks are intentional list structure; bounds/defaults directly affect startup/runtime behavior and compatibility.

### `sources/base-system/glibc/elf/dl-unmap-segments.h`
- **Purpose:** Generic unmap helper for loaded object segments.
- **Key symbols/config:** `_dl_unmap_segments` unmaps `[l_map_start, l_map_end)`.
- **Dependencies/integration:** Assumes `_dl_map_segments` created contiguous mapping with PROT_NONE gap fills.
- **Risks/study notes:** Relies on mapping invariants; incorrect `l_map_{start,end}` would unmap wrong range.

### `sources/base-system/glibc/elf/dl-usage.c`
- **Purpose:** Implements ld.so CLI diagnostics: usage/help/version and search-path/hwcaps display.
- **Key symbols/config:** `_dl_usage`, `_dl_help`, `_dl_version`, path printers, hwcaps subdir reporting.
- **Dependencies/integration:** Uses loader output functions, state from `dl-main` and path/hwcaps initialization.
- **Risks/study notes:** Help output intentionally reflects runtime search ordering; path initialization may be lazily triggered for diagnostics.

### `sources/base-system/glibc/elf/dl-version.c`
- **Purpose:** Validates symbol version requirements/definitions across loaded DSOs and builds version lookup tables.
- **Key symbols/config:** `find_needed`, `match_symbol`, `_dl_check_map_versions`, `_dl_check_all_versions`; tracks `l_versions`, `l_nversions`, `l_dt_relr_ref`.
- **Dependencies/integration:** Uses DT_VERNEED/DT_VERDEF/DT_VERSYM parsing, exception signaling, name matching against namespace/searchlist.
- **Risks/study notes:** Strict format/version checks; special enforcement for `DT_RELR` requiring `GLIBC_ABI_DT_RELR` dependency on libc-linked objects.

### `sources/base-system/glibc/elf/dl-write.c`
- **Purpose:** `_dl_write` wrapper over `writev` with private-errno safety behavior.
- **Key symbols/config:** `_dl_write`; returns negative errno on failure.
- **Dependencies/integration:** Uses `GL(dl_load_lock)` under `RTLD_PRIVATE_ERRNO` once startup finished.
- **Risks/study notes:** Locking is for errno integrity, not output atomicity; behavior differs before/after `_dl_starting_up`.

### `sources/base-system/glibc/elf/dl-writev.h`
- **Purpose:** Inline `_dl_writev` helper for loader message output with relaxed guarantees.
- **Key symbols/config:** `_dl_writev` inline; comments define constraints (errno safety, optional error handling/atomicity).
- **Dependencies/integration:** Used by formatter path in `dl-printf.c`; may lock `dl_load_lock` under private-errno mode.
- **Risks/study notes:** Caller should not assume error reporting or strict atomic write semantics; deliberately minimal for rtld constraints.

