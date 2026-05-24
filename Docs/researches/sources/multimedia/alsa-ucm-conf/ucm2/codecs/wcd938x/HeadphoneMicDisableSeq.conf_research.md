# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/HeadphoneMicDisableSeq.conf

Source group: `group-023107-c72752027c35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/AnalogMic1DisableSeq.conf`
- **Purpose:** Tears down Analog Mic 1 capture path (Input1 via ADC1).
- **Key symbols/config:** `ADC1_MIXER Switch=0`, `ADC1 Switch=0`, `TX0 MODE=ADC_INVALID`.
- **Dependencies:** ALSA kcontrols exposed by the WCD938x codec driver (`ADC1_*`, `TX0 MODE`).
- **Integration role:** Used by UCM capture path disable flow to stop routing and invalidate TX slot.
- **Risks:** If paired enable path is not used consistently, TX0 can be left invalid/active unexpectedly.
- **Study notes:** No MUX reset here; assumes routing selection is either static or handled elsewhere.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/AnalogMic1EnableSeq.conf`
- **Purpose:** Brings up Analog Mic 1 capture path (Input1 via ADC1).
- **Key symbols/config:** `ADC1_MIXER Switch=1`, `ADC1 Switch=1`, `TX0 MODE=ADC_NORMAL`.
- **Dependencies:** Same ADC1/TX0 controls must exist and accept enum values shown.
- **Integration role:** UCM enable sequence for a primary analog mic capture route.
- **Risks:** Missing explicit input MUX selection may fail on boards needing non-default ADC1 source.
- **Study notes:** Clean mirror of disable sequence; minimal and deterministic.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/AnalogMic5DisableSeq.conf`
- **Purpose:** Disables Analog Mic 5 capture path (Input5 via ADC4).
- **Key symbols/config:** `ADC4_MIXER Switch=0`, `ADC4 Switch=0`, `TX3 MODE=ADC_INVALID`.
- **Dependencies:** WCD938x controls for ADC4 and TX3.
- **Integration role:** Capture teardown for the ADC4/TX3 route.
- **Risks:** If another use case shares TX3, invalidating TX3 here can impact concurrent capture paths.
- **Study notes:** Symmetric with enable file except MUX fields are only set during enable.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/AnalogMic5EnableSeq.conf`
- **Purpose:** Enables Analog Mic 5 path through ADC4.
- **Key symbols/config:** `ADC4_MIXER Switch=1`, `HDR34 MUX=NO_HDR34`, `ADC4 MUX=INP5`, `ADC4 Switch=1`, `TX3 MODE=ADC_NORMAL`.
- **Dependencies:** Requires HDR34 and ADC4 MUX enums to match driver naming.
- **Integration role:** Full route setup (source select + activation + TX mode) for ADC4 capture.
- **Risks:** Enum name drift in driver/firmware (`NO_HDR34`, `INP5`) would break sequence at runtime.
- **Study notes:** More explicit than AnalogMic1; this path encodes input selection in sequence.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/HeadphoneABEnableSeq.conf`
- **Purpose:** Enables headphone playback with AB-mode variant intended to avoid distortion on some WCD9385 laptops.
- **Key symbols/config:** Enables `HPHL_RDAC/HPHR_RDAC`, `HPHL/HPHR`, disables `HP*_COMP`, enables `CLSH` + `LO`, sets `RX HPH Mode=CLS_AB_LOHIFI`.
- **Dependencies:** Playback kcontrols and `RX HPH Mode` enum support for `CLS_AB_LOHIFI`.
- **Integration role:** Board-specific or profile-specific headphone bring-up sequence.
- **Risks:** Wrong HPH mode selection can cause audible distortion or power/thermal side effects.
- **Study notes:** In-file comment documents hardware-specific rationale; this is a key divergence from generic headphone enable.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/HeadphoneDisableSeq.conf`
- **Purpose:** Shuts down headphone playback path.
- **Key symbols/config:** Clears RDAC/path switches, disables `CLSH` and `LO`, sets `RX HPH Mode=CLS_H_INVALID`.
- **Dependencies:** Matching playback controls and invalid mode enum.
- **Integration role:** Common teardown sequence for headphone playback.
- **Risks:** If teardown runs while stream still active, pop/click risk depends on driver sequencing safeguards.
- **Study notes:** Uses `CLS_H_INVALID` regardless of prior enable variant (normal vs AB), implying a shared safe-off state.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/HeadphoneEnableSeq.conf`
- **Purpose:** Standard headphone playback enable sequence.
- **Key symbols/config:** Same switch pattern as AB file, but `RX HPH Mode=CLS_H_LOHIFI`.
- **Dependencies:** Driver support for `CLS_H_LOHIFI` mode.
- **Integration role:** Default headphone bring-up path where AB-specific mode is not needed.
- **Risks:** On hardware needing AB mode, using this sequence can produce distortion (per sibling file comment).
- **Study notes:** Diff vs AB sequence is only HPH mode value; selection policy likely lives in higher-level UCM profile logic.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/HeadphoneMicDisableSeq.conf`
- **Purpose:** Disables headset microphone capture path.
- **Key symbols/config:** `ADC2_MIXER Switch=0`, `ADC2 Switch=0`, `TX1 MODE=ADC_INVALID`.
- **Dependencies:** ADC2/TX1 kcontrols exposed by codec driver.
- **Integration role:** Capture teardown for headset mic input.
- **Risks:** Shared TX1 usage across scenarios could be disrupted by unconditional invalidation.
- **Study notes:** Minimal disable counterpart to `HeadphoneMicEnableSeq.conf`.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/HeadphoneMicEnableSeq.conf`
- **Purpose:** Enables headset microphone input path via ADC2.
- **Key symbols/config:** `ADC2_MIXER Switch=1`, `HDR12 MUX=NO_HDR12`, `ADC2 MUX=INP2`, `ADC2 Switch=1`, `TX1 MODE=ADC_NORMAL`.
- **Dependencies:** HDR12/ADC2 MUX enum availability and TX1 mode enums.
- **Integration role:** Complete headset-mic route programming for capture use cases.
- **Risks:** Incorrect MUX enum mapping can silently route wrong source or fail activation.
- **Study notes:** Similar structure to AnalogMic5 enable: explicit MUX + TX mode.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd938x/init.conf`
- **Purpose:** Defines UCM library remap so two mono headphone volume controls appear as one stereo control.
- **Key symbols/config:** `LibraryConfig.remap.Config`, synthetic `"HP Volume"` mapped to `"HPHL Volume"` (`vindex.0`) and `"HPHR Volume"` (`vindex.1`).
- **Dependencies:** UCM remap feature in userspace (`alsa-ucm-conf`/libasound UCM handling) and presence of both underlying mono volume controls.
- **Integration role:** UX/control abstraction layer: clients can use a single stereo volume instead of channel-specific controls.
- **Risks:** If one channel control is missing/renamed, remap may partially break or expose inconsistent volume behavior.
- **Study notes:** This file is metadata/config remapping, not a runtime route sequence like the other files.

