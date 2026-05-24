# Research: sources/multimedia/sof/src/platform/amd/acp_6_3/include/platform/lib/memory.h

Source group: `group-025930-8d6f137d0c51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/amd/acp_6_3/include/platform/lib/memory.h`

**Purpose**
Defines the ACP 6.3 platform memory map and allocator layout for SOF firmware: physical regions, mailbox partitions, heap pool sizing, stack placement, and cache/alignment constants used by platform, linker, and runtime memory management code.

**Important symbols / configuration**
- **Inclusion contract**
  - Guarded by `#ifdef __SOF_LIB_MEMORY_H__`; direct inclusion is rejected (`#error`) unless included via `sof/lib/memory.h`.
- **Cache / alignment**
  - `PLATFORM_DCACHE_ALIGN = 128`, `HEAP_BUF_ALIGNMENT` tied to it.
  - Cache conversion helpers are no-ops: `uncache_to_cache`, `cache_to_uncache`, `is_uncached`.
- **Address map**
  - IRAM/DRAM/SRAM base+size macros (`IRAM_BASE/SIZE`, `DRAM0/1_*`, `SRAM0/1_*`).
  - DMA and DAI register base/size (`DMA0_BASE`, `DAI_BASE`, `DAI_BASE_REM`, offsets for BT/HS/SW FIFOs).
- **ELF/linker-reserved regions**
  - `UUID_ENTRY_ELF_*`, `LOG_ENTRY_ELF_*`, `EXT_MANIFEST_ELF_*`.
- **Stack**
  - `SOF_STACK_SIZE` and derived `SOF_STACK_END/BASE` in `DRAM1`.
- **Mailbox layout in SRAM0**
  - Fixed 0x400-byte segments for outbox, inbox, debug, exception, stream, trace; cumulative `SOF_MAILBOX_SIZE`.
- **Heaps**
  - Runtime block counts (`HEAP_RT_COUNT*`) and system-runtime block counts (`HEAP_SYS_RT_COUNT*`).
  - Derived regions: `HEAP_SYSTEM_*`, `HEAP_SYS_RUNTIME_*`, `HEAP_RUNTIME_*`, `HEAP_BUFFER_*`.
  - Feature toggles: `PLATFORM_HEAP_SYSTEM`, `..._SYSTEM_RUNTIME`, `..._RUNTIME`, `..._BUFFER` all enabled.
- **Vector/reset constants**
  - `SOF_MEM_VECT_*`, `SOF_MEM_RESET_*`, `SOF_MEM_WIN_TEXT_SIZE`, etc.
- **Platform API hooks**
  - Declares `platform_init_memmap(struct sof *sof)`.
  - Inline shared/free helpers currently pass-through.

**Dependencies**
- Includes:
  - `rtos/cache.h`
  - `platform/chip_offset_byte.h` (source of ACP register offset macros used in DAI/FIFO arithmetic).
- Relies on external `struct sof` declaration.

**Integration role**
- Core platform contract consumed by:
  - Linker scripts (explicit comment says log buffer bases are used there).
  - SOF allocator/memory subsystems via derived heap bases/sizes.
  - IPC/mailbox mechanisms via SRAM mailbox partition macros.
  - Low-level DMA/DAI drivers via register/FIFO offset macros.
- Acts as ACP 6.3-specific override layer under generic SOF memory abstractions.

**Risks / correctness concerns**
- **Potential offset typo risk**:
  - `HS_RX_FIFO_OFFST` uses `ACP_P1_HS_TX_FIFOADDR` (not RX symbol).
  - `HS0_RX_FIFO_OFFST` uses `ACP_HS_TX_FIFOADDR` (not RX symbol).
  - May be intentional if HW maps both, but worth validating against register spec.
- **Tight coupling to linker/runtime assumptions**:
  - Hard-coded region sizes/addresses can silently desync from linker scripts or silicon revisions.
- **No uncached address distinction**:
  - Cache helpers are identity/no-op; if ACP variant later requires uncached windows, this file becomes a hidden integration hotspot.
- **Heap arithmetic fragility**:
  - Many derived sizes are macro sums; small count changes can shift all downstream bases.

**Study notes**
- Cross-check this file against:
  - ACP 6.3 memory map documentation.
  - Platform linker script sections (especially log/manifest and heap boundaries).
  - Any allocator init code that assumes pool ordering.
- Verify FIFO offset macros by tracing where `*_RX_FIFO_OFFST` is consumed in DAI/DMA path.
- Confirm whether `SIZE_OF_MEMORY_FOR_DATA_SECTION` and `HEAP_SYSTEM_BASE` match actual `.data/.bss` placement for this platform build.

