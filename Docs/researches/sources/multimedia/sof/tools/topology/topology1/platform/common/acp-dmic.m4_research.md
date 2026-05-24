# Research: sources/multimedia/sof/tools/topology/topology1/platform/common/acp-dmic.m4

Source group: `group-026188-dd937dd26ce6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/acp-dmic.m4`
- Purpose: Defines AMD ACP DMIC topology macros that emit vendor tuple/data sections for DAI config.
- Important symbols/configuration: `ACPDMIC_CONFIG` (wrapper that appends config payload), `ACPDMIC_CONFIG_DATA(type, idx, rate, channel)` emitting `SOF_TKN_AMD_ACPDMIC_RATE` and `SOF_TKN_AMD_ACPDMIC_CH` under `sof_acpdmic_tokens`.
- Dependencies: m4 builtins (`define`, `divert`), shared helpers `N_DAI_CONFIG(...)` and `STR(...)`, token definitions elsewhere.
- Integration role: Included by higher-level topology `.m4` files to materialize ACP DMIC `SectionVendorTuples` + `SectionData`.
- Risks: Wrapper form (`\`}'` + `$1`) is structurally fragile if caller-side braces/ordering differ; relies on external token/schema consistency.
- Study notes: Compare with other ACP variants to see common pattern (wrapper + `_CONFIG_DATA` tuple emission).

