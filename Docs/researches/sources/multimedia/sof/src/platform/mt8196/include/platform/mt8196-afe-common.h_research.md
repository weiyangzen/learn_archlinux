# Research: sources/multimedia/sof/src/platform/mt8196/include/platform/mt8196-afe-common.h

Source group: `group-026051-2979d5b717b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/mt8196-afe-common.h`
- **Purpose**: Defines MT8196 AFE logical IDs used by driver code: MEMIF endpoints, IRQ indices, and DAI IDs.
- **Important symbols/config**
  - `MT8196_MEMIF_*`: splits memory interfaces into DL/UL ranges and derives `*_NUM` counts from range math.
  - `MT8196_IRQ_*`: software IRQ IDs expected to map to `AFE_IRQ_MCU_STATUS` bit positions; includes sparse entry `MT8196_IRQ_31` (TDM-only).
  - `MT8196_DAI_*`: small platform DAI set (I2S out/in + AP DMIC variants).
- **Dependencies**
  - Consumers must align these enums with register definitions in `mt8196-afe-reg.h` and IRQ hardware status layout.
- **Integration role**
  - Acts as shared ID contract between MT8196 platform/audio components (routing, IRQ setup, DAI registration).
- **Risks**
  - Enum order/value drift can silently break IRQ or MEMIF mapping.
  - Sparse IRQ list (`0..26`, then `31`) can cause iteration bugs if code assumes contiguous IDs.
- **Study notes**
  - Count macros are derived, so adding/removing entries requires preserving start/end boundaries carefully.

### `sources/multimedia/sof/src/platform/mt8196/include/platform/mt8196-afe-reg.h`
- **Purpose**: Central MT8196 AFE register map and bitfield metadata (offsets, shifts, masks), rooted at `AFE_BASE_ADDR`.
- **Important symbols/config**
  - `AFE_BASE_ADDR 0x1A110000`, `AFE_MAX_REGISTER`.
  - Per-register bitfield macros for key MEMIF controls (`DL1_*`, `DL_24CH_*`, `VUL0/1/2_*`, etc.).
  - Very large MMIO offset catalog: IRQ blocks, ETDM in/out blocks, connection matrix (`AFE_CONNxxx_*`), MEMIF windows, secure/SE controls, ASRC/GASRC blocks.
  - IRQ helpers: `AFE_IRQ_STATUS_BITS`, `AFE_IRQ_CNT_SHIFT`, `AFE_IRQ_CNT_MASK`.
- **Dependencies**
  - Requires low-level MMIO read/write/update helpers in platform driver code.
  - Closely coupled with logical IDs in `mt8196-afe-common.h` and SoC HW spec.
- **Integration role**
  - Single source of truth for register programming across MT8196 AFE init, stream setup, routing, interrupt handling, and diagnostics.
- **Risks**
  - Manual macro tables are error-prone (typos, duplicated patterns, wrong offsets/masks).
  - Bitfield misuse (wrong `_SFT`/`_MASK`) can produce subtle audio failures.
  - Hardware revision drift is high risk without automated validation against vendor register spec.
- **Study notes**
  - Structure is block-oriented; easiest way to navigate is by subsystem cluster: IRQ (`0x100`+), ETDM (`0x1300`+ / `0x1480`+), MEMIF (`0x4400`+), secure (`0x5620`+), ASRC (`0x7800`+).

### `sources/multimedia/sof/src/platform/mt8196/include/platform/platform.h`
- **Purpose**: MT8196 platform-level SOF configuration and platform hooks exposed to common SOF code.
- **Important symbols/config**
  - Build guard requires inclusion through `sof/platform.h`.
  - Core platform constants: `PLATFORM_DEFAULT_CLOCK`, `LPSRAM_SIZE`, `HOST_PAGE_SIZE`, `PLATFORM_PAGE_TABLE_SIZE`.
  - IRQ bindings: `PLATFORM_IPC_INTERRUPT`, `PLATFORM_SCHEDULE_IRQ`.
  - Stream limits: `PLATFORM_MAX_CHANNELS`, `PLATFORM_MAX_STREAMS`.
  - Trace parameters: `DMA_TRACE_*`, panic flush size, reschedule timing.
  - `platform_panic(uint32_t)`: writes panic code to mailbox SW reg (`SRAM_REG_FW_STATUS`) then triggers host IRQ.
- **Dependencies**
  - Includes `sof/lib/mailbox.h`; needs `MTK_DSP_IRQ_*`, `CLK_CPU()`, `mailbox_sw_reg_write()`, `trigger_irq_to_host_req()`.
  - Declares external linker symbols `_module_init_start/_end`.
- **Integration role**
  - Bridges generic SOF runtime with MT8196-specific memory/IRQ/trace behavior and panic signaling.
- **Risks**
  - Hardcoded limits (`MAX_CHANNELS`, `MAX_STREAMS`, SRAM/trace timings) may become stale relative to actual HW/firmware capability.
  - `PLATFORM_IPC_INTERRUPT_NAME` and schedule name are `NULL`, so tooling relying on names must handle that.
- **Study notes**
  - `platform_wait_for_interrupt(int level)` is key for idle/power behavior, but implementation is elsewhere; review it when analyzing latency/power issues.

