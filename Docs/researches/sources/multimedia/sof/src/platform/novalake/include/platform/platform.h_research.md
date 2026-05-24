# Research: sources/multimedia/sof/src/platform/novalake/include/platform/platform.h

Source group: `group-026068-55d90b1c2dea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/multimedia/sof/src/platform/novalake/include/platform/platform.h`

### Purpose
Defines Novalake platform-level constants for SOF firmware, mainly default clock source and baseline capability/size limits used by audio pipeline and tracing subsystems.

### Important symbols / configuration
- `PLATFORM_DEFAULT_CLOCK` = `CLK_SSP`
  - Selects SSP-provided clock as default audio pipeline clock (instead of CPU internal clock).
- `HOST_PAGE_SIZE` = `4096`
  - Canonical host page granularity used in buffer sizing and host-facing memory assumptions.
- `PLATFORM_MAX_CHANNELS` = `8`
  - Max supported channels per stream at platform capability layer.
- `PLATFORM_MAX_STREAMS` = `16`
  - Max concurrent streams exposed by platform capability constants.
- `DMA_TRACE_LOCAL_SIZE` = `(HOST_PAGE_SIZE * 2)` (8192 bytes)
  - Local DMA trace buffer size, tied directly to page-size macro.

### Dependencies
- Includes `<rtos/clk.h>` for clock identifiers such as `CLK_SSP`.
- Compile-time inclusion contract depends on `__SOF_PLATFORM_H__` being pre-defined; otherwise hard error:
  - Prevents direct include, enforces inclusion via `sof/platform.h`.

### Integration role
- Acts as a thin platform override/config header in SOF’s platform abstraction layer.
- Provides constants consumed by pipeline, stream capability, and DMA trace code paths during build-time configuration for Novalake target.

### Risks / caveats
- Hardcoded limits (`8` channels, `16` streams) can become stale versus hardware/driver evolution.
- `PLATFORM_DEFAULT_CLOCK` choice is platform-sensitive; wrong default can affect timing, sync, or power/perf behavior.
- `DMA_TRACE_LOCAL_SIZE` implicitly coupled to `HOST_PAGE_SIZE`; changing page size alters trace memory footprint.
- Guard pattern is strict; accidental direct inclusion causes build failure.

### Study notes
- Verify where each macro is consumed (stream allocator, IPC caps, trace subsystem) to understand runtime impact.
- Compare with other SOF platform headers to identify Novalake-specific deviations.
- Confirm whether clock selection is later overridable at runtime or fixed at compile time.

