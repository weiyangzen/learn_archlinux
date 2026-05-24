# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/pm4125/HeadphoneMicDisableSeq.conf

Source group: `group-023081-26c39e6d1d17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/pm4125/HeadphoneDisableSeq.conf`

- **Purpose:** Defines the UCM `DisableSequence` for headphone playback on PM4125 by turning off headphone DAC routes and output switches.
- **Important symbols/config:**  
  - `HPHL_RDAC Switch`, `HPHR_RDAC Switch` -> set to `0`  
  - `HPHL Switch`, `HPHR Switch` -> set to `0`  
  - `HPHL_COMP Switch`, `HPHR_COMP Switch` -> set to `0`
- **Dependencies:** ALSA control names must exist exactly as exposed by the PM4125 codec driver.
- **Integration role:** Likely referenced by a higher-level UCM device/verb for headphone output teardown.
- **Risks:** If control names drift in kernel/driver updates, sequence becomes no-op/fails; disabling all paths can cause abrupt pop/mute transitions if no ramping elsewhere.
- **Study notes:** Disable side is comprehensive for both channels plus comp switches.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/pm4125/HeadphoneEnableSeq.conf`

- **Purpose:** Defines `EnableSequence` for headphone playback path activation.
- **Important symbols/config:**  
  - Enables `HPHL_RDAC`, `HPHR_RDAC`, `HPHL`, `HPHR` (`1`)  
  - Explicitly sets `HPHR_COMP Switch` and `HPHL_COMP Switch` to `0`
- **Dependencies:** Same ALSA mixer controls; assumes RDAC and output switches are sufficient for audible path.
- **Integration role:** Startup sequence for headphone output in PM4125 UCM profile.
- **Risks:** COMP switches are intentionally forced off even during enable; if a board expects comp path on, behavior mismatch could occur.
- **Study notes:** Enable/disable are largely symmetric except comp controls remain off in both states.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/pm4125/HeadphoneMicDisableSeq.conf`

- **Purpose:** Disables headphone-mic capture chain.
- **Important symbols/config:**  
  - `ADC2_MIXER Switch` -> `0`  
  - `ADC2 Switch` -> `0`
- **Dependencies:** Requires ADC2-related controls in codec mixer map.
- **Integration role:** Capture-path teardown for headset microphone use case.
- **Risks:** If other capture scenarios share ADC2, disabling here may impact concurrent/adjacent use cases unless orchestration prevents overlap.
- **Study notes:** Minimal disable sequence; no explicit MUX reset.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/pm4125/HeadphoneMicEnableSeq.conf`

- **Purpose:** Enables headset microphone capture via ADC2.
- **Important symbols/config:**  
  - `ADC2_MIXER Switch` -> `1`  
  - `ADC2 MUX` -> `INP2`  
  - `ADC2 Switch` -> `1`
- **Dependencies:** Valid `ADC2 MUX` enum value `INP2` must exist; capture topology must map headset mic to INP2.
- **Integration role:** Capture-path bring-up sequence for headphone mic device.
- **Risks:** Hardcoded mux source (`INP2`) can be board-variant sensitive; wrong pin mapping yields silent or wrong-source capture.
- **Study notes:** Explicit source selection is the key functional step beyond simple switch enables.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/pm4125/LineoutDisableSeq.conf`

- **Purpose:** Disables line-out-related playback routing.
- **Important symbols/config:**  
  - `HPHL Switch` -> `0`  
  - `HPHL_RDAC Switch` -> `0`  
  - `LO_RDAC Switch` -> `0`
- **Dependencies:** Depends on lineout using left headphone/RDAC-related controls in this codec topology.
- **Integration role:** Lineout path shutdown in PM4125 UCM.
- **Risks:** Only left-channel-style controls are present (`HPHL`, not `HPHR`), so this may represent mono/left-biased hardware path; mistaken assumptions about stereo lineout could cause channel issues.
- **Study notes:** Sequence suggests lineout is tied to specific DAC leg rather than a fully independent stereo pair.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/pm4125/LineoutEnableSeq.conf`

- **Purpose:** Enables line-out playback route.
- **Important symbols/config:**  
  - `HPHL Switch` -> `1`  
  - `HPHL_RDAC Switch` -> `1`  
  - `LO_RDAC Switch` -> `1`
- **Dependencies:** Same control-name dependency; expects LO path gated by RDAC and HPHL controls.
- **Integration role:** Activation sequence for lineout use case in UCM device definitions.
- **Risks:** If lineout requires additional gain/mux controls not set here, route may be incomplete on some boards.
- **Study notes:** Perfectly symmetric with corresponding disable sequence; narrow scope indicates this file likely composes with other shared init steps elsewhere.

