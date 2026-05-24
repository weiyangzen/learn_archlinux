# Research: sources/multimedia/sof/src/drivers/mediatek/afe/CMakeLists.txt

Source group: `group-025843-1cfde15bf6b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/drivers/mediatek/afe/CMakeLists.txt`
- **Purpose**: Build entry for MediaTek AFE driver subtree in SOF.
- **Important configuration**:
  - Always compiles common AFE sources via `add_local_sources(sof afe-memif.c afe-dai.c afe-drv.c)`.
  - Conditionally includes SoC-specific subdirs with `CONFIG_MT8186`, `CONFIG_MT8188`, `CONFIG_MT8195`, `CONFIG_MT8196`, `CONFIG_MT8365`.
- **Dependencies**: Kconfig symbols for supported MediaTek SoCs; per-SoC directories must provide platform glue/data.
- **Integration role**: Selects common core + platform specialization at build time.
- **Risks**:
  - Missing/incorrect `CONFIG_MT*` selection can compile core without required platform backend.
  - Additions for new SoCs require both Kconfig and subdirectory wiring.
- **Study notes**:
  - Start platform bring-up by checking this file and matching SoC subdir CMake/Kconfig coverage.

### `sources/multimedia/sof/src/drivers/mediatek/afe/afe-dai.c`
- **Purpose**: Registers SOF DAI driver for MediaTek AFE and bridges IPC DAI config to AFE core state.
- **Important symbols**:
  - `afe_dai_driver` (`type = SOF_DAI_MEDIATEK_AFE`, `dma_dev = SOF_DMA_DEV_AFE_MEMIF`).
  - `afe_dai_drv_set_config()` forwards channel/rate/format to `afe_dai_set_config()`.
  - `afe_dai_drv_get_hw_params()` returns stored config via `afe_dai_get_config()`.
  - `afe_dai_drv_probe()` attaches global AFE context from `afe_get()`.
  - `afe_dai_drv_get_handshake()` exposes `plat_data.fifo[0].handshake`.
- **Dependencies**:
  - AFE core API from `afe-drv` (`afe_get`, `afe_dai_set_config`, `afe_dai_get_config`).
  - SOF DAI framework structs and IPC config types.
- **Integration role**: Control-plane layer between topology/IPC DAI configuration and lower-level MEMIF/DMA configuration logic.
- **Risks**:
  - `trigger`/`get_fifo` are effectively stubs (`0`), so runtime behavior depends on other layers.
  - Assumes `spec_config` is `sof_ipc_dai_config` with `afe` fields populated.
- **Study notes**:
  - DAI here mainly stores/retrieves params; actual HW programming happens later in MEMIF path.

### `sources/multimedia/sof/src/drivers/mediatek/afe/afe-drv.c`
- **Purpose**: Core MediaTek AFE abstraction: register access helpers, MEMIF/DAI/IRQ configuration, and lifecycle (`afe_probe/remove`).
- **Important symbols/configuration**:
  - Global singleton `static struct mtk_base_afe mtk_afe`.
  - Register helpers: `afe_reg_read/write/update_bits`.
  - MEMIF config path: `afe_memif_set_channel/rate/format/params/addr/enable`.
  - DAI state API: `afe_dai_set_config`, `afe_dai_get_config`.
  - IRQ config API: `afe_irq_config` (status/clear/enable/disable currently mostly stubs).
  - Platform binding in `afe_probe()` from `mtk_afe_platform` (base addr, fs callbacks, memif/dai/irq tables, addr translators).
- **Dependencies**:
  - Platform-provided `mtk_afe_platform` data/callbacks (from SoC-specific code).
  - SOF memory alloc/free (`rzalloc`, `rfree`) and IO helpers.
- **Integration role**:
  - Hardware-facing backend used by both DAI (`afe-dai.c`) and DMA MEMIF driver (`afe-memif.c`).
  - Central place where platform descriptors become runtime objects (`afe->memif`, `afe->dais`, `afe->irqs`).
- **Risks**:
  - Several TODO/stub areas (IRQ status/clear/enable/disable, DAI lookup/status model).
  - Uses singleton with reference count; misuse across probe/remove callers can cause lifecycle bugs.
  - 32-bit DSP-address assumptions in `afe_memif_set_addr` may limit high-address use.
- **Study notes**:
  - Validate SoC-specific `afe_fs`/`irq_fs` correctness first; most runtime failures surface there.
  - Inspect `memif_data`/`irq_data` register maps per SoC to understand behavior differences.

### `sources/multimedia/sof/src/drivers/mediatek/afe/afe-memif.c`
- **Purpose**: Implements DMA engine ops for AFE MEMIF channels (channel management, configure/start/stop, IRQ control, status/data accounting).
- **Important symbols/configuration**:
  - Private state `struct afe_memif_dma` (memif/dai/irq IDs, dma base/size, rptr/wptr, period, format/rate/channels).
  - Exported ops table `memif_ops` for SOF DMA framework.
  - `memif_set_config()`:
    - Validates direction vs MEMIF type.
    - Extracts `dai_id`/`irq_id` from handshake macros (`AFE_HS_GET_DAI/IRQ`).
    - Requires cyclic, non-scatter SG config.
    - Pulls DAI config from `afe_dai_get_config()`, overrides format from `src_width`, programs MEMIF params/address.
  - `memif_interrupt()` maps DMA IRQ commands to AFE IRQ APIs and computes IRQ period from bytes/sample.
  - `memif_get_data_size()` computes avail/free from HW pointer + software pointers.
- **Dependencies**:
  - AFE core APIs from `afe-drv`.
  - DAI config pre-populated via `afe-dai` path.
  - SOF DMA/notifier framework and component state machine.
- **Integration role**:
  - Data-plane bridge between SOF DMA abstraction and MediaTek AFE MEMIF hardware.
  - Consumes DAI control config and enforces it on MEMIF before transfer.
- **Risks**:
  - Pause/release semantics look incomplete (`release` disables MEMIF while moving to ACTIVE).
  - IRQ backend functions in `afe-drv` are stubs, so interrupt behavior may be partial.
  - Assumes `memif_id == dma channel index`; may break if UL/DL mapping diverges.
  - Pointer/accounting relies on valid HW pointer reads; returns errors when pointer is zero.
- **Study notes**:
  - Trace full startup sequence: DAI `set_config` -> DMA `set_config` -> `afe_memif_set_*` -> `start`.
  - Review handshake encoding macros and platform memif/dai/irq tables together to confirm ID mapping.

