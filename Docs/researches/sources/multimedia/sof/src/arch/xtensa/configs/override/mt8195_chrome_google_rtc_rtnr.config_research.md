# Research: sources/multimedia/sof/src/arch/xtensa/configs/override/mt8195_chrome_google_rtc_rtnr.config

Source group: `group-025725-6a122cb93159`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/arch/xtensa/configs/override/mt8186_chrome_dts.config`
- **Purpose**: Chrome/MT8186 override fragment enabling DTS processing path plus IIR support.
- **Important symbols**:
  - `CONFIG_COMP_IIR=y`: enables IIR component (`eq_iir`), which depends on `COMP_MODULE_ADAPTER`.
  - `CONFIG_COMP_MODULE_ADAPTER=y`: enables third-party module bridge.
  - `CONFIG_DTS_CODEC=y`: enables DTS codec integration.
- **Dependencies/config behavior**:
  - `COMP_IIR` selects `COMP_BLOB` and `MATH_IIR_DF1`.
  - `DTS_CODEC` is a third-party/proprietary path; with `COMP_STUBS` it can route to `DTS_CODEC_STUB`.
- **Integration role**: Turns on optional audio blocks that base `mt8186_defconfig` leaves off (`COMP_IIR=n` there).
- **Risks**:
  - DTS build can fail if vendor static library is not provided.
  - Extra DSP memory/CPU cost from enabling IIR + codec path.
- **Study notes**: This is a SKU/feature overlay, not a standalone platform config.

### `sources/multimedia/sof/src/arch/xtensa/configs/override/mt8186_chrome_waves.config`
- **Purpose**: Chrome/MT8186 fragment for Waves MaxxEffect integration.
- **Important symbols**:
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_WAVES_CODEC=y`
- **Dependencies/config behavior**:
  - `WAVES_CODEC` is defined under module-adapter Kconfig menu and is a proprietary integration.
  - Stub path exists (`WAVES_CODEC_STUB`) for CI/testing when `COMP_STUBS` is enabled.
- **Integration role**: Enables Waves codec path on top of base platform config.
- **Risks**:
  - Build-time failure if Waves binary/API package is absent.
  - Vendor lock-in and harder reproducibility outside licensed environments.
- **Study notes**: Minimal fragment; assumes rest of pipeline/topology is provided elsewhere.

