# Research: sources/multimedia/sof/src/platform/amd/renoir/include/platform/lib/memory.h

Source group: `group-025956-ce6fc4c08c82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/renoir/include/platform/lib/memory.h`

**Purpose**
- Renoir platform memory map/config header for SOF DSP: defines fixed physical regions, mailbox layout, stack/heap partitioning, cache alignment, and platform memory helper hooks.
- Enforces include discipline: only valid via `sof/lib/memory.h` (`__SOF_LIB_MEMORY_H__` gate).

**Important Symbols / Configuration**
- Core regions: `IRAM_BASE/SIZE`, `DRAM0_BASE/SIZE`, `DRAM1_SIZE`, `DMA0_BASE/SIZE`, DAI register window (`DAI_BASE`, `BT_*_FIFO_OFFST`).
- ELF/linker-oriented regions: `UUID_ENTRY_ELF_*`, `LOG_ENTRY_ELF_*`, `EXT_MANIFEST_ELF_*`.
- Mailbox chain in SRAM: `SRAM_OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE_*`, plus aggregate `SOF_MAILBOX_SIZE`.
- Heap model:
  - Runtime block counts (`HEAP_RT_COUNT*`)
  - System runtime block counts (`HEAP_SYS_RT_COUNT*`)
  - Derived contiguous bases/sizes (`HEAP_SYSTEM_*`, `HEAP_SYS_RUNTIME_*`, `HEAP_RUNTIME_*`, `HEAP_BUFFER_*`)
- Alignment/constants: `PLATFORM_DCACHE_ALIGN=64`, `HEAP_BUF_ALIGNMENT`, vector/reset text/lit sizes, default task stack `PLATFORM_TASK_DEFAULT_STACK_SIZE`.
- Cache translation macros are identity (`cache_to_uncache`, etc.), `is_uncached=0`.

**Dependencies**
- `#include <rtos/cache.h>` for cache-related platform expectations.
- `#include <platform/chip_offset_byte.h>` for ACP/PU register offsets (`PU_REGISTER_BASE`, `ACP_I2S_RX_RINGBUFADDR`, etc.).
- `CONFIG_SOF_STACK_SIZE` from build config.

**Integration Role**
- Shared contract for allocator init, linker scripts, low-level IPC/mailbox, and DMA/DAI register addressing on AMD Renoir.
- `platform_init_memmap(struct sof *sof)` declaration ties this static layout into runtime boot/init.
- Inline helpers (`platform_shared_get`, `platform_rfree_prepare`) are no-op on this platform, signaling no special shared-memory/free preparation path.

**Risks / Attention Points**
- Comment explicitly says log buffer base “need to be updated properly”; `LOG_ENTRY_ELF_SIZE`/`EXT_MANIFEST_ELF_SIZE` are large placeholders and may overlap intended memory plans if not reconciled with linker scripts.
- `DRAM1_SIZE` exists without a local `DRAM1_BASE`; base must be defined elsewhere or unused here.
- Stack/heap base arithmetic is strict and contiguous; any config/count change can silently push regions into invalid/overlapping space unless externally checked.
- Identity cache mapping macros assume no cached/uncached aliasing requirements; unsafe if platform cache policy changes.
- Register-offset math for BT FIFO (`BT_*_FIFO_OFFST`) depends on stable ACP offset definitions.

**Study Notes**
- Validate this header against Renoir linker script and memory map docs first; many values are hard-coded ABI-like boundaries.
- Recompute total heap footprint from block counts when tuning memory and confirm it fits after `SOF_STACK_BASE`.
- Treat mailbox offsets as wire protocol layout: host/DSP tooling likely depends on these exact offsets.

