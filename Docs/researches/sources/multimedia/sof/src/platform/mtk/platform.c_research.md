# Research: sources/multimedia/sof/src/platform/mtk/platform.c

Source group: `group-026063-96334e92f7fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/mtk/dai.c`

**Purpose**
- Bridges Zephyr Devicetree-defined MediaTek AFE MEMIF/DAI config into SOF’s legacy MTK AFE driver structures.
- Builds platform DMA/DAI registration objects and exports `mtk_afe_platform` plus `mtk_dai_init()`.

**Important symbols / configuration**
- SoC base/address constants selected by `CONFIG_SOC_*` (`MTK_AFE_BASE`, `SRAM_CPU_START`) with `#error` on unknown SoC.
- Devicetree-derived SRAM window macros: `SRAM_ADSP_START/END`, `SRAM_CPU_END`.
- Config/data structs: `afe_cfg`, `afe_bitfld`, `afe_busreg`.
- Conversion path: `cfg_convert()` + macro helpers (`REGCVT`, `COPYBIT`, `COPYFLD`) mapping DTS fields to `mtk_base_memif_data`.
- Devicetree expansion: `GENAFE`, `COND_PROP`, `DT_FOREACH_STATUS_OKAY(mediatek_afe, ...)`.
- Runtime arrays sized from DTS node count: `afes[]`, `afe_memifs[]`, `mtk_dais[]`.
- DMA registration: `mtk_dma[]`, `mtk_dma_info`; DAI registration: `mtk_dai_info`.
- Rate mapping: `mtk_afe_fs_timing()` tables vary by SoC config; `mtk_afe_fs()` wrapper.
- Optional SRAM address remap callbacks enabled only for `CONFIG_SOC_SERIES_MT818X || CONFIG_SOC_MT8195`.

**Dependencies**
- Legacy SOF MTK AFE interfaces (`dai-legacy.h`, `ipc/dai.h`, `afe-drv.h`).
- External ops/symbols: `memif_ops`, `dummy_dma_ops`, `afe_dai_driver`.
- Heavy reliance on Zephyr Devicetree properties for `mediatek_afe` nodes.

**Integration role**
- `mtk_dai_init()` is called during platform bring-up to:
  - Populate MEMIF legacy structs from DTS.
  - Attach the AFE DAI driver to each DAI slot.
  - Encode host-visible DAI↔AFE mapping in `handshake`.
  - Validate downlink-first ordering and compute `memif_dl_num`.
  - Publish `sof->dai_info` and `sof->dma_info`.

**Risks / pitfalls**
- `dai_id` is used as direct array index (`mtk_dais[di]`): bad DTS values can mis-map or overflow.
- Assumes DTS ordering constraint (all downlink entries first); runtime assert enforces it.
- Missing/optional register properties collapse to zero via conversion rules; may silently disable features.
- `mtk_afe_fs_timing()` does linear search and returns `-EINVAL` from an unsigned function (error signaling is awkward).
- SoC-specific sample-rate tables differ; unsupported rates fail at runtime.

**Study notes**
- Verify `mediatek_afe` DTS nodes for `dai_id` uniqueness/range and downlink ordering.
- Cross-check handshake packing consumers (low byte DAI, third byte AFE index) in AFE driver path.
- Confirm how callers interpret `irq_fs/afe_fs` error returns.

---

## FILE: `sources/multimedia/sof/src/platform/mtk/platform.c`

**Purpose**
- Platform glue for MTK SOF on Zephyr: IPC transport hooks, scheduler/clock/domain init, boot-ready signaling, and firmware window manifest metadata.

**Important symbols / configuration**
- Transport split:
  - Non-`CONFIG_SOC_MT8365`: mailbox devices `MBOX0/MBOX1`.
  - `CONFIG_SOC_MT8365`: IPI device + debug SRAM op registers (`SRAM_REG_OP_*`, `ADSP_IPI_OP_*`).
- IPC callbacks:
  - `ipc_platform_do_cmd()` reads via `mailbox_validate()` and dispatches `ipc_cmd()`.
  - `ipc_platform_complete_cmd()` signals response to host.
  - `ipc_platform_send_msg()` + `mtk_ipc_send()` implement outbound notification flow with `is_notification_pending` gating.
- Host buffer plumbing:
  - Fixed `hostbuf_ptable[256]` + `mtk_host_buffer` returned by `ipc_platform_get_host_buffer()`.
- Init path:
  - `platform_ipc_init()` sets DMA channel for host buffer and registers mailbox/IPI handlers.
  - `clocks_init()` provides single-frequency dummy CPU clock backend.
  - `platform_init()` sequences clocks, schedulers, DAI init, IPC init, DMA domain init, system agent init.
- Boot announce:
  - `platform_boot_complete()` sends static `sof_ipc_fw_ready` payload with build/version fields.
- Manifest metadata:
  - `mtk_man_win` in `.fw_metadata`, explicitly aligned to `EXT_MAN_ALIGN`, defines six IPC windows.

**Dependencies**
- SOF core subsystems: IPC, schedulers (EDF/LL), DMA domains, notifier/clock APIs, ext manifest structures.
- Zephyr device model/DT macros and MTK mailbox/IPI driver hooks (`mtk_adsp_mbox_*`, `mtk_adsp_ipi_*`).
- Macros from platform headers for IPC window offsets/sizes.

**Integration role**
- Central bring-up entry (`platform_init`) wires MTK platform services into generic SOF runtime.
- Provides platform-specific IPC transport semantics used by common IPC tasking.
- Exposes firmware window layout to host tooling/loader via metadata section.

**Risks / pitfalls**
- `is_notification_pending` is single-bit flow control; missed reply/interrupt can stall outbound IPC.
- MT8365 path uses raw MMIO writes/reads to mailbox debug window; correctness depends on platform memory ordering assumptions.
- `interrupt_clear_mask()` is a no-op stub: safe only while MTK DMA paths truly avoid interrupt-driven behavior.
- Clock scaling effectively unsupported (`set_cpuclk` only accepts one configured rate).
- 256-byte host “page table” is protocol-coupled and intentionally non-tunable.

**Study notes**
- Trace end-to-end IPC state transitions for both mailbox and IPI builds to validate reply-unblock behavior.
- Verify DMA host buffer usage in dummy DMA path matches the fixed page table assumption.
- Keep ext-manifest window ordering stable; comments indicate historical compatibility sensitivity.

