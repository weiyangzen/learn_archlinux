# Research: sources/multimedia/sof/src/platform/mt8188/include/platform/mt8188-afe-common.h

Source group: `group-026037-a8b38ac958d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8188/include/platform/mt8188-afe-common.h`

- **Purpose**
  - Defines compact platform enums for MT8188 AFE logical resources: memory interfaces (DL/UL), IRQ IDs, and DAI endpoint IDs.
  - Acts as a shared index contract so driver code can use stable symbolic IDs instead of raw numbers.

- **Important symbols/configuration**
  - `MT8188_MEMIF_*`: partitions memifs into playback (`DL2`, `DL3`) and capture (`UL4`, `UL5`) with derived counts (`*_NUM`).
  - `MT8188_IRQ_*`: enumerates active IRQ lines used by AFE logic (`1,2,3,8..28`) and `MT8188_IRQ_NUM`.
  - `MT8188_AFE_IO_*`: small DAI map (`ETDM2_OUT`, `ETDM1_OUT`, `ADDA`, `ETDM2_IN`) and `MT8188_DAI_NUM`.

- **Dependencies**
  - Header-only; no includes.
  - Consumed by platform/audio driver code that maps enum indices to register blocks and runtime objects.

- **Integration role**
  - Provides the “index layer” that likely ties memif/irq/dai arrays to register definitions from `mt8188-afe-reg.h`.

- **Risks**
  - Enum order is ABI-like for internal tables; inserting/reordering entries can silently break mappings.
  - `*_NUM` values are range-derived; changing boundary markers can alter sizes unexpectedly.

- **Study notes**
  - Treat this file as canonical index ordering for MT8188 AFE abstractions.
  - When debugging mismatched routing/IRQ behavior, verify table indexing against these enum ranges first.

---

## `sources/multimedia/sof/src/platform/mt8188/include/platform/mt8188-afe-reg.h`

- **Purpose**
  - Massive SoC register map for MT8188 AFE: base address and offsets for control, IRQ, memif, connection matrix, ETDM, ADDA/DMIC, SPDIF, GASRC/ASRC, and security-mask blocks.

- **Important symbols/configuration**
  - `AFE_BASE_ADDR 0x10B10000`: root MMIO base.
  - Key functional families:
    - Top/IRQ control: `AUDIO_TOP_CON*`, `ASYS_IRQ*`, `AFE_IRQ*`.
    - Memif ring buffers: `AFE_DL*/UL*_{BASE,CUR,END,CON0}`, counters/monitors.
    - Routing fabric: very large `AFE_CONN*` series (+ `_1.._6`, `RS`, `DI`, `16BIT`, `24BIT` variants).
    - Security gating: extensive `AFE_SECURE_MASK_*` mirrors.
    - Digital interfaces/process blocks: `ETDM_*`, `ADDA_*`, `DMIC*`, `SPDIF*`, `GASRC*`, `ASRC*`.

- **Dependencies**
  - Header-only constants; depends on consumers doing MMIO read/write with these offsets.
  - Paired with logical IDs/enums in `mt8188-afe-common.h`.

- **Integration role**
  - Hardware definition backbone for MT8188 audio platform code.
  - Enables low-level init, routing, DMA/memif setup, interrupt handling, and secure/non-secure path control.

- **Risks**
  - High typo/copy risk due to volume; one wrong offset causes hard-to-find hardware bugs.
  - No grouping/type-safety/macros for computed ranges; maintainability is difficult.
  - Duplicate-pattern regions (`CONN` and `SECURE_MASK_CONN`) can drift if manually edited.
  - Register names imply hardware generation specificity; reuse across SoCs is unsafe.

- **Study notes**
  - Read by block, not linearly: IRQ, memif, routing matrix, interface blocks, security.
  - Cross-check any used offset against datasheet/TRM and runtime dumps.
  - Consider generating repetitive register families from templates in future to reduce manual error.

---

## `sources/multimedia/sof/src/platform/mt8188/include/platform/platform.h`

- **Purpose**
  - MT8188 SOF platform contract header: platform constants (clock/IRQ/page/trace), panic path, and platform-specific function declarations.

- **Important symbols/configuration**
  - Include guard pattern enforces inclusion only through `sof/platform.h` (`__SOF_PLATFORM_H__` check).
  - Runtime/platform constants:
    - `PLATFORM_DEFAULT_CLOCK`, `LPSRAM_SIZE`
    - IPC/scheduler IRQ selection: `PLATFORM_IPC_INTERRUPT`, `PLATFORM_SCHEDULE_IRQ`
    - memory/stream caps: `HOST_PAGE_SIZE`, `PLATFORM_PAGE_TABLE_SIZE`, `PLATFORM_MAX_CHANNELS`, `PLATFORM_MAX_STREAMS`
    - trace behavior: `DMA_TRACE_*`, `DMA_FLUSH_TRACE_SIZE`
    - `PLATFORM_DEFAULT_DELAY`, `SRAM_REG_FW_STATUS`
  - `platform_panic(uint32_t p)`:
    - writes panic code via `mailbox_sw_reg_write`
    - signals host via `trigger_irq_to_host_req()`
  - Declares `platform_wait_for_interrupt(int level)` and module init range symbols.

- **Dependencies**
  - Includes `sof/lib/mailbox.h`, `stddef.h`, `stdint.h`.
  - Depends on IRQ/clock macros (`CLK_CPU`, `MTK_DSP_IRQ_*`) and host-trigger function being defined elsewhere.

- **Integration role**
  - Central compile-time configuration point for MT8188 platform behavior in SOF core (IPC, scheduling, tracing, panic reporting).

- **Risks**
  - Hardcoded limits (`MAX_CHANNELS`, `MAX_STREAMS`, page table size) can become stale relative to hardware/firmware features.
  - Panic path assumes mailbox + host IRQ are functional even in failure states.
  - Direct macro constants make per-variant tuning harder without conditionalization.

- **Study notes**
  - Verify that IRQ macro values match MT8188 interrupt wiring in platform interrupt controller code.
  - Panic observability depends on AP-side reading `SRAM_REG_FW_STATUS`; check end-to-end tooling when diagnosing crashes.


