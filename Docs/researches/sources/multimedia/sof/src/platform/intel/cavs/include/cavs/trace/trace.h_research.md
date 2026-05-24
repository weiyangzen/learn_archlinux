# Research: sources/multimedia/sof/src/platform/intel/cavs/include/cavs/trace/trace.h

Source group: `group-026013-93d4e15e635e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/intel/cavs/include/cavs/trace/trace.h`

**Purpose**
- cAVS platform-specific trace hook for SOF trace points.
- Provides `platform_trace_point(uint32_t x)` implementation used by higher-level platform trace wrapper, with include-guard enforcement to prevent direct inclusion.

**Important symbols / configuration**
- `CONFIG_IPC_MAJOR_4`:
  - If enabled: `platform_trace_point()` is a no-op (empty inline function).
  - If disabled: trace point is written to SRAM software mailbox registers.
- `PLATFORM_TRACEP_SECONDARY_CORE(x)`:
  - Computes per-secondary-core trace register offset:
  - `SRAM_REG_FW_TRACEP_SECONDARY_CORE_BASE + ((x) - 1) * 0x4`
- `PLATFORM_PRIMARY_CORE_ID`, `SRAM_REG_FW_TRACEP`: select primary-core trace register.
- Include-contract macro:
  - Requires `__PLATFORM_TRACE_TRACE_H__` to be defined by outer wrapper; otherwise compilation fails with `#error`.

**Dependencies**
- `<sof/lib/cpu.h>` for `cpu_get_id()`.
- `<sof/lib/mailbox.h>` for `mailbox_sw_reg_write()`.
- `<sof/lib/memory.h>` and platform register macros/constants (`SRAM_REG_*`, core IDs).
- `<stdint.h>` for `uint32_t`.

**Integration role**
- Acts as the cAVS backend implementation for generic trace-point API.
- Bridges runtime core identity to hardware-visible trace registers, enabling host/debug tooling to observe core-local trace markers (except in IPC4 mode where behavior is intentionally disabled here).

**Risks / edge cases**
- Secondary-core offset math assumes core IDs start at 1 for non-primary cores; unexpected numbering could misaddress registers.
- Empty IPC4 implementation may surprise developers expecting trace-point side effects in all builds.
- Direct-include guard can break out-of-tree usage if include layering is bypassed.
- Mailbox register writes are side-effectful and architecture-specific; misuse can corrupt debug signaling.

**Study notes**
- Check outer `platform/trace/trace.h` to see how `__PLATFORM_TRACE_TRACE_H__` is set and how this header is selected.
- Verify where `SRAM_REG_FW_TRACEP*` and `PLATFORM_PRIMARY_CORE_ID` are defined to confirm core-ID assumptions.
- Compare IPC4 tracing path elsewhere in SOF to understand why this implementation is no-op under `CONFIG_IPC_MAJOR_4`.

