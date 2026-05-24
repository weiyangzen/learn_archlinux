# Research: sources/multimedia/sof/src/include/sof/drivers/interrupt-map.h

Source group: `group-025894-17c33293766e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/sof/drivers/acp_dai_dma.h`
- **Purpose:** AMD ACP DAI/DMA interface header: init hook, common DMA constants, and ACP DAI private-data shape.
- **Important symbols/config:** `acp_dma_init()`, `ACP_*` alignment/transfer/default audio constants, `ACP_BT_ENABLE`/`ACP_SP_ENABLE` from `CONFIG_AMD_BT/SP`, multiple exported ACP DAI drivers, `struct acp_pdata` (IPC config + ACP/DMIC/SDW params).
- **Dependencies:** AMD/DAI IPC headers, SOF DAI core, bit macros, trace headers.
- **Integration role:** Shared contract used by ACP DAI/DMA implementation files and platform wiring.
- **Risks/study notes:** Many hardcoded defaults (48kHz, 2ch, period count 2, address masks) imply platform assumptions; verify per-SoC constraints.

## `sources/multimedia/sof/src/include/sof/drivers/afe-dai.h`
- **Purpose:** MediaTek AFE DAI handshake bitfield packing/unpacking helpers.
- **Important symbols/config:** `AFE_HS_GET/SET_*`, `AFE_HANDSHAKE(dai, irq, channel)`, exported `afe_dai_driver`.
- **Dependencies:** bit macros, SOF common/DMA/trace types.
- **Integration role:** Encodes DAI/IRQ/channel into a compact handshake value for DAI-DMA routing.
- **Risks/study notes:** No range checks in macros; incorrect field widths can silently corrupt handshake data.

## `sources/multimedia/sof/src/include/sof/drivers/afe-drv.h`
- **Purpose:** Core MediaTek AFE driver data model and API surface (memif, irq, dai, platform ops).
- **Important symbols/config:** `struct mtk_base_afe*` family, function pointers (`afe2adsp_addr`, `afe_fs`, etc.), APIs like `afe_probe()`, `afe_memif_set_*()`, `afe_irq_*()`, `afe_dai_*()`.
- **Dependencies:** Relies on platform-provided register metadata (`mtk_afe_platform`) and implementation `.c` files.
- **Integration role:** Central abstraction layer between generic AFE logic and SoC-specific register layout.
- **Risks/study notes:** Large struct contracts are easy to mis-populate; field naming typos (`irq_occupyed`, `opeartion`) hint at legacy churn and review need.

## `sources/multimedia/sof/src/include/sof/drivers/afe-memif.h`
- **Purpose:** Minimal MediaTek memif DMA-facing header.
- **Important symbols/config:** direction enum (`MEM_DIR_CAPTURE`, `MEM_DIR_PLAYBACK`), exported `memif_ops`.
- **Dependencies:** SOF DMA core/types and tracing headers.
- **Integration role:** Binds AFE memif implementation to SOF generic DMA API.
- **Risks/study notes:** Very thin API; behavior details must be traced in implementation files.

## `sources/multimedia/sof/src/include/sof/drivers/afe-sgen.h`
- **Purpose:** Control API for MediaTek AFE sine generator.
- **Important symbols/config:** `afe_sinegen_enable()`, `afe_sinegen_disable()`.
- **Dependencies:** none beyond C declarations.
- **Integration role:** Debug/test signal injection hook for audio path bring-up.
- **Risks/study notes:** Global enable/disable semantics imply shared-state side effects across streams.

## `sources/multimedia/sof/src/include/sof/drivers/cache_attr.h`
- **Purpose:** Optional cache-attribute helper API behind compiler workaround flag.
- **Important symbols/config:** gated by `CONFIG_COMPILER_WORKAROUND_CACHE_ATTR`; `glb_addr_attr()`, `glb_is_cached()`.
- **Dependencies:** `<stdint.h>` only when enabled.
- **Integration role:** Platform/compiler-specific memory attribute checks.
- **Risks/study notes:** API is conditionally absent; callers must guard usage carefully.

## `sources/multimedia/sof/src/include/sof/drivers/dmic.h`
- **Purpose:** Intel DMIC driver contract: mode constraints, register map, bitfield macros, private structs, NHLT parsing interfaces.
- **Important symbols/config:** `CONFIG_INTEL_DMIC`, `DMIC_HW_VERSION` gates, extensive `OUTCONTROL/CIC/FIR/MIC_*` macros, `struct dmic_pdata`, `struct dmic_global_shared`, config/parsing APIs (`dmic_set_config_*`, `dmic_get_hw_params_*`), exported `dmic_driver`, helper `dmic_get_unmute_ramp_from_samplerate()`.
- **Dependencies:** Intel DAI IPC, SOF DAI/audio format/fixed-point helpers, wait/bit macros.
- **Integration role:** Primary hardware-programming schema for Intel PDM microphone capture and topology-driven configuration.
- **Risks/study notes:** Heavy compile-time branching (`IPM_VER1/VER2`, controller/fifo counts) makes portability fragile; many numeric limits and fixed-point parameters should be validated per platform/topology.

