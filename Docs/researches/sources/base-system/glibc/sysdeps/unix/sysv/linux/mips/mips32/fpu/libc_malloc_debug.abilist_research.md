# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/fpu/libc_malloc_debug.abilist

Source group: `group-003118-251da969c5e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/fpu/libc.abilist`

- **Purpose**: Architecture-specific ABI contract for `libc.so` on Linux MIPS32 with FPU. It enumerates exported symbols, their symbol versions, and symbol kinds/sizes used for ABI checks.
- **Important symbols/configuration**:
  - Format is `VERSION SYMBOL TYPE [SIZE]`, where `F` = function, `D` = data object (with byte size like `0x4`, `0xa0`).
  - Contains legacy through modern version nodes (`GLIBC_2.0` up to `GLIBC_2.43`, plus `GCC_3.0` unwind/frame symbols).
  - Shows major ABI eras:
    - Early baseline exports (`stdio`, `malloc`, `pthread`, RPC, NSS, resolver, syscalls).
    - `_chk` fortified APIs (`GLIBC_2.3.4+`, `2.4+`).
    - time64 transition symbols (`GLIBC_2.34`, many `__*64` entries).
    - libpthread/libdl/libanl-style symbol consolidation into libc (`GLIBC_2.34` block).
    - recent additions (`GLIBC_2.42`, `2.43`, C23-related and newer memory/syscall helpers).
- **Dependencies**:
  - Generated/validated against glibc symbol-version scripts and built ELF exports.
  - Coupled to MIPS32 FPU ABI details (data object sizes and symbol availability are arch/ABI-specific).
  - Consumed by glibc ABI test/update tooling to detect export drift.
- **Integration role**:
  - Acts as the expected exported-symbol snapshot for this target variant in repository-wide ABI regression checks.
  - Any libc symbol/version change on this target must update this file (or fail ABI validation).
- **Risks**:
  - Silent ABI break if symbol removed, version tag changed, or data symbol size/type changes.
  - Cross-arch backports can accidentally desync this target’s abilist.
  - High churn zones (`GLIBC_2.34+`, time64 and pthread/dl merges) are regression-prone.
- **Study notes**:
  - Treat as declarative ABI metadata, not implementation.
  - For investigation, group diffs by version node (especially `2.34+`) to isolate semantic migrations.
  - Correlate suspicious entries with map/version scripts and target-specific sysdeps for root cause.

---

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/fpu/libc_malloc_debug.abilist`

- **Purpose**: ABI contract for malloc-debug related exported interface on the same target; much narrower than full `libc.abilist`.
- **Important symbols/configuration**:
  - Core allocator API exports: `malloc`, `free`, `realloc`, `calloc`, `memalign`, `valloc`, `pvalloc`, `mallopt`, `malloc_stats`, etc.
  - Debug/introspection hooks and tools: `__malloc_hook`, `__free_hook`, `__realloc_hook`, `__memalign_hook`, `mcheck`, `mtrace`, `muntrace`, `mprobe`, state save/restore functions.
  - Version growth points include `malloc_info` (`GLIBC_2.10`), `aligned_alloc` (`2.16`), `mallinfo2` (`2.33`), sized-free APIs (`2.43`).
- **Dependencies**:
  - Tied to glibc allocator/debug compatibility surface and symbol versioning.
  - Reuses same ABI-check mechanism as other `.abilist` files.
- **Integration role**:
  - Guards allocator-debug ABI stability separately from the massive general libc export set.
  - Useful for catching compatibility regressions specific to malloc debugging/profiling workflows.
- **Risks**:
  - Hook-related symbols are compatibility-sensitive and historically fragile; removal/retagging can break tooling.
  - `mallinfo`/`mallinfo2` coexistence can cause compatibility confusion if one is changed without preserving versioned exports.
- **Study notes**:
  - Compare with main `libc.abilist` to understand which allocator symbols are duplicated there versus isolated here.
  - Focus review on symbol-version continuity rather than function behavior (behavior is outside this file’s scope).

