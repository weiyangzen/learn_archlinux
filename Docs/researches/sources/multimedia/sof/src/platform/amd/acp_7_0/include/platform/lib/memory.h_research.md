# Research: sources/multimedia/sof/src/platform/amd/acp_7_0/include/platform/lib/memory.h

Source group: `group-025938-5c1234ac4c23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/multimedia/sof/src/platform/amd/acp_7_0/include/platform/lib/memory.h](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/platform/amd/acp_7_0/include/platform/lib/memory.h)

**Purpose**
- Platform memory map/config header for SOF on AMD ACP 7.0.
- Defines fixed physical regions (IRAM/DRAM/SRAM), mailbox layout, heap partitions, stack placement, DMA/DAI register bases, and alignment constants used by linker/runtime allocators.
- Enforces include discipline: intended to be included only via `sof/lib/memory.h` (guarded by `__SOF_LIB_MEMORY_H__`).

**Important Symbols / Configuration**
- Address map: `IRAM_BASE/SIZE`, `DRAM0/1_BASE/SIZE`, `SRAM0/1_BASE/SIZE`, `PU_REGISTER_BASE`, `PU_SCRATCH_REG_BASE`.
- DMA/DAI: `DMA0_BASE/SIZE`, `DAI_BASE`, `DAI_BASE_REM`, plus many FIFO offset macros (`SW*`, `BT*`, `HS*`) derived from `ACP_*` register symbols.
- Mailbox partitioning in SRAM: `SRAM_OUTBOX/INBOX/DEBUG/EXCEPT/STREAM/TRACE_*` and aggregate `SOF_MAILBOX_SIZE`.
- Heap sizing model:
  - Runtime block counts: `HEAP_RT_COUNT*`
  - System runtime counts: `HEAP_SYS_RT_COUNT*`
  - Region bases/sizes: `HEAP_SYSTEM_*`, `HEAP_SYS_RUNTIME_*`, `HEAP_RUNTIME_*`, `HEAP_BUFFER_*`
  - Buffer block geometry: `HEAP_BUFFER_BLOCK_SIZE`, `HEAP_BUFFER_COUNT`
- Cache/alignment knobs: `PLATFORM_DCACHE_ALIGN` (128), `HEAP_BUF_ALIGNMENT`.
- Stack: `SOF_STACK_SIZE`, `SOF_STACK_END/BASE`.
- Exported APIs/stubs: `platform_init_memmap(struct sof *)`, `platform_shared_get`, `platform_rfree_prepare`; host/local and cache conversion macros are identity on this platform.

**Dependencies**
- Direct include: `<rtos/cache.h>`.
- Heavy implicit dependency on `ACP_*` register macros (not defined here), likely from ACP register headers.
- Depends on top-level include flow that defines `__SOF_LIB_MEMORY_H__`.
- Consumed by linker scripts/runtime memory manager (comment explicitly notes linker coupling for log/manifest areas).

**Integration Role**
- Central platform contract between low-level hardware register map, SOF allocator configuration, mailbox IPC memory layout, and linker memory regions.
- Shapes runtime behavior for allocation granularity and total available pools; incorrect values propagate to core OS services (IPC, trace, module memory, DMA buffer handling).

**Risks / Review Flags**
- Hard-coded absolute addresses and arithmetic offsets are brittle across silicon/firmware revisions.
- Multiple derived offsets may hide copy/paste issues; e.g. `HS_RX_FIFO_OFFST` and `HS0_RX_FIFO_OFFST` subtract from TX symbols, worth validation against hardware spec.
- No compile-time boundary assertions here (e.g., heap regions vs `SRAM1_SIZE`), so overlap/overflow risk is deferred to linker/runtime failures.
- Identity cache conversion macros assume no cached/uncached alias handling needed; portability risk if memory attributes change.
- Large fixed heap counts can overcommit if data/stack footprint shifts.

**Study Notes**
- Trace where `ACP_*` symbols are defined and verify each FIFO offset pairing (RX vs TX).
- Cross-check this header against ACP 7.0 linker script(s) and heap allocator initialization to ensure region continuity and no overlap.
- Validate mailbox offsets against host driver expectations (IPC ABI contract).
- Confirm `SIZE_OF_MEMORY_FOR_DATA_SECTION` and heap bases match actual `.data/.bss` placement in map files.

