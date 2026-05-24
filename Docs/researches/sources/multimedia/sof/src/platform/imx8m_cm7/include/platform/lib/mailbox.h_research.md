# Research: sources/multimedia/sof/src/platform/imx8m_cm7/include/platform/lib/mailbox.h

Source group: `group-025981-9da42e7c9824`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/imx8m_cm7/include/platform/lib/clk.h`

- **Purpose**: Platform clock capability declarations for i.MX8M CM7 within SOF’s platform layer.
- **Important symbols/config**:
  - `CLK_MAX_CPU_HZ = 800000000`
  - `CPU_DEFAULT_IDX = 0`
  - `NUM_CPU_FREQ = 1`
  - `NUM_CLOCKS = 1`
  - `void platform_clock_init(struct sof *sof);`
- **Dependencies**:
  - Must be included through `sof/lib/clk.h` (`__SOF_LIB_CLK_H__` gate).
  - Forward declaration of `struct sof` only; no local includes.
- **Integration role**:
  - Supplies platform-specific constants used by common clock code and init path.
  - Declares platform clock init hook called during SOF bring-up.
- **Risks**:
  - Single-frequency model (`NUM_CPU_FREQ=1`) limits DVFS/clock-scaling support.
  - Hardcoded max CPU Hz could drift from board/SoC configuration.
- **Study notes**:
  - Trace where `platform_clock_init()` is implemented and called.
  - Verify whether runtime frequency switching is intentionally unsupported on this target.

## `sources/multimedia/sof/src/platform/imx8m_cm7/include/platform/lib/dma.h`

- **Purpose**: Placeholder platform DMA header for i.MX8M CM7.
- **Important symbols/config**:
  - No DMA constants, types, or APIs defined.
  - Contains TODO comment: “remove me whenever possible”.
- **Dependencies**:
  - Must be included through `sof/lib/dma.h` (`__SOF_LIB_DMA_H__` gate).
- **Integration role**:
  - Likely exists to satisfy platform include structure/compatibility even if DMA customization is not needed here.
- **Risks**:
  - Empty platform header may hide missing platform-specific DMA requirements.
  - TODO indicates technical debt / incomplete cleanup.
- **Study notes**:
  - Check generic DMA layer to confirm this platform truly needs no overrides.
  - Search for platform DMA references that might expect symbols from this header.

## `sources/multimedia/sof/src/platform/imx8m_cm7/include/platform/lib/mailbox.h`

- **Purpose**: Defines CM7 mailbox memory map (outbox/inbox/stream) and layout constraints.
- **Important symbols/config**:
  - Outbox: `MAILBOX_DSPBOX_BASE=0x82000000`, `SIZE=0x1000`, `OFFSET=0`
  - Inbox: `MAILBOX_HOSTBOX_BASE=0x82001000`, `SIZE=0x1000`, `OFFSET=MAILBOX_DSPBOX_OFFSET + MAILBOX_DSPBOX_SIZE`
  - Stream: `MAILBOX_STREAM_BASE=0x82002000`, `SIZE=0x1000`, `OFFSET=MAILBOX_HOSTBOX_OFFSET + MAILBOX_HOSTBOX_SIZE`
  - Explicit 32-byte alignment requirement for cache maintenance safety.
- **Dependencies**:
  - Must be included via `sof/lib/mailbox.h` (`__SOF_LIB_MAILBOX_H__` gate).
  - No additional includes.
- **Integration role**:
  - Provides fixed inter-processor communication region addresses used by host/DSP mailbox and stream data paths.
- **Risks**:
  - Hardcoded physical addresses require exact agreement with firmware/linker/host side.
  - Misalignment or region-size mismatch can break cache coherency or IPC correctness.
- **Study notes**:
  - Verify these addresses against memory map/linker scripts and host driver expectations.
  - Confirm cache ops operate on 32-byte lines for all mailbox accesses.

## `sources/multimedia/sof/src/platform/imx8m_cm7/include/platform/lib/memory.h`

- **Purpose**: Platform memory/cache translation policy and key memory-domain constants for i.MX8M CM7.
- **Important symbols/config**:
  - `#include <rtos/cache.h>`
  - `PLATFORM_DCACHE_ALIGN = DCACHE_LINE_SIZE`
  - `SHARED_DATA` (empty macro marker)
  - Cache/uncache helpers are identity macros:
    - `uncache_to_cache(address)`, `cache_to_uncache(address)`, `cache_to_uncache_init(address)`
    - `is_uncached(address) = 0`
  - Address translation is identity:
    - `host_to_local(addr) (addr)`
    - `local_to_host(addr) (addr)`
  - `HEAPMEM_SIZE = 0x00010000`
  - `MU_BASE = 0x30AB0000UL` (WAKEUP domain MU1 side B)
  - `platform_shared_get(void *ptr, int bytes)` returns `ptr` unchanged.
- **Dependencies**:
  - Must be included through `sof/lib/memory.h` (`__SOF_LIB_MEMORY_H__` gate).
  - Depends on cache line size definition from RTOS cache header.
- **Integration role**:
  - Declares this platform as effectively no-translation / unified-address for host-local conversions.
  - Exposes heap sizing and messaging unit base used by broader platform/runtime code.
- **Risks**:
  - Identity mapping assumptions can fail if future memory topology introduces cached/uncached aliases or address remapping.
  - `is_uncached(address)=0` may be unsafe if uncached regions are later added.
  - Fixed `HEAPMEM_SIZE` may be insufficient for feature growth.
- **Study notes**:
  - Validate identity mapping against MPU/MMU/cache policy for this CM7 build.
  - Track actual heap pressure at runtime to confirm `0x10000` remains adequate.