### `sources/multimedia/sof/src/arch/xtensa/configs/override/mt8188_chrome_waves.config`
- **Purpose**: Same feature intent as MT8186 Waves override, targeted to MT8188.
- **Important symbols**:
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_WAVES_CODEC=y`
- **Dependencies/config behavior**: Same Waves/module-adapter constraints as above.
- **Integration role**: SKU-level enablement on a base where many optional comps are disabled (`mt8188_defconfig` has `COMP_IIR=n`, `COMP_MUX=n`).
- **Risks**:
  - Proprietary library availability mismatch per target/toolchain.
- **Study notes**: Near-duplicate of other Waves override; good candidate for deduplication strategy if build system supports parameterized fragments.

### `sources/multimedia/sof/src/arch/xtensa/configs/override/mt8195_chrome_dts.config`
- **Purpose**: MT8195 Chrome DTS + IIR enablement fragment.
- **Important symbols**:
  - `CONFIG_COMP_IIR=y`
  - `CONFIG_COMP_CODEC_ADAPTER=y`
  - `CONFIG_DTS_CODEC=y`
- **Dependencies/config behavior**:
  - `COMP_IIR` still depends on `COMP_MODULE_ADAPTER`.
  - `DTS_CODEC` has proprietary-lib requirement.
- **Integration role**: Intended to enable DTS stack on MT8195 where base has `COMP_IIR=n`.
- **Risks**:
  - **High**: `CONFIG_COMP_CODEC_ADAPTER` does not appear to be a defined Kconfig symbol in this tree; likely typo/legacy name for `CONFIG_COMP_MODULE_ADAPTER`. If undefined, this line may be ignored (with warning), potentially leaving unmet dependency flow.
  - DTS library provisioning risk as above.
- **Study notes**: Validate fragment merge logs for “undefined symbol” warnings and confirm intended symbol name.

### `sources/multimedia/sof/src/arch/xtensa/configs/override/mt8195_chrome_google_rtc_rtnr.config`
- **Purpose**: Enables combined RTC AEC/processing and RTNR noise reduction path for MT8195 Chrome variant.
- **Important symbols**:
  - `CONFIG_COMP_RTNR=y`
  - `CONFIG_COMP_GOOGLE_RTC_AUDIO_PROCESSING=y`
  - `CONFIG_COMP_MUX=y`
- **Dependencies/config behavior**:
  - `COMP_RTNR` and `COMP_GOOGLE_RTC_AUDIO_PROCESSING` both select `COMP_BLOB`.
  - `COMP_MUX` depends on `COMP_MODULE_ADAPTER`.
  - Google RTC component has additional tunables (sample rate, channels, buffer size) in Kconfig defaults.
- **Integration role**: Multi-mic + playback-reference processing pipeline enabler (AEC + NR/NS + routing).
- **Risks**:
  - Multiple proprietary/third-party components increase footprint and tuning complexity.
  - If `COMP_MODULE_ADAPTER` is disabled elsewhere, `COMP_MUX=y` cannot resolve.
- **Study notes**: Check platform memory headers: some platforms add memory handling when RTNR/Google RTC are enabled.

### `sources/multimedia/sof/src/arch/xtensa/configs/override/mt8195_chrome_rtnr.config`
- **Purpose**: Minimal MT8195 Chrome variant enabling only RTNR.
- **Important symbols**:
  - `CONFIG_COMP_RTNR=y`
- **Dependencies/config behavior**:
  - `COMP_RTNR` selects `COMP_BLOB`; supports stub when `COMP_STUBS` enabled.
- **Integration role**: Lightweight alternative to the full Google RTC + RTNR bundle.
- **Risks**:
  - Proprietary RTNR library linkage requirement.
  - Runtime tuning/quality depends on external blobs and topology controls.
- **Study notes**: Useful for isolating RTNR behavior during bring-up versus full AEC chain.

### `sources/multimedia/sof/src/arch/xtensa/configs/override/mt8196_chrome_dts.config`
- **Purpose**: MT8196 Chrome DTS feature overlay.
- **Important symbols**:
  - `CONFIG_COMP_IIR=y`
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_DTS_CODEC=y`
- **Dependencies/config behavior**: Same IIR/module-adapter/DTS relationships as MT8186 DTS fragment.
- **Integration role**: Re-enables optional processing on top of `mt8196_defconfig` baseline (`COMP_IIR=n` by default there).
- **Risks**:
  - DTS binary dependency and footprint increase.
- **Study notes**: Pattern is consistent with other `*_chrome_dts.config` files.

### `sources/multimedia/sof/src/arch/xtensa/configs/override/mt8196_chrome_waves.config`
- **Purpose**: MT8196 Chrome Waves feature overlay.
- **Important symbols**:
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_WAVES_CODEC=y`
- **Dependencies/config behavior**: Same proprietary/stub behavior as other Waves fragments.
- **Integration role**: Enables Waves codec path for MT8196 Chrome build flavor.
- **Risks**:
  - Vendor binary availability and ABI/toolchain compatibility risk.
- **Study notes**: Another near-duplicate Waves override across SoCs.

### `sources/multimedia/sof/src/arch/xtensa/configs/override/renoir_chrome_dts.config`
- **Purpose**: Renoir Chrome DTS feature overlay.
- **Important symbols**:
  - `CONFIG_COMP_IIR=y`
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_DTS_CODEC=y`
- **Dependencies/config behavior**: Same as other DTS fragments; enables third-party codec path plus IIR.
- **Integration role**: Adds vendor/audio-enhancement capability to Renoir base config (`renoir_defconfig` baseline is more minimal for many optional comps).
- **Risks**:
  - DTS proprietary library requirement and licensing/build reproducibility constraints.
- **Study notes**: Follows the same template as MT8186/MT8196 DTS overrides, suggesting a reusable “DTS profile” concept across platforms.

