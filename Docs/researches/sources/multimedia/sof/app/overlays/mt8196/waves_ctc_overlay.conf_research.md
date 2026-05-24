# Research: sources/multimedia/sof/app/overlays/mt8196/waves_ctc_overlay.conf

Source group: `group-025682-89e439a665b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/app/overlays/mt8196/ctc_overlay.conf`
- **Purpose**: Minimal overlay for MT8196 builds that enable Google CTC audio processing via SOF component selection.
- **Important symbols/config**:
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_COMP_GOOGLE_CTC_AUDIO_PROCESSING=y`
- **Dependencies**:
  - `COMP_GOOGLE_CTC_AUDIO_PROCESSING` likely depends on module-adapter plumbing to host/load processing logic.
- **Integration role**:
  - Selects a CTC-focused processing path without enabling DTS/Waves codecs.
  - Likely used as a feature-specific overlay merged into a base SOF config.
- **Risks**:
  - Missing runtime module/firmware artifacts for CTC processing can produce build/runtime mismatch.
  - Enabling processing blocks may increase DSP load/latency.
- **Study notes**:
  - Trace where this overlay is selected in build scripts/Kconfig fragments for MT8196 targets.
  - Verify whether CTC processing requires additional topology or IPC definitions beyond these flags.

### `sources/multimedia/sof/app/overlays/mt8196/dts_overlay.conf`
- **Purpose**: MT8196 overlay enabling DTS codec support with IIR and module adapter components.
- **Important symbols/config**:
  - `CONFIG_COMP_IIR=y`
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_DTS_CODEC=y`
- **Dependencies**:
  - `DTS_CODEC` likely relies on module adapter or codec framework hooks.
  - `COMP_IIR` adds DSP filter capability that may be used in DTS-related pipelines.
- **Integration role**:
  - Adds DTS feature set plus a general IIR block, suggesting codec + filtering pipeline support.
- **Risks**:
  - Codec licensing/proprietary binary availability may gate full functionality.
  - Interaction between IIR and codec stages can affect tuning, latency, or numerical stability.
- **Study notes**:
  - Locate DTS pipeline/topology files to confirm where IIR is inserted.
  - Check if `CONFIG_DTS_CODEC` introduces extra external package requirements.

### `sources/multimedia/sof/app/overlays/mt8196/waves_ctc_overlay.conf`
- **Purpose**: Combined feature overlay for MT8196 enabling Waves codec plus Google CTC processing.
- **Important symbols/config**:
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_WAVES_CODEC=y`
  - `CONFIG_COMP_GOOGLE_CTC_AUDIO_PROCESSING=y`
- **Dependencies**:
  - Both `WAVES_CODEC` and CTC processing likely depend on module adapter/runtime module support.
- **Integration role**:
  - Represents a multi-feature build variant where proprietary codec and CTC processing coexist.
- **Risks**:
  - Higher DSP resource pressure (memory/MCPS) from stacking multiple processing modules.
  - Potential compatibility/order issues between Waves and CTC blocks in topology.
- **Study notes**:
  - Compare against single-feature overlays to identify additive vs conflicting requirements.
  - Validate pipeline ordering and per-module enablement in topology/config generation.

### `sources/multimedia/sof/app/overlays/mt8196/waves_overlay.conf`
- **Purpose**: MT8196 overlay for Waves codec enablement without CTC processing.
- **Important symbols/config**:
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_WAVES_CODEC=y`
- **Dependencies**:
  - Waves codec support appears to require module adapter integration.
- **Integration role**:
  - Lean Waves-only variant, likely baseline for products requiring Waves processing but not Google CTC.
- **Risks**:
  - Runtime dependency on Waves deliverables (libraries/firmware blobs) may not be enforced by these flags alone.
  - Feature drift risk if this overlay and `waves_ctc_overlay.conf` are not kept aligned on shared prerequisites.
- **Study notes**:
  - Diff with `waves_ctc_overlay.conf` confirms only CTC flag addition; useful for variant matrix mapping.
  - Check build system logic for mutually exclusive vs combinable overlay application.