## `sources/multimedia/sof/src/include/sof/drivers/dw-dma.h`
- **Purpose:** Synopsys DesignWare DMA register/macro definitions and descriptor format.
- **Important symbols/config:** channel/common register offsets, CTL/CFG bit macros, timeout/retry constants, `struct dw_lli`, `struct dw_drv_plat_data`, exported `dw_dma_ops`.
- **Dependencies:** platform DW DMA include, SOF DMA core, bit/trace/common headers.
- **Integration role:** Low-level DMA programming contract used by DW DMA engine driver.
- **Risks/study notes:** Descriptor/alignment and width settings are easy failure points; interrupt-disabled transfer threshold (`DW_DMA_CFG_NO_IRQ_MIN_ELEMS`) affects latency/completion semantics.

## `sources/multimedia/sof/src/include/sof/drivers/edma.h`
- **Purpose:** NXP eDMA register map, channel/TCD bitfields, and handshake/channel constants.
- **Important symbols/config:** `EDMA_TCD_*`, `EDMA_CH_*`, handshake pack macros (`EDMA_HANDSHAKE`), per-SoC channel/IRQ/MUX definitions (`CONFIG_IMX93_A55`, IMX8ULP).
- **Dependencies:** bit macros, trace headers, errno/stddef.
- **Integration role:** Shared definition layer for eDMA engine and audio DAI routing on i.MX platforms.
- **Risks/study notes:** SoC-specific constants are embedded in header; mismatched board mapping can break DMA silently.

## `sources/multimedia/sof/src/include/sof/drivers/esai.h`
- **Purpose:** NXP ESAI DAI register map and bitfield programming macros.
- **Important symbols/config:** `REG_ESAI_*` map, `ESAI_*` control/status masks, EDMA linkage constants (`EDMA_ESAI_IRQ`, RX/TX channels), exported `esai_driver`.
- **Dependencies:** SOF DAI API, bit/trace headers.
- **Integration role:** Hardware definition backbone for ESAI DAI implementation.
- **Risks/study notes:** Dense macros encode framing/slot math; wrong channel mask or timing field values can desynchronize link.

## `sources/multimedia/sof/src/include/sof/drivers/gpio.h`
- **Purpose:** Generic GPIO abstraction API plus mux-aware pin config model.
- **Important symbols/config:** `gpio_direction`, `gpio_level`, `gpio_config`, `gpio_pin_config` (`mux_id` + `iomux_pin_config`), APIs `gpio_{read,write,configure,get,probe}`.
- **Dependencies:** `iomux.h`.
- **Integration role:** Board/platform GPIO control entrypoint in SOF.
- **Risks/study notes:** Behavior depends on external `gpio_data[]`/`n_gpios` definitions and prior mux setup correctness.

## `sources/multimedia/sof/src/include/sof/drivers/hda-dma.h`
- **Purpose:** Declares Intel HDA DMA ops handles.
- **Important symbols/config:** `hda_host_dma_ops`, `hda_link_dma_ops`.
- **Dependencies:** SOF DMA core.
- **Integration role:** Lets components select host-side vs link-side HDA DMA backend.
- **Risks/study notes:** Header is intentionally minimal; semantics live entirely in implementation.

## `sources/multimedia/sof/src/include/sof/drivers/hda.h`
- **Purpose:** Intel HDA DAI private-data and driver declaration.
- **Important symbols/config:** `struct hda_pdata` with `sof_ipc_dai_hda_params`, exported `hda_driver`.
- **Dependencies:** Intel DAI IPC + SOF DAI core.
- **Integration role:** IPC-to-driver config bridge for HDA DAI instances.
- **Risks/study notes:** Single-param struct suggests most behavior is externalized in common DAI framework/state.

## `sources/multimedia/sof/src/include/sof/drivers/interrupt-map.h`
- **Purpose:** Encodes/decodes SOF IRQ identity fields across mapped vs direct IRQ models.
- **Important symbols/config:** `SOF_IRQ`, `SOF_ID_IRQ`, shift/mask constants, extractor macros (`SOF_IRQ_NUMBER/LEVEL/BIT/CPU/ID`) with `CONFIG_XT_IRQ_MAP` conditional behavior.
- **Dependencies:** compile-time config only.
- **Integration role:** Common IRQ descriptor format used by platform drivers.
- **Risks/study notes:** Dual semantics (mapped/direct) can cause subtle bugs if code assumes one mode.

## `sources/multimedia/sof/src/include/sof/drivers/iomux.h`
- **Purpose:** Generic pin mux controller abstraction.
- **Important symbols/config:** `IOMUX_PIN_NUM`, `struct iomux` (`base`, `pin_state[]`), `struct iomux_pin_config`, APIs `iomux_configure/get/probe`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared mux layer used by GPIO and peripheral setup.
- **Risks/study notes:** `pin_state` is fixed-size (32); platform with more pins needs alternate handling.

