# Research: sources/multimedia/sof/src/platform/amd/vangogh/include/platform/lib/memory.h

Source group: `group-025963-93128f7001ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/vangogh/include/platform/lib/memory.h`

### Purpose
Platform memory-layout definition header for SOF on AMD VanGogh. It centralizes DSP memory regions, mailbox layout, heap sizing/counts, cache alignment, and a few platform memory helper APIs/macros used by core/platform/linker integration.

### Important Symbols and Configuration
- Cache/alignment:
  - `PLATFORM_DCACHE_ALIGN = 64`
  - `HEAP_BUF_ALIGNMENT` aliases cache-line alignment.
- Physical regions:
  - `IRAM_BASE/SIZE`, `DRAM0_BASE/SIZE`, `DRAM1_SIZE`
  - `DMA0_BASE/SIZE` via `PU_REGISTER_BASE`
  - DAI register window (`DAI_BASE/SIZE`) and FIFO offsets (`BT_*`, `HS_*`) from ACP register constants.
- ELF/linker-oriented regions:
  - `UUID_ENTRY_ELF_BASE/SIZE`
  - `LOG_ENTRY_ELF_BASE/SIZE`
  - `EXT_MANIFEST_ELF_BASE/SIZE`
- Stack:
  - `SOF_STACK_SIZE`, `SOF_STACK_END`, `SOF_STACK_BASE`
- Mailbox SRAM partitions:
  - OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE bases, sizes, offsets
  - `SOF_MAILBOX_SIZE` aggregate
- Heap model:
  - Runtime pool block counts (`HEAP_RT_COUNT*`)
  - System runtime counts (`HEAP_SYS_RT_COUNT*`)
  - Derived base/size chain:
    - `HEAP_SYSTEM_BASE/SIZE`
    - `HEAP_SYS_RUNTIME_BASE/SIZE`
    - `HEAP_RUNTIME_BASE/SIZE`
    - `HEAP_BUFFER_BASE/SIZE`, fixed `HEAP_BUFFER_BLOCK_SIZE`
- Feature toggles:
  - `PLATFORM_HEAP_SYSTEM`, `PLATFORM_HEAP_SYSTEM_RUNTIME`, `PLATFORM_HEAP_RUNTIME`, `PLATFORM_HEAP_BUFFER` set to `1`
- Vector/reset/RO sizing constants:
  - `SOF_MEM_VECT_*`, `SOF_MEM_RESET_*`, `SOF_MEM_VECBASE_LIT_SIZE`, `SOF_MEM_WIN_TEXT_SIZE`, `SOF_MEM_RO_SIZE`
- Cache translation stubs:
  - `uncache_to_cache`, `cache_to_uncache`, `is_uncached` are identity/no-op for this platform.
- API/hooks:
  - `platform_init_memmap(struct sof *sof);`
  - inline passthrough helpers: `platform_shared_get`, `platform_rfree_prepare`

### Dependencies
- Includes:
  - `<rtos/cache.h>`
  - `<platform/chip_offset_byte.h>` (provides register offsets/bases like `PU_REGISTER_BASE`, `ACP_*`)
- Build-context guards:
  - Must be included through `sof/lib/memory.h` (`__SOF_LIB_MEMORY_H__` check).
  - C-only declarations gated from assembler/linker (`!__ASSEMBLER__ && !LINKER`).

### Integration Role
- Acts as a platform contract consumed by allocator setup, mailbox/IPC handling, DMA/DAI low-level code, and linker-script address assumptions.
- The chained `*_BASE + *_SIZE` pattern makes this file a single source of truth for contiguous memory partitioning on VanGogh.

### Risks / Attention Points
- Comment notes log base “need to be updated properly”; linker mismatch risk if stale.
- Many regions are derived arithmetically; changing one constant can silently shift later regions.
- `SOF_STACK_BASE` is defined as `SOF_STACK_END + SOF_STACK_SIZE` (nonstandard naming expectation; easy to misread as lower address).
- Cache mapping macros are no-ops; portability risk if reused without platform awareness.
- Hardcoded heap counts/sizes can cause fragmentation or OOM if workload/profile changes.

### Study Notes
- Verify this header against VanGogh linker scripts and runtime map dumps first; that confirms intended ordering/overlap assumptions.
- Track where `HEAP_RT_COUNT*` and mailbox constants are consumed to understand real pressure points.
- Compare with other SOF platform `memory.h` variants to isolate VanGogh-specific choices (especially DMA/ACP offsets and heap tuning).

