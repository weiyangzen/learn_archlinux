# Research: sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/phmap.h

Source group: `group-022026-a55c84f5f3f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/external/parallel_hashmap/phmap.h`

### Purpose
Core implementation of `phmap` hash containers used as a high-performance alternative to `std::unordered_*`.  
This single header defines:
- low-level SwissTable-style open-addressing engine (`raw_hash_set`, `raw_hash_map`)
- concurrent sharded wrappers (`parallel_hash_set`, `parallel_hash_map`)
- public container aliases (`flat_hash_*`, `node_hash_*`, `parallel_*`)
- policy layer for flat vs node storage and set vs map behavior

### Important symbols and configuration
- Control-byte state model:
  - `ctrl_t`, `kEmpty = -128`, `kDeleted = -2`, `kSentinel = -1`
  - `H1(hash>>7)` for probing, `H2(hash&0x7F)` for in-group match
- Probing:
  - `probe_seq<Width>` quadratic-like progression over power-of-2-minus-1 capacity mask
- Group SIMD/scalar backends:
  - `GroupSse2Impl` (`kWidth=16`) when `PHMAP_HAVE_SSE2`
  - `GroupPortableImpl` (`kWidth=8`) fallback
- Capacity/load math:
  - `NormalizeCapacity`, `CapacityToGrowth` (~7/8 load), `GrowthToLowerboundCapacity`
- Hash behavior:
  - `PHMAP_NON_DETERMINISTIC` mixes in table-address seed (`HashSeed`) for iteration randomization
  - `PHMAP_DISABLE_MIX` controls use of `phmap_mix`
- Public APIs extend STL with:
  - heterogeneous lookup (transparent `Hash`+`Eq`)
  - explicit-hash variants (`find(key, hash)`, `emplace_with_hash`, etc.)
  - lazy construction (`lazy_emplace`)
- Parallel sharding:
  - template `N` gives `1<<N` internal submaps, `N<=12`
  - submap index via `subidx(hash)`; per-submap lock wrappers (`UniqueLock`, `SharedLock`, `ReadWriteLock`)

### Dependencies
- Internal phmap headers:
  - `phmap_fwd_decl.h`, `phmap_utils.h`, `phmap_base.h`
- STL primitives:
  - allocators, type traits, tuples, atomics, iterators, algorithms
- Optional/platform features:
  - SSE2/SSSE3 intrinsics (`PHMAP_HAVE_SSE2`, `PHMAP_HAVE_SSSE3`)
  - optional `std::string_view` support (`PHMAP_HAVE_STD_STRING_VIEW`)
  - compiler-specific warning pragmas and workarounds (notably GCC signed-char/SSE compare issue)

### Integration role in this repository
Vendored third-party infrastructure under Vulkan validation layers external deps.  
Likely consumed transitively by other external layer code for fast hash maps/sets with optional concurrency.  
Because it is header-only and template-heavy, behavior/perf is compile-configuration-sensitive and ABI is mostly source-based.

### Risks and caveats
- Iterator/pointer/reference stability is weaker than many users expect; insert/rehash can invalidate aggressively.
- Correctness relies on strict control-byte invariants and power-of-two-minus-one capacities.
- Concurrency safety in `parallel_*` depends on API choice; iterator-based erase paths are documented unsafe under concurrent access.
- UB risk if user violates explicit-hash precondition (`hashval` must match key hash).
- Architecture/compiler variance:
  - SSE path vs portable path may differ in performance and edge behavior.
  - char signedness and intrinsic behavior has known compiler-specific workaround branches.
- Custom allocator pointer types are rejected in parallel containers (`static_assert`), which may surprise integrators.

### Study notes
- First-priority reading path:
  - `Group*` matching logic
  - `raw_hash_set::find_impl`, `prepare_insert`, `drop_deletes_without_resize`
  - policy classes (`FlatHash*Policy`, `NodeHash*Policy`)
- For integration audit, confirm compile-time flags set by this repo:
  - `PHMAP_HAVE_SSE2`, `PHMAP_NON_DETERMINISTIC`, `PHMAP_DISABLE_MIX`
- If debugging perf/pathology, inspect:
  - probe length via `hashtable_debug_internal::HashtableDebugAccess::GetNumProbes`
  - load-factor transitions (`growth_left`, `rehash_and_grow_if_necessary`)

