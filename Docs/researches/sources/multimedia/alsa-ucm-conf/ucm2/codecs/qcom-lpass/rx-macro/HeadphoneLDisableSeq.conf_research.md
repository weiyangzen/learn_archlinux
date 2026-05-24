# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/rx-macro/HeadphoneLDisableSeq.conf

Source group: `group-023082-cce581158d2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/rx-macro/HeadphoneDisableSeq.conf`

- **Purpose**: Defines full headphone-path teardown for RX macro (both channels), disconnecting playback routing and restoring DEM output mode.
- **Important symbols/config**:
  - `RX_MACRO RX0/1 MUX -> ZERO`: disconnects RX0/RX1 sources.
  - `RX INT0_1 MIX1 INP0 -> ZERO`, `RX INT1_1 MIX1 INP0 -> ZERO`: clears internal mix inputs.
  - `RX INT0/1 DEM MUX -> NORMAL_DSM_OUT`: returns DEM path to normal mode.
- **Dependencies**:
  - ALSA UCM parser (`DisableSequence`, `cset` semantics).
  - Kernel codec controls must expose these exact mixer names.
- **Integration role**: Used by UCM verb/device transitions when headphone output is turned off; should pair with `HeadphoneEnableSeq.conf`.
- **Risks**:
  - Control-name mismatch breaks sequence silently at runtime.
  - If partial disable occurs, stale routing may leave leakage/pop risk.
- **Study notes**:
  - `ZERO` is used consistently as a null route.
  - DEM mode reversion implies enable path switches DEM to a special low-power/class-H path.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/rx-macro/HeadphoneEnableSeq.conf`

- **Purpose**: Brings up stereo headphone playback path via AIF1, with low-hi-fi power mode and DSM/CLSH DEM output selection.
- **Important symbols/config**:
  - `RX_HPH PWR Mode -> LOHIFI`: headphone power profile selection.
  - `RX_MACRO RX0/1 MUX -> AIF1_PB`: binds playback interface source.
  - `RX INT0_1 MIX1 INP0 -> RX0`, `RX INT1_1 MIX1 INP0 -> RX1`: channel routing into internal paths.
  - `RX INT0/1 DEM MUX -> CLSH_DSM_OUT`: enables class-H/DSM-oriented output path.
- **Dependencies**:
  - Same ALSA control naming contract as disable sequence.
  - Requires AIF1 playback stream path to be valid in machine routing.
- **Integration role**: Primary stereo headphone activation sequence; counterpart of full disable.
- **Risks**:
  - Sequence ordering matters; wrong order may cause transient noise.
  - `LOHIFI` may be a quality/power tradeoff not suitable for all use-cases.
- **Study notes**:
  - Mirrors disable controls one-to-one, which simplifies diff-based validation.
  - Explicit left/right symmetry helps confirm stereo correctness.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/rx-macro/HeadphoneLDisableSeq.conf`

- **Purpose**: Teardown for **left-only** headphone path (RX0/INT0 side).
- **Important symbols/config**:
  - `RX_MACRO RX0 MUX -> ZERO`
  - `RX INT0_1 MIX1 INP0 -> ZERO`
  - `RX INT0 DEM MUX -> NORMAL_DSM_OUT`
- **Dependencies**:
  - Left-channel controls must exist independently of right channel.
- **Integration role**: Supports mono/side-specific device profiles or per-channel power gating.
- **Risks**:
  - If used without right-channel coordination, channel imbalance/state divergence can occur.
- **Study notes**:
  - Exact subset of stereo disable file, limited to INT0/RX0 domain.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/rx-macro/HeadphoneLEnableSeq.conf`

- **Purpose**: Enable sequence for **left-only** headphone playback path.
- **Important symbols/config**:
  - `RX_HPH PWR Mode -> LOHIFI`
  - `RX_MACRO RX0 MUX -> AIF1_PB`
  - `RX INT0_1 MIX1 INP0 -> RX0`
  - `RX INT0 DEM MUX -> CLSH_DSM_OUT`
- **Dependencies**:
  - Same mixer-control contract; AIF1 source availability.
- **Integration role**: Mono-left activation counterpart to `HeadphoneLDisableSeq.conf`.
- **Risks**:
  - Enabling only left path may be unintended if higher-level profile expects stereo.
- **Study notes**:
  - Structurally parallel to stereo enable but constrained to RX0/INT0.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/qcom-lpass/rx-macro/init.conf`

- **Purpose**: Boot-time baseline for RX digital volume and compressor switches.
- **Important symbols/config**:
  - `RX_RX0 Digital Volume = 84`
  - `RX_RX1 Digital Volume = 84`
  - `RX_COMP1 Switch = 0`, `RX_COMP2 Switch = 0` (compressors disabled)
- **Dependencies**:
  - Executed as `BootSequence` by UCM init flow.
  - Assumes value `84` is valid codec scale step.
- **Integration role**: Establishes deterministic startup gain/dynamics behavior before any endpoint-specific enable sequence.
- **Risks**:
  - Hardcoded volume may be too high/low depending on board calibration.
  - Compressor-off default may expose clipping on loud content if upstream gain is high.
- **Study notes**:
  - This file is global state setup; endpoint enable/disable files then only manage routing/mode transitions.

