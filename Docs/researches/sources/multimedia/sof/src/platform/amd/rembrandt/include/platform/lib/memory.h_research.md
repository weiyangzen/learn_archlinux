# Research: sources/multimedia/sof/src/platform/amd/rembrandt/include/platform/lib/memory.h

Source group: `group-025950-61ed90694853`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/rembrandt/include/platform/lib/memory.h`

### Purpose
Platform-specific memory map/config header for SOF on AMD Rembrandt. It defines DSP-visible memory regions, mailbox layout, heap partitioning, cache alignment behavior, and a few platform memory helper APIs/macros used by core SOF memory/linker/runtime code.

### Important Symbols / Configuration
- Include gating:
  - Only valid when included via `sof/lib/memory.h` (`#ifdef __SOF_LIB_MEMORY_H__`), otherwise emits hard error.
- Cache/alignment:
  - `PLATFORM_DCACHE_ALIGN = 128`
  - `HEAP_BUF_ALIGNMENT` tied to cache line size.
- Physical memory regions:
  - `IRAM_BASE/SIZE`, `DRAM0/1_BASE/SIZE`, `SRAM0/1_BASE/SIZE`
  - `DMA0_BASE/SIZE`, `DAI_BASE`, `DAI_BASE_REM`, FIFO offsets for BT/HS paths.
- ELF/linker carveouts:
  - `UUID_ENTRY_ELF_*`, `LOG_ENTRY_ELF_*`, `EXT_MANIFEST_ELF_*`
- Stack:
  - `SOF_STACK_SIZE`, `SOF_STACK_END/BASE`
- Mailbox windows in SRAM:
  - OUTBOX, INBOX, DEBUG, EXCEPT, STREAM, TRACE base/size/offset chain
  - `SOF_MAILBOX_SIZE` as sum of all mailbox segments.
- Heap model:
  - Runtime block counts (`HEAP_RT_COUNT*`)
  - System runtime counts (`HEAP_SYS_RT_COUNT*`)
  - Derived heap regions:
    - `HEAP_SYSTEM_*`
    - `HEAP_SYS_RUNTIME_*`
    - `HEAP_RUNTIME_*`
    - `HEAP_BUFFER_*`, with block count via division.
  - Heap presence flags: `PLATFORM_HEAP_SYSTEM`, `..._RUNTIME`, `..._BUFFER`
- Address translation/cache conversion:
  - `host_to_local`, `local_to_host`, `uncache_to_cache`, `cache_to_uncache` are identity
  - `is_uncached` always `0`
- Task/runtime defaults:
  - `PLATFORM_TASK_DEFAULT_STACK_SIZE = 3072`
- C-only declarations:
  - `platform_init_memmap(struct sof *sof)`
  - trivial inline shared/free helpers returning input pointer unchanged.

### Dependencies
- `#include <rtos/cache.h>`
- `#include <platform/chip_offset_byte.h>` (defines `PU_REGISTER_BASE`, `ACP_*` register offsets used in DAI/FIFO math).
- `struct sof` forward declaration for `platform_init_memmap`.

### Integration Role
- Central platform constants consumed by:
  - linker scripts and section placement
  - heap allocator initialization
  - mailbox/IPC memory layout
  - DMA/DAI register-address calculations
  - generic SOF memory abstraction layer (via guarded include path).

### Risks / Attention Points
- Hard-coded addresses/sizes require strict sync with linker scripts, firmware image layout, and HW memory map.
- Identity cache/uncache macros assume no separate uncached aliasing; portability risk if MMU/cache model changes.
- FIFO offset definitions must match hardware docs; notable detail: `HS_RX_FIFO_OFFST` is computed from `ACP_P1_HS_TX_FIFOADDR` (same expression as TX), which is potentially suspicious and worth verification.
- Heap sizes are arithmetic from counts; overflow/overlap checks rely on external validation, not enforced here.

### Study Notes
- Trace all `*_BASE/*_SIZE` consumers in linker scripts and platform init code to confirm no region overlap.
- Verify mailbox layout against host driver expectations.
- Confirm Rembrandt ACP register constants in `chip_offset_byte.h`, especially HS TX/RX offset correctness.
- Cross-check derived heap totals against `SRAM1_SIZE` budget and runtime allocation pressure patterns.

