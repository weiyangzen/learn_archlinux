# Research: sources/multimedia/sof/src/platform/imx95/include/platform/platform.h

Source group: `group-025999-1d3bd52e702e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/imx95/include/platform/platform.h`

**Purpose**
- Platform-specific SOF configuration header for `imx95`.
- Defines baseline constants (clock, paging, stream/channel caps, IPC interrupt) used by platform-agnostic SOF code via platform abstraction.

**Important symbols / configuration**
- `PLATFORM_DEFAULT_CLOCK 0`: selects default core clock index/value (comment indicates M7 core clock, one core/one clock).
- `HOST_PAGE_SIZE 4096`: host-visible page size assumption.
- `PLATFORM_PAGE_TABLE_SIZE 256`: page table entry/count sizing constant.
- `PLATFORM_MAX_CHANNELS 4`: platform channel cap (comment notes this is intentionally generous/TODO).
- `PLATFORM_MAX_STREAMS 5`: stream cap (also marked TODO/possibly adjustable).
- `PLATFORM_IPC_INTERRUPT 207`: MU7 side-B wakeup/IPC interrupt line ID.

**Dependencies / inclusion contract**
- Must only be included through `sof/platform.h`.
- Enforced by guard pattern:
  - Requires `__SOF_PLATFORM_H__` to be defined.
  - Emits preprocessor `#error` if included directly/outside expected path.

**Integration role**
- Supplies compile-time platform constants consumed across IPC, scheduling/resource limits, and memory/page-table handling for the `imx95` SOF build target.
- Acts as a low-level contract between generic SOF subsystems and i.MX95 hardware assumptions.

**Risks / caveats**
- `PLATFORM_MAX_CHANNELS` and `PLATFORM_MAX_STREAMS` are explicitly marked TODO and potentially inaccurate; mis-sizing can cause wasted resources or functional limits.
- Hardcoded interrupt (`207`) is fragile if SoC interrupt mapping changes across revisions/DT configurations.
- Fixed `HOST_PAGE_SIZE`/page-table size assumptions may mismatch non-default memory setups.

**Study notes**
- Verify where these macros are consumed (IPC init, DMA/stream manager, memory map code) to assess impact of changing TODO values.
- Cross-check interrupt ID and clock assumptions against current i.MX95 reference manual/device-tree platform data.
- Inclusion-guard pattern is intentional policy, not a typical standalone header guard usage.

