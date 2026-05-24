# Research: sources/multimedia/sof/src/platform/mtk/include/platform/platform.h

Source group: `group-026064-60f177445da3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/mtk/include/platform/platform.h`

### Purpose
Minimal MediaTek platform-definition header for SOF, supplying core compile-time platform constants used by generic framework code.

### Important symbols / configuration
- `PLATFORM_MAX_CHANNELS 4`
  - Caps supported audio channel count at 4 for this platform layer.
- `PLATFORM_MAX_STREAMS 5`
  - Limits simultaneous streams to 5.
- `HOST_PAGE_SIZE 4096`
  - Declares host-visible page granularity (4 KiB), likely used in buffer/IPC memory assumptions.
- `PLATFORM_DEFAULT_CLOCK CLK_CPU(0)`
  - Sets default clock domain/source to CPU clock index 0 via clock macro from platform clock header.

### Dependencies
- Includes `<platform/lib/clk.h>` for `CLK_CPU()` and clock ID/type definitions.
- No local structs/functions; purely macro contract consumed by other SOF components.

### Integration role
- Acts as a platform override point in the SOF platform abstraction layer.
- Generic code can read these macros without MediaTek-specific logic scattered across modules.
- `PLATFORM_DEFAULT_CLOCK` links platform policy to clock-control subsystem.

### Risks / constraints
- Hardcoded limits (`MAX_CHANNELS`, `MAX_STREAMS`) can silently constrain higher-level pipeline/topology configs if mismatched with hardware capability.
- `HOST_PAGE_SIZE` mismatch with actual host/transport assumptions could cause alignment or memory mapping issues.
- `CLK_CPU(0)` assumes clock index `0` is valid and appropriate as default; fragile if clock topology evolves.

### Study notes
- Next file to inspect for validation: implementation/use sites of these macros (search for `PLATFORM_MAX_CHANNELS`, `PLATFORM_MAX_STREAMS`, and `PLATFORM_DEFAULT_CLOCK`).
- Confirm whether limits are policy choices or hardware limits; check corresponding MediaTek DSP/AFE docs and clock tree definitions in `platform/lib/clk.h` and related source.

