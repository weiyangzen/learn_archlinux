# Research: sources/multimedia/sof/tools/test/topology/platform/generic.m4

Source group: `group-026172-6cd15953adbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/test/topology/platform/generic.m4`

### Purpose
Defines a **generic test platform baseline** for SOF topology generation: clock/DAI defaults, memory capability presets, and platform-specific scheduler MIPS hints for multiple pipeline classes (low-latency, media, tone, DAI IRQ-driven).

### Important Symbols / Configuration
- Clock/serial defaults:
  - `SSP_MCLK_RATE = 19200000`
  - `SSP1_BCLK = 1536000`
  - `SSP_BCLK = 1920000`
  - `SSP_FSYNC = 48000`
- Sample format/bit settings:
  - `SSP1_VALID_BITS_STR = s16le`
  - `SSP_BITS_WIDTH = 20`
  - `SSP1_VALID_BITS = 16`
  - `SSP_VALID_BITS = 16`
- Clock source selector:
  - `MCLK_ID = 1`
- Memory capability macros:
  - `PLATFORM_DAI_MEM_CAP`, `PLATFORM_HOST_MEM_CAP`, `PLATFORM_PASS_MEM_CAP` all include RAM/DMA/CACHE/HP.
  - `PLATFORM_COMP_MEM_CAP` includes RAM/CACHE only.
- Scheduling token data (`SOF_TKN_SCHED_MIPS`):
  - Low-latency: `50000`
  - Media: `100000`
  - Tone: `200000`
  - DAI/IRQ: `5000`

### Dependencies
- `include('memory.m4')` is required for `MEMCAPS(...)` and memory-cap symbols.
- Uses topology writer macros such as `W_VENDORTUPLES`, `W_DATA`, `LIST`, and token set `sof_sched_tokens`, which must be provided by surrounding SOF m4 infrastructure.

### Integration Role
Acts as a reusable platform include for test topologies so multiple pipeline/component templates inherit consistent baseline platform assumptions. The `W_DATA(...)` blocks expose scheduler presets for other topology fragments to reference.

### Risks / Caveats
- Hardcoded rates/bit-width assumptions may mismatch actual codec/DAI hardware in non-generic setups.
- `SSP_BITS_WIDTH=20` with valid bits `16` is intentional in some TDM/I2S cases, but easy to misread or misuse.
- MIPS token values are tuning-sensitive; over/underestimation can affect timing behavior in tests.
- Because symbols are `undefine`/`define`d globally, include order can silently override previous platform settings.

### Study Notes
- Trace where `pipe_*_schedule_plat` blobs are consumed in pipeline templates to understand runtime scheduling impact.
- Compare this file against board-specific platform `.m4` files to identify what “generic” abstracts vs what must be overridden.
- Verify whether `PLATFORM_COMP_MEM_CAP` intentionally excludes DMA for component buffers in the relevant test scenarios.

