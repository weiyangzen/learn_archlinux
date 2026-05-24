# Research: sources/multimedia/sof/src/platform/amd/rembrandt/lib/CMakeLists.txt

Source group: `group-025951-5a2a096eacb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/platform/amd/rembrandt/lib/CMakeLists.txt`
- **Purpose**: Registers Rembrandt platform “lib” sources into the `sof` target.
- **Important symbols/config**: `add_local_sources(sof clk.c dai.c dma.c)`.
- **Dependencies**: CMake helper `add_local_sources` from SOF build system.
- **Integration role**: This is the build entry point that ensures clock/DAI/DMA platform glue is compiled for this platform.
- **Risks**: If a platform file is added but not listed here, it will silently be excluded from build.
- **Study notes**: Check parent CMake/platform selection logic to confirm this directory is only used for Rembrandt builds.

---

### `sources/multimedia/sof/src/platform/amd/rembrandt/lib/clk.c`
- **Purpose**: Defines CPU clock table and low-level SMN/SRBM register messaging path to request ACLK changes via SMU.
- **Important symbols/config**:
  - `platform_cpu_freq[]`: single supported frequency `{600000000, 600000}`.
  - `platform_clocks_info[NUM_CLOCKS]`: shared runtime clock descriptors.
  - `acp_reg_read_via_smn()`, `acp_reg_write_via_smn()`: indirect register access helpers.
  - `acp_change_clock_notify()`: sends `ACP_SMU_MSG_SET_ACLK`.
  - `platform_clock_init()`: initializes per-core clock info with `NOTIFIER_ID_CPU_FREQ`.
- **Dependencies**:
  - SOF clock/notifier/core infra (`struct clock_info`, `NOTIFIER_TARGET_CORE_MASK`).
  - Platform register definitions (`PU_REGISTER_BASE`, `ACP_SRBM_*`, `MP1_SMN_C2PMSG_*`).
  - MMIO helpers (`io_reg_read/write`).
- **Integration role**: Connects SOF clock framework to AMD ACP/SMU mechanism; exposes per-core clock metadata to `sof->clocks`.
- **Risks**:
  - `size` parameters are unused in SMN helpers.
  - `acp_reg_read_via_smn()` returns `-1` on timeout via unsigned path (ambiguous with valid `0xFFFFFFFF`).
  - `get_response_from_smu()` loops until nonzero response with no hard timeout/failure path.
  - `set_freq = NULL` in `platform_clock_init()` suggests frequency switching may rely on out-of-band notifier flow.
- **Study notes**: Verify where `acp_change_clock_notify()` is invoked and whether timeout/error propagation exists higher up.

---

### `sources/multimedia/sof/src/platform/amd/rembrandt/lib/dai.c`
- **Purpose**: Declares static DAI device instances and platform DAI type registry; initializes DAI locks.
- **Important symbols/config**:
  - DAI arrays: `acp_dmic_dai`, `hsdai`, optional `spdai`, `sp_virtual_dai`, optional `btdai`.
  - Conditional compilation: `ACP_SP_ENABLE`, `ACP_BT_ENABLE`.
  - Global registry: `dti[]`, `lib_dai`.
  - Init entry: `dai_init()` sets spinlocks and assigns `sof->dai_info`.
- **Dependencies**:
  - DAI driver objects (`acp_dmic_dai_driver`, `acp_hsdai_driver`, etc.) from ACP DAI/DMA driver layer.
  - IPC stream direction enums (`SOF_IPC_STREAM_PLAYBACK/CAPTURE`).
  - Platform base/offset macros (`DMA0_BASE`, `DAI_BASE_REM`, `HS_*_FIFO_OFFST`, `BT_*_FIFO_OFFST`).
- **Integration role**: Provides the platform-specific DAI topology used by core DAI framework for stream routing and handshake mapping.
- **Risks**:
  - Resource sharing: HS has two instances (`index 0/1`) mapped to same base/FIFO offsets; correctness depends on driver-level multiplexing.
  - Compile-time feature flags alter exposed DAI types; topology differs per build.
  - Minor maintainability risk from repeated literal FIFO depth/handshake patterns.
- **Study notes**: Cross-check handshake IDs with DMA channel/IRQ mapping in driver code and firmware topology expectations.

---

### `sources/multimedia/sof/src/platform/amd/rembrandt/lib/dma.c`
- **Purpose**: Declares platform DMA controller/device descriptors and initializes DMA descriptor base in ACP scratch/register space.
- **Important symbols/config**:
  - `dma[PLATFORM_NUM_DMACS]`: host DMA + DMIC + HS + optional SP/SP virtual + optional BT.
  - Per-entry `plat_data`: `id`, `dir`, `devs`, `caps`, `base`, `channels`, `irq`.
  - `lib_dma`: exported DMA registry.
  - `acp_dma_init()`: programs `ACP_DMA_DESC_BASE_ADDR`, `ACP_DMA_DESC_MAX_NUM_DSCR`, initializes locks, sets `sof->dma_info`.
- **Dependencies**:
  - DMA ops tables (`acp_dma_ops`, `acp_dmic_dma_ops`, `acp_dai_hs_dma_ops`, optional BT/SP ops).
  - ACP scratch-memory layout (`acp_scratch_mem_config_t`, `PU_SCRATCH_REG_BASE`, `SCRATCH_REG_OFFSET`).
  - Register macros for DMA descriptor programming.
- **Integration role**: Binds SOF DMA framework to ACP hardware engines and DAI-facing DMA paths; required for stream movement and interrupts.
- **Risks**:
  - Hard-coded descriptor address adjustment `- 0x9C700000` is platform-fragile and easy to break if memory map changes.
  - `ACP_DMA_DESC_MAX_NUM_DSCR` set to `0x1` looks restrictive; verify descriptor semantics.
  - HS DMA entry uses `SOF_DMA_DEV_SP/SOF_DMA_CAP_SP` naming, which may be intentional reuse or mislabeling risk.
  - SP virtual DMA ops symbol must be declared consistently across headers/sources.
- **Study notes**: Validate descriptor-base calculation against ACP address translation docs and inspect DMA ops implementations for channel allocation/error handling.

