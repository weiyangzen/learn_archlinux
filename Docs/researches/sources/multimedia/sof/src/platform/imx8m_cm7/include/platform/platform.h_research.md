# Research: sources/multimedia/sof/src/platform/imx8m_cm7/include/platform/platform.h

Source group: `group-025980-411b889a72f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/imx8m_cm7/include/platform/platform.h`

**Purpose**
Defines i.MX8M CM7 platform-level compile-time constants used by SOF’s platform abstraction layer (clock selection, paging sizes, stream/channel limits, IPC interrupt ID). It is a lightweight configuration header, not executable logic.

**Important symbols / configuration**
- `PLATFORM_DEFAULT_CLOCK 0`  
  Indicates default clock index for the CM7 core domain (“one core, one clock” comment).
- `HOST_PAGE_SIZE 4096`  
  Host-visible page size assumption (4 KiB).
- `PLATFORM_PAGE_TABLE_SIZE 256`  
  Platform page table entry/count sizing constant.
- `PLATFORM_MAX_CHANNELS 4`  
  Upper bound for audio channels; explicitly marked as generous/tentative in TODO.
- `PLATFORM_MAX_STREAMS 5`  
  Upper bound for streams; also marked tentative and tied to channel assumption.
- `PLATFORM_IPC_INTERRUPT 97`  
  Interrupt number for IPC wakeup (MU7 side B).

**Dependencies / inclusion contract**
- Must be included through `sof/platform.h`, enforced by:
  - outer gate: `#ifdef __SOF_PLATFORM_H__ ... #else #error ...`
  - local include guard: `__PLATFORM_PLATFORM_H__`
- No direct function/type dependencies in this file; it provides macro values consumed elsewhere.

**Integration role**
- Acts as the platform specialization point for generic SOF code paths expecting platform macros.
- Values likely drive memory mapping logic, stream resource limits, and IRQ wiring for IPC on this target.

**Risks / caveats**
- TODO-marked limits (`PLATFORM_MAX_CHANNELS`, `PLATFORM_MAX_STREAMS`) may not reflect real hardware/product constraints; mismatch can cause over-allocation assumptions or rejected valid use cases.
- Hardcoded interrupt ID (`97`) is board/SoC-integration sensitive; incorrect mapping would break IPC wakeups.
- Paging constants (`HOST_PAGE_SIZE`, `PLATFORM_PAGE_TABLE_SIZE`) must stay aligned with MMU/host interface assumptions across the stack.

**Study notes**
- Verify where each macro is consumed (resource manager, IPC init, memory/page table code) to assess impact of tuning.
- Cross-check interrupt `97` against platform DTS/IRQ routing docs for MU7 side B.
- Track follow-up on TODOs; these are explicit candidates for platform bring-up refinement.