### `sources/multimedia/sof/tools/topology/topology1/platform/common/acp-hs.m4`
- Purpose: Provides AMD ACP HS (headset/I2S/TDM-like) clock/TDM/config macros and vendor tuple encoding.
- Important symbols/configuration: `ACP_CLOCK`, `ACP_TDM`, `ACPHS_CONFIG`, `ACPHS_VIRTUAL_CONFIG`, `ACPHS_CONFIG_DATA`, `ACPHS_VIRTUAL_CONFIG_DATA`; tokens include `SOF_TKN_AMD_ACP_RATE`, `..._CH`, `..._I2S_TDM_MODE`.
- Dependencies: `ifelse` for optional inversion, `N_DAI_CONFIG`, `STR`, external token registry `sof_acp_tokens`.
- Integration role: Builds full HW config fragments (format/clocks/tdm) and corresponding ACP HS vendor data sections.
- Risks: `ACP_CLOCK`/`ACP_TDM` names are generic and may collide with similarly named macros in other ACP files if co-included; virtual and non-virtual config data are duplicated (drift risk).
- Study notes: Validate include order and macro namespace assumptions in parent topology templates.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/acp-sdw.m4`
- Purpose: Defines AMD ACP SoundWire-specific config-data tuple generation.
- Important symbols/configuration: `ACP_SDW_CONFIG` (wrapper), `ACP_SDW_CONFIG_DATA(type, idx, rate, channel)` with `SOF_TKN_AMD_ACP_SDW_SAMPLERATE` and `..._CH` using `sof_acp_sdw_tokens`.
- Dependencies: `N_DAI_CONFIG`, `STR`, m4 `define/divert`.
- Integration role: Supplies SoundWire-specific vendor tuple/data sections for ACP DAI entries.
- Risks: Same wrapper fragility pattern as other minimal `_CONFIG` macros; no optional/default handling here, so caller must provide valid values.
- Study notes: Token namespace is distinct (`sof_acp_sdw_tokens`) from generic ACP, indicating separate parser path downstream.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/acp-sp.m4`
- Purpose: AMD ACP SP variant macros for clock/TDM/HW config plus ACP vendor tuple payload.
- Important symbols/configuration: `ACP_CLOCK`, `ACP_TDM`, `ACPSP_CONFIG`, `ACPSP_VIRTUAL_CONFIG`, `ACPSP_CONFIG_DATA`, `ACPSP_VIRTUAL_CONFIG_DATA`; tuple fields mirror ACP HS (`RATE`, `CH`, `I2S_TDM_MODE`).
- Dependencies: `ifelse`, `N_DAI_CONFIG`, `STR`, `sof_acp_tokens`.
- Integration role: Generates SP-specific section structure while reusing common ACP token model.
- Risks: Macro-name collision risk with `acp-hs.m4` (`ACP_CLOCK`/`ACP_TDM` redefined); duplicated virtual/non-virtual bodies may diverge over time.
- Study notes: Functionally near-identical to HS file; differences likely semantic/platform routing from caller side.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/afe.m4`
- Purpose: MediaTek AFE DAI config tuple generation.
- Important symbols/configuration: `AFE_CONFIG`, `AFE_CONFIG_DATA(type, idx, rate, channels, format)`; writes word tuples (`RATE`, `CH`) plus string tuple (`FORMAT`) under `sof_afe_tokens`.
- Dependencies: `N_DAI_CONFIG`, `STR`, m4 base macros.
- Integration role: Produces AFE vendor metadata sections consumed by topology compiler/runtime parser.
- Risks: Mixed tuple types (`word` + `string`) require strict downstream token typing; invalid format strings can break runtime interpretation.
- Study notes: Good example of multi-type tuple packing in one macro.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/alh.m4`
- Purpose: Intel ALH DAI vendor tuple section generation.
- Important symbols/configuration: `ALH_CONFIG`, `ALH_CONFIG_DATA(type, idx, rate, channels)` with `SOF_TKN_INTEL_ALH_RATE` and `..._CH` under `sof_alh_tokens`.
- Dependencies: `N_DAI_CONFIG`, `STR`, m4 `define/divert`.
- Integration role: Minimal ALH-specific config data emitter for topology sections.
- Risks: No optional/default args; invalid caller values pass through directly.
- Study notes: Straightforward “rate+channel only” pattern shared with HDA/MICFIL-like macros.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/esai.m4`
- Purpose: NXP i.MX ESAI link configuration and optional MCLK-ID tuple support.
- Important symbols/configuration: `ESAI_CLOCK`, `ESAI_TDM`, `ESAI_CONFIG`, `ESAI_CONFIG_DATA(type, idx, mclk_id)`; `mclk_id` defaults to `"0"` via `ifelse`.
- Dependencies: `ifelse`, `N_DAI_CONFIG`, `STR`, token set `sof_esai_tokens`.
- Integration role: Emits both HW timing/format fragments and vendor tuple with ESAI clock source selector.
- Risks: Optional argument defaults can mask missing caller intent; clock inversion encoded as string `"true"` requires parser compatibility.
- Study notes: Compare with `sai.m4`; structure is nearly parallel with different token namespace.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/hda.m4`
- Purpose: Intel HDA DAI config tuple emission.
- Important symbols/configuration: `HDA_CONFIG`, `HDA_CONFIG_DATA(type, idx, rate, channels)` using `sof_hda_tokens` and tokens `SOF_TKN_INTEL_HDA_RATE/CH`.
- Dependencies: `N_DAI_CONFIG`, `STR`.
- Integration role: Creates HDA `SectionVendorTuples` and linked `SectionData` blocks.
- Risks: Minimal validation; depends entirely on caller correctness and token-schema alignment.
- Study notes: Baseline template for simple two-field platform configs.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/micfil.m4`
- Purpose: NXP i.MX MICFIL DAI tuple generation.
- Important symbols/configuration: `MICFIL_CONFIG`, `MICFIL_CONFIG_DATA(type, idx, rate, channel)` with `SOF_TKN_IMX_MICFIL_RATE/CH` under `sof_micfil_tokens`.
- Dependencies: `N_DAI_CONFIG`, `STR`, m4 core macros.
- Integration role: Adds MICFIL-specific vendor data blocks into generated topology.
- Risks: Same wrapper-style structural fragility as other minimal `_CONFIG` macros; no defaults for fields.
- Study notes: Mirrors HDA/ALH pattern but with i.MX token namespace.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/sai.m4`
- Purpose: NXP i.MX SAI interface config macros (clock/TDM/format) plus optional MCLK-ID vendor data.
- Important symbols/configuration: `SAI_CLOCK`, `SAI_TDM`, `SAI_CONFIG`, `SAI_CONFIG_DATA(type, idx, mclk_id)`; `mclk_id` fallback to `"0"`.
- Dependencies: `ifelse`, `N_DAI_CONFIG`, `STR`, `sof_sai_tokens`.
- Integration role: Generates SAI HW section content and associated tuple-based metadata.
- Risks: String-based bool inversion + optional defaults may hide misconfiguration; correctness depends on caller-side format/clock combinations.
- Study notes: Track differences from `esai.m4` mainly at token naming and intended hardware backend.

### `sources/multimedia/sof/tools/topology/topology1/platform/common/ssp.m4`
- Purpose: Intel SSP is the most feature-rich macro set here, covering clocks, TDM, single/multi-config, and extended vendor controls.
- Important symbols/configuration:  
  `SSP_CLOCK`, `SSP_TDM`, `SSP_CONFIG`; constants `SSP_QUIRK_LBM=64`, `SSP_CC_MCLK_ES=64`, `SSP_CC_BCLK_ES=128`, `SSP_CC_MCLK_AON=256`; `SSP_CONFIG_DATA(...)` with optional `mclk_id`, `quirks`, `bclk_delay`, `clks_control`, `pulse_width`, `padding`; `MULTI_SSP_CONFIG` + `SSP_MULTI_CONFIG_DATA`.
- Dependencies: `ifelse` defaults (`0`/`false`), `N_DAI_CONFIG`, `STR`, token namespace `sof_ssp_tokens`.
- Integration role: Encodes advanced SSP runtime behavior via typed tuples (`word`, `short`, `bool`) and supports multiple HW config sections.
- Risks: High parameter count increases call-site error risk; bitmask constants are easy to misuse; mixed typing must match downstream ABI/parser expectations.
- Study notes: Central file for understanding topology-level SSP feature flags and optional-argument encoding patterns.

