# Research: sources/multimedia/sof/src/platform/imx93_a55/include/platform/platform.h

Source group: `group-025993-83908f27c09b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/imx93_a55/include/platform/platform.h`

### Purpose
Platform-specific SOF compile-time constants for `imx93_a55`, mainly memory/page sizing, stream/channel limits, default clock selection, and IPC interrupt mapping.

### Important Symbols / Configuration
- `PLATFORM_DEFAULT_CLOCK` = `CLK_CPU(0)`  
  - Declares CPU clock 0 as default platform clock source (macro depends on clock definitions elsewhere).
- `HOST_PAGE_SIZE` = `4096`  
  - Sets host page granularity to 4KB.
- `PLATFORM_PAGE_TABLE_SIZE` = `256`  
  - Fixed page table size constant for this platform layer.
- `PLATFORM_MAX_CHANNELS` = `4`  
- `PLATFORM_MAX_STREAMS` = `5`  
  - Marked TODO: copied from i.MX8, so likely provisional.
- `PLATFORM_IPC_INTERRUPT` = `(23 + 32)`  
  - IPC interrupt number is adjusted for SPI offset (GIC SPI base +32), with comment explaining MU A-side wakeup mix source.

### Dependencies
- Hard include-contract dependency on top-level SOF include flow:
  - Requires `__SOF_PLATFORM_H__` to be defined.
  - Emits compile error if included directly.
- Implicit dependency on clock macro/function-like define `CLK_CPU(...)`.
- Interrupt value depends on SoC TRM interrupt numbering conventions and GIC SPI offset policy.

### Integration Role
- Acts as a low-level platform configuration anchor used by SOF core/platform code through `sof/platform.h`.
- Affects IPC routing, runtime resource limits (streams/channels), and MMU/page-related assumptions that other subsystems rely on.

### Risks / Caveats
- TODO note indicates possible stale values (`MAX_CHANNELS`, `MAX_STREAMS`) from i.MX8; may not match i.MX93 hardware capabilities.
- Hardcoded interrupt math can drift if MU/GIC mappings change across SoC revisions or DTS/firmware integration.
- `PLATFORM_PAGE_TABLE_SIZE` is fixed without local rationale here; mismatch risk if memory layout assumptions evolve.

### Study Notes
- Verify `CLK_CPU(0)` definition path and whether alternate clocks are supported on i.MX93 A55.
- Cross-check `PLATFORM_IPC_INTERRUPT` against i.MX93 TRM + interrupt controller integration.
- Audit where `PLATFORM_MAX_CHANNELS/STREAMS` are consumed to estimate impact before tuning.
- Trace `HOST_PAGE_SIZE` and `PLATFORM_PAGE_TABLE_SIZE` usage in MMU/IPC buffer mapping code for capacity constraints.

