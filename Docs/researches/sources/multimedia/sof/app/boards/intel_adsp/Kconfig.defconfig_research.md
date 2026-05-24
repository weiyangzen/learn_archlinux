# Research: sources/multimedia/sof/app/boards/intel_adsp/Kconfig.defconfig

Source group: `group-025676-66adaeecbd32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/app/boards/intel_adsp/Kconfig.defconfig`

**Purpose**
- Provides common `default y` Kconfig selections for Intel ADSP SOF targets.
- Acts as a baseline feature profile across Intel DSP boards, while board-specific configs handle options that cannot be overridden here (as noted in the file header).

**Important symbols / configuration**
- IPC/firmware baseline:
  - `IPC4_BASE_FW_INTEL=y`
- Audio pipeline/components:
  - Enables core modules and formats: `COMP_CHAIN_DMA`, `COMP_KPB`, `COMP_UP_DOWN_MIXER`, `COMP_VOLUME_WINDOWS_FADE`, `FAST_GET`
  - Codec/PCM formats: `FORMAT_A_LAW`, `FORMAT_MU_LAW`, `FORMAT_FLOAT`, `FORMAT_U8`
  - Many PCM converter permutations (S16/S24/S32/U8/A-law/µ-law/float)
  - `PIPELINE_2_0=y`
- Infrastructure:
  - `ZEPHYR_DP_SCHEDULER=y`, `ZEPHYR_NATIVE_DRIVERS=y`
  - `L3_HEAP=y if ACE`, `UAOL=y if ACE` (ACE-specific gating)
- Driver/platform:
  - `CLOCK_CONTROL`, `DAI`, `DAI_INTEL_DMIC`, `DAI_INTEL_SSP`, `INTEL_ADSP_IPC`, `INTEL_ADSP_TIMER`, `MM_DRV`
- Power management:
  - `PM`, `PM_DEVICE`, runtime/system-managed PM, `POWER_DOMAIN`
- Logging/debug:
  - `ZEPHYR_LOG`, ADSP mtrace backend, function-name/core-id prefixes, 64-bit timestamps
  - `INTEL_ADSP_DEBUG_SLOT_MANAGER=y`
  - `ZTEST` default tied to `SOF_BOOT_TEST_SUPPORTED && SOF_BOOT_TEST_ALLOWED`

**Dependencies and conditions**
- Explicit conditional defaults:
  - `ACE` controls `L3_HEAP` and `UAOL`.
  - Boot test condition controls `ZTEST`.
- Some related options are DT-driven or defaulted elsewhere (comments mention `CLOCK_CONTROL_ADSP`, `POWER_DOMAIN_INTEL_ADSP`).
- Kconfig rule caveat: defconfig cannot override symbols that already define defaults, so some common choices must still be repeated in board configs.

**Integration role**
- Serves as shared board-family config glue between SOF feature set and Zephyr platform facilities.
- Ensures Intel ADSP builds consistently include IPC4, key audio conversion paths, platform DAIs, PM stack, and standardized logging/tracing.

**Risks / maintenance concerns**
- Large “enable-by-default” surface can increase image size and build complexity.
- Many PCM converter combinations may enable unused code paths unless pruned per product.
- Subtle misconfiguration risk if developers assume this file can force symbols that already have defaults (it cannot).
- Conditional ACE behavior may create differences across Intel ADSP variants if not validated in board-level configs.

**Study notes**
- Compare this baseline against each Intel ADSP board `defconfig` to find true per-board deltas.
- Trace selected symbols into SOF module registration and Zephyr driver Kconfig trees to understand runtime impact.
- Validate which converter formats are actually used by deployed pipelines to identify potential minimization opportunities.

