# Research: sources/multimedia/sof/src/platform/ace30/include/platform/platform.h

Source group: `group-025920-4acf551dc569`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/ace30/include/platform/platform.h`

### Purpose
Defines ACE30 platform-wide baseline constants used by SOF core/platform code: default pipeline clock source, host page size, stream/channel limits, and DMA trace local buffer sizing. It is a guarded platform specialization header, intended to be included only through `sof/platform.h`.

### Important symbols / configuration
- `PLATFORM_DEFAULT_CLOCK` = `CLK_SSP`
  - Selects SSP-provided external clock as default for audio pipeline timing rather than internal CPU clock.
- `HOST_PAGE_SIZE` = `4096`
  - Canonical host-side page unit used by buffer/memory assumptions.
- `PLATFORM_MAX_CHANNELS` = `8`
  - Upper bound for platform stream channel count.
- `PLATFORM_MAX_STREAMS` = `16`
  - Upper bound for simultaneous stream count.
- `DMA_TRACE_LOCAL_SIZE` = `(HOST_PAGE_SIZE * 2)` (8192 bytes)
  - Local DMA tracing buffer capacity derived from page size.

### Dependencies
- Includes `<rtos/clk.h>` for clock identifiers (`CLK_SSP`).
- Compile-time include discipline depends on `__SOF_PLATFORM_H__` being set by the top-level include path (`sof/platform.h`).

### Integration role
- Acts as a low-level platform contract consumed by common SOF components that need per-platform limits and defaults.
- Ensures ACE30-specific values are centralized and consistent across pipeline, stream management, and DMA trace code paths.

### Risks / gotchas
- Direct inclusion triggers hard error (`#error ...`), so include path misuse breaks builds.
- Hardcoded limits (`8` channels, `16` streams) can become mismatched with real HW/runtime capabilities if platform evolves.
- `HOST_PAGE_SIZE` and derived `DMA_TRACE_LOCAL_SIZE` couple tracing behavior to a fixed page assumption; changing page size impacts trace buffering implicitly.
- Defaulting to `CLK_SSP` assumes external clock suitability; incorrect for unsupported clocking scenarios could affect audio timing.

### Study notes
- Verify where `PLATFORM_DEFAULT_CLOCK` is consumed in pipeline setup and whether runtime override exists.
- Cross-check `PLATFORM_MAX_*` against ACE30 DSP/IPC resource limits in other platform headers or topology/runtime config.
- Track all uses of `DMA_TRACE_LOCAL_SIZE` to understand overflow handling and trace loss behavior under load.

