# Research: sources/multimedia/sof/src/platform/lunarlake/include/platform/platform.h

Source group: `group-026020-75cfc6a79f72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/lunarlake/include/platform/platform.h`

**Purpose**
- Defines Lunar Lake platform-level constants used by SOF core code via `sof/platform.h`.
- Sets default clock source and basic platform limits (memory/page, stream/channel capacities, DMA trace local buffer size).

**Important symbols / configuration**
- `PLATFORM_DEFAULT_CLOCK` = `CLK_SSP`
  - Chooses SSP/external IP clock as default audio pipeline clock.
- `HOST_PAGE_SIZE` = `4096`
  - Base unit reused for buffer sizing.
- `PLATFORM_MAX_CHANNELS` = `8`
- `PLATFORM_MAX_STREAMS` = `16`
  - Platform capability ceilings for audio stream handling.
- `DMA_TRACE_LOCAL_SIZE` = `(HOST_PAGE_SIZE * 2)` → `8192`
  - Local DMA trace buffer size derived from page size.

**Dependencies**
- Includes `<rtos/clk.h>` for clock identifiers (notably `CLK_SSP`).
- Enforced include contract:
  - Must be included through `sof/platform.h` (`__SOF_PLATFORM_H__` must be defined).
  - Direct include triggers preprocessor error.

**Integration role**
- Platform specialization point for the Lunar Lake SOF build.
- Supplies compile-time constants consumed by pipeline, stream management, and trace subsystems.

**Risks / constraints**
- Hardcoded limits (`MAX_CHANNELS`, `MAX_STREAMS`) may become bottlenecks if HW/firmware capabilities evolve.
- `HOST_PAGE_SIZE` fixed at 4 KiB; assumptions may break if host/page model changes.
- Defaulting to `CLK_SSP` is platform policy; incorrect for some deployments if clock topology differs.

**Study notes**
- Compare with other platform `platform.h` files to see per-platform policy differences.
- Trace where each macro is consumed (stream allocation, DMA trace sizing, clock selection paths) to understand runtime impact.
- Verify whether any runtime override exists for `PLATFORM_DEFAULT_CLOCK` or if it is purely compile-time.

