# Research: sources/multimedia/sof/src/platform/mt8195/include/platform/mt8195-afe-common.h

Source group: `group-026044-b8882d83c729`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8195/include/platform/mt8195-afe-common.h`
- **Purpose:** Defines MT8195 audio-front-end logical IDs: MEMIF lanes, IRQ indices, and DAI endpoints for compile-time indexing.
- **Important symbols/config:**
  - `MT8195_MEMIF_*`: splits MEMIF into DL (`DL2`, `DL3`) and UL (`UL4`, `UL5`) ranges, with derived counts (`*_NUM`) via enum arithmetic.
  - `MT8195_IRQ_*`: IRQ IDs `0..26` plus `31` (commented “used only for TDM”), and `MT8195_IRQ_NUM`.
  - `MT8195_AFE_IO_*`: DAI endpoints (`ETDM2_OUT`, `ETDM1_OUT`, `UL_SRC1`, `ETDM2_IN`) with `MT8195_DAI_NUM`.
- **Dependencies:** No direct includes; relies on consumers treating enum order/contiguity as ABI-like indices.
- **Integration role:** Likely shared by MT8195 AFE driver tables (MEMIF descriptors, IRQ routing, DAI registration).
- **Risks:** Enum order changes can silently break array-based mappings; IRQ set is non-contiguous (hole at 27–30); MEMIF enum subset appears narrower than register inventory in `mt8195-afe-regs.h`.
- **Study notes:** Trace all uses of `MT8195_MEMIF_NUM`, `MT8195_IRQ_NUM`, `MT8195_DAI_NUM` to confirm table sizes and hardware mapping assumptions.

### `sources/multimedia/sof/src/platform/mt8195/include/platform/mt8195-afe-regs.h`
- **Purpose:** MT8195 AFE register map header: base addresses, register offsets, and bitfield helper macros for programming audio hardware blocks.
- **Important symbols/config:**
  - Base constants: `AFE_SRAM_BASE`, `AFE_SRAM_SIZE`, `AFE_BASE_ADDR`.
  - Large offset families: IRQ/ASYS controls, MEMIF buffers/counters, ETDM IN/OUT, DMIC/ADDA, ASRC/GASRC, connection matrices (`AFE_CONN*`), secure-mask mirrors (`AFE_SECURE_MASK_CONN*`).
  - Bitfield macros for runtime programming: e.g., `PCM_INTF_CON*`, `ETDM_*`, `AFE_DPTX_CON_*`, `PWR2_TOP_CON*`, `AFE_ADDA_*`.
- **Dependencies:** Requires `BIT()`/`GENMASK()` definitions from common low-level headers; used with MMIO read/modify/write helpers elsewhere.
- **Integration role:** Core hardware contract for MT8195 audio firmware/driver code; all register programming should route through these constants/macros.
- **Risks:** Very high manual-maintenance surface (thousands of defines), typo-prone naming (`MULIT`, `VOCIE`), potential misuse of unmasked shift macros, and possible divergence between logical IDs (`afe-common`) and available register blocks.
- **Study notes:** Build a block-by-block map (MEMIF, ETDM, DMIC, ADDA, CONN, SECURE) and verify which subset is actively used in current MT8195 SOF paths.

### `sources/multimedia/sof/src/platform/mt8195/include/platform/platform.h`
- **Purpose:** MT8195 SOF platform glue header providing platform constants, IRQ choices, trace tuning values, and panic signaling behavior.
- **Important symbols/config:**
  - Platform limits/defaults: `PLATFORM_DEFAULT_CLOCK`, `LPSRAM_SIZE`, `PLATFORM_MAX_CHANNELS`, `PLATFORM_MAX_STREAMS`, `PLATFORM_DEFAULT_DELAY`.
  - IRQ bindings: `PLATFORM_IPC_INTERRUPT` (`IRQ_MASK_GROUP16`), `PLATFORM_SCHEDULE_IRQ` (`IRQ_NUM_SOFTWARE0`).
  - Trace settings: `DMA_TRACE_LOCAL_SIZE`, `DMA_FLUSH_TRACE_SIZE`, `DMA_TRACE_PERIOD`, `DMA_TRACE_RESCHEDULE_TIME`.
  - `platform_panic(uint32_t p)`: writes `p` to mailbox SW register (`SRAM_REG_FW_STATUS`) then notifies host via `trigger_irq_to_host_req()`.
- **Dependencies:** Enforced include discipline via `__SOF_PLATFORM_H__`; depends on `mailbox_sw_reg_write`, `trigger_irq_to_host_req`, and IRQ/clock macros from broader SOF platform headers.
- **Integration role:** Connects generic SOF core runtime (IPC, scheduler, panic path, idle hook) to MT8195-specific configuration.
- **Risks:** Inline TODO indicates IPC interrupt mapping may be provisional; fixed stream/channel/trace constants can become bottlenecks; panic payload is minimal (single 32-bit code).
- **Study notes:** Verify actual interrupt wiring against platform interrupt controller code and confirm trace timing values against current runtime performance constraints.

