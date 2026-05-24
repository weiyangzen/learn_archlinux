# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd937x/HeadphoneMicDisableSeq.conf

Source group: `group-023106-f58bae1fed15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd937x/HeadphoneDisableSeq.conf`
- **Purpose**: Defines the UCM `DisableSequence` to turn off headphone playback path on WCD937x.
- **Important symbols/config**:
  - `HPHL_RDAC Switch`, `HPHR_RDAC Switch`: disable left/right RDAC feed.
  - `HPHL Switch`, `HPHR Switch`: disable left/right headphone output path.
  - `RX HPH Mode` set to `CLS_H_INVALID`: clears/invalidates headphone RX mode.
- **Dependencies**:
  - ALSA UCM2 sequence execution (`cset` control writes).
  - Kernel-exposed mixer controls with exact matching names.
- **Integration role**: Likely included by higher-level device/verb blocks when headphone output is deactivated.
- **Risks**:
  - Control-name mismatch breaks sequence at runtime.
  - If mode/state transitions are incomplete, audio route cleanup may be inconsistent.
- **Study notes**:
  - Compare with enable sequence for symmetry (all toggles reversed, mode reset here).

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd937x/HeadphoneEnableSeq.conf`
- **Purpose**: Defines the UCM `EnableSequence` to activate headphone playback path.
- **Important symbols/config**:
  - Enables `HPHL_RDAC Switch`, `HPHR_RDAC Switch`, `HPHL Switch`, `HPHR Switch`.
  - Sets `RX HPH Mode` to `CLS_H_LOHIFI`.
- **Dependencies**:
  - Same ALSA control interface and exact control enum/value support (`CLS_H_LOHIFI`).
- **Integration role**: Route bring-up sequence for headphone playback in WCD937x codec profiles.
- **Risks**:
  - Enum value incompatibility across driver revisions can fail mode set.
  - Missing prerequisite power/clock sequencing elsewhere could cause no output.
- **Study notes**:
  - Sequence is minimal and purely mixer-based; no explicit gain settings here.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd937x/HeadphoneMicDisableSeq.conf`
- **Purpose**: Disables headphone microphone capture path (ADC2 route).
- **Important symbols/config**:
  - `ADC2_MIXER Switch` -> `0`
  - `ADC2 Switch` -> `0`
- **Dependencies**:
  - Presence of ADC2-related controls in codec driver.
- **Integration role**: Teardown path for headset mic capture when input device is deselected.
- **Risks**:
  - If other inputs share ADC2, disabling could affect concurrent capture routes.
- **Study notes**:
  - No MUX reset on disable; state retention behavior depends on broader UCM flow.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd937x/HeadphoneMicEnableSeq.conf`
- **Purpose**: Enables and routes headphone microphone capture through ADC2.
- **Important symbols/config**:
  - `ADC2_MIXER Switch` -> `1`
  - `ADC2 MUX` -> `INP2`
  - `ADC2 Switch` -> `1`
- **Dependencies**:
  - Valid `ADC2 MUX` enum option `INP2`.
  - ALSA control ordering support (MUX set before final ADC enable).
- **Integration role**: Capture bring-up sequence for headset mic path.
- **Risks**:
  - Wrong MUX source (`INP2`) for a board variant can route silence/noise.
  - Hardcoded input choice reduces portability across hardware wiring variants.
- **Study notes**:
  - Ordering suggests intent: select source before enabling ADC data path.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd937x/init.conf`
- **Purpose**: Adds control remapping so userspace sees a unified stereo headphone volume.
- **Important symbols/config**:
  - `LibraryConfig.remap.Config`
  - `ctl.default.map`
  - Virtual `"HP Volume"` mapping:
    - `"HPHL Volume'".vindex.0 0`
    - `"HPHR Volume'".vindex.1 0`
- **Dependencies**:
  - ALSA UCM remap library support.
  - Existence of `HPHL Volume` and `HPHR Volume` mono controls.
- **Integration role**: UX/ABI normalization layer, exposing one stereo control instead of two mono controls.
- **Risks**:
  - If either mono control is missing/renamed, merged volume behavior breaks.
  - Remap assumptions may conflict with platform-specific mixer policies.
- **Study notes**:
  - This file is metadata-level control shaping, not route enable/disable logic.