## `sources/multimedia/sof/src/include/sof/drivers/micfil.h`
- **Purpose:** NXP MICFIL digital mic interface definitions (DAI pdata + registers + VAD/DC/FIFO controls).
- **Important symbols/config:** `struct micfil_pdata`, exported `micfil_driver`, extensive `MICFIL_*` bitfields, quality modes (`MICFIL_QSEL_*`), constants for channels/FIFO/IRQ/retry/timing.
- **Dependencies:** IPC DAI/imx, SOF DAI core, bit/trace.
- **Integration role:** Primary hardware contract for MICFIL capture driver and optional HWVAD features.
- **Risks/study notes:** Many coupled control fields (quality/clock/dividers/FIFO watermark/VAD) require coherent programming order; macro volume raises maintenance risk.

## `sources/multimedia/sof/src/include/sof/drivers/mu.h`
- **Purpose:** i.MX Message Unit (MU) v1/v2 register and bit abstractions plus inline MMIO helpers.
- **Important symbols/config:** MU version selection from SoC config, register enums (`IMX_MU_GIER/TCR/...`), TR/RR offsets, status/control bit macros per version, inline `imx_mu_read/write/xcr_rmw/xsr_rmw`.
- **Dependencies:** bit/clk headers, `MU_BASE` platform define.
- **Integration role:** Inter-processor communication primitive for i.MX platforms.
- **Risks/study notes:** Direct volatile pointer MMIO with global base assumes correct mapping/ordering; versioned bit numbering is easy to misuse.

## `sources/multimedia/sof/src/include/sof/drivers/pmc.h`
- **Purpose:** Thin wrapper exposing platform PMC driver header.
- **Important symbols/config:** includes `<platform/drivers/pmc.h>`.
- **Dependencies:** platform layer.
- **Integration role:** Keeps generic include path stable while deferring content to platform.
- **Risks/study notes:** No API here; portability depends entirely on platform implementation consistency.

## `sources/multimedia/sof/src/include/sof/drivers/sai.h`
- **Purpose:** NXP SAI DAI register map, formats, clocking/framing macros, and private config struct.
- **Important symbols/config:** `REG_SAI_*` map, `REG_SAI_FORMATS`, SoC-dependent `SAI_OFS` and FIFO sizes, CSR/CRx/MCLK bitfields, flags (`REG_SAI_DMA`, sync/use modes), burst sizes, exported `sai_driver`, `struct sai_pdata`.
- **Dependencies:** IPC DAI/imx, SOF DAI core, bit/trace.
- **Integration role:** Core contract for SAI driver configuration from topology/IPC to hardware registers.
- **Risks/study notes:** Multiple SoC conditionals alter register behavior/capacity; verify offset/FIFO assumptions per target.

## `sources/multimedia/sof/src/include/sof/drivers/sdma.h`
- **Purpose:** NXP SDMA controller definitions: global/channel registers, descriptor/control bits, script IDs, optional embedded firmware image.
- **Important symbols/config:** `SDMA_*` register offsets, BD format bits (`SDMA_BD_*`), channel/script type constants, command encodings, `SDMA_MAX_BDS`, `CONFIG_HAVE_SDMA_FIRMWARE` block with large `sdma_code[]`.
- **Dependencies:** compile-time config and bit macros (via included context in users).
- **Integration role:** Foundation for SDMA engine driver and script-based transfer setup.
- **Risks/study notes:** Embedded firmware array is large and hard to audit; script offsets and channel type mappings are platform-critical and error-prone.

## `sources/multimedia/sof/src/include/sof/drivers/spi.h`
- **Purpose:** Generic SPI framework declarations for Intel master/slave modes.
- **Important symbols/config:** `enum spi_type`, transfer direction enum, platform structs (`spi_platform_data` with FIFO handshake), APIs `spi_install/init/get/probe/push`.
- **Dependencies:** stdint/stddef.
- **Integration role:** Runtime registration and access path for SPI controller instances.
- **Risks/study notes:** API exposes minimal error/context detail; caller must ensure correct platform data installation lifecycle.

## `sources/multimedia/sof/src/include/sof/drivers/ssp.h`
- **Purpose:** Intel SSP DAI hardware definition header with register maps, bitfield macros, clock metadata, pdata, and small inline accessors.
- **Important symbols/config:** exported `ssp_driver`, `ssp_freq` tables, `SSCR/SSSR/SSPSP/...` macros, CAVS-specific extensions, clock activity flags (`SSP_CLK_*`), `struct ssp_pdata`, inline `ssp_{read,write,update_bits}`.
- **Dependencies:** SOF DAI/IPC, bit/wait/clk/trace headers.
- **Integration role:** Main low-level programming interface for SSP audio links (I2S/TDM/PCM variants) in Intel platforms.
- **Risks/study notes:** Register programming is timing-sensitive; many mode-dependent fields and CAVS-only bits increase regression risk when adding new formats/platforms.

