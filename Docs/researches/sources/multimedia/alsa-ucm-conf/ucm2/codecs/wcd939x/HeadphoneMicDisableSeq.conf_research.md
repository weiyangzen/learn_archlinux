# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/HeadphoneMicDisableSeq.conf

Source group: `group-023108-36420c4eb171`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/AnalogMic1EnableSeq.conf`
- **Purpose:** Enables analog microphone path using `AMIC1` on ADC1/TX0.
- **Important symbols/config:** `ADC1_MIXER Switch=1`, `ADC1 MUX=CH1_AMIC1`, `ADC1 Switch=1`, `ADC1 Volume=10`, `TX0 MODE=ADC_ULP`.
- **Dependencies:** ALSA UCM `EnableSequence` execution and presence of matching mixer controls exposed by the WCD939x driver.
- **Integration role:** One selectable capture-route fragment for devices wiring mic input to AMIC1.
- **Risks:** Fixed gain (`10`) may clip or under-drive depending on board acoustics; assumes `ADC_ULP` is valid/power-appropriate for the target.
- **Study notes:** Same structure as other `AnalogMic*EnableSeq` files; only MUX target changes.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/AnalogMic3EnableSeq.conf`
- **Purpose:** Enables analog mic capture via `AMIC3` through ADC1/TX0.
- **Important symbols/config:** Identical to Mic1 variant except `ADC1 MUX=CH1_AMIC3`.
- **Dependencies:** Control names and enum value `CH1_AMIC3` must exist in codec mixer map.
- **Integration role:** Alternate board-routing profile when physical mic is on AMIC3.
- **Risks:** Route mismatch causes silence even if sequence succeeds.
- **Study notes:** Confirms route abstraction is achieved by tiny per-input sequence files.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/AnalogMic4EnableSeq.conf`
- **Purpose:** Enables ADC1 capture path for `AMIC4`.
- **Important symbols/config:** `ADC1 MUX=CH1_AMIC4` with same mixer/power pattern as other analog mic enables.
- **Dependencies:** WCD939x control enum for `CH1_AMIC4`.
- **Integration role:** Board-specific mic selection option in UCM verb/device graph.
- **Risks:** Shared ADC1 path means conflicting use with other ADC1 routes if sequencing is not serialized.
- **Study notes:** Repetition suggests template-able config pattern.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/AnalogMic5EnableSeq.conf`
- **Purpose:** Enables analog mic source `AMIC5` on ADC1/TX0.
- **Important symbols/config:** `ADC1 MUX=CH1_AMIC5`; `TX0 MODE=ADC_ULP`; volume set to `10`.
- **Dependencies:** Driver must publish `CH1_AMIC5` in `ADC1 MUX`.
- **Integration role:** Additional hardware input mapping for platforms with AMIC5 wired.
- **Risks:** Hardcoded tuning values may not match all product SKUs using this codec family.
- **Study notes:** Functionally same state machine as Mic1/3/4, only endpoint differs.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/AnalogMicDisableSeq.conf`
- **Purpose:** Tears down ADC1 analog mic path.
- **Important symbols/config:** Disables mixer and switch, sets `ADC1 MUX=CH1_AMIC_DISABLE`.
- **Dependencies:** Disable enum must be supported by mixer control.
- **Integration role:** Common shutdown counterpart for all ADC1 analog mic enable sequences.
- **Risks:** Does not reset `ADC1 Volume` or `TX0 MODE`; later routes inherit prior values unless explicitly set.
- **Study notes:** Minimal disable sequence; state persistence is intentional or an omission to verify.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/DefaultEnableSeq.conf`
- **Purpose:** Applies default headphone output gain baseline.
- **Important symbols/config:** `HPHR Volume=20`, `HPHL Volume=20`.
- **Dependencies:** Stereo headphone volume controls must exist (later remapped in `init.conf`).
- **Integration role:** Early/common output tuning likely executed in default path activation.
- **Risks:** Fixed loudness may be too high for some hardware/load.
- **Study notes:** Symmetric L/R setup; complements `init.conf` stereo remap strategy.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/HeadphoneDisableSeq.conf`
- **Purpose:** Fully powers down headphone playback chain.
- **Important symbols/config:** Turns off RDAC, companders, output switches, `CLSH`, and sets `RX HPH Mode=CLS_H_INVALID`.
- **Dependencies:** Multiple interdependent power/control blocks in codec headphone path.
- **Integration role:** Safe teardown for headphone device/profile deactivation.
- **Risks:** Ordering may matter on some silicon revisions; invalid mode enum must be accepted.
- **Study notes:** Broad shutdown indicates explicit power-management intent, not just mute.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/HeadphoneEnableSeq.conf`
- **Purpose:** Brings up full headphone playback path.
- **Important symbols/config:** Enables RDAC, companders, HPH switches, `CLSH`, and sets `RX HPH Mode=CLS_H_LOHIFI`.
- **Dependencies:** Same controls as disable sequence; expects valid low-hi-fi class-H mode enum.
- **Integration role:** Primary headphone output activation fragment.
- **Risks:** Enabling many blocks may increase pop/noise risk if external sequencing (PA bias/ramp) is missing elsewhere.
- **Study notes:** Symmetric L/R configuration with explicit class-H mode selection.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/HeadphoneMicDisableSeq.conf`
- **Purpose:** Disables headset microphone capture path (ADC2) and MBHC feature switch.
- **Important symbols/config:** `MBHC Switch=0`, `ADC2_MIXER Switch=0`, `ADC2 MUX=CH2_AMIC_DISABLE`, `ADC2 Switch=0`.
- **Dependencies:** MBHC and ADC2 controls from codec/SoC audio stack.
- **Integration role:** Shutdown sequence paired with headphone-jack mic enable path.
- **Risks:** Leaves `ADC2 Volume`/`TX1 MODE` unchanged, so stale parameters can carry over.
- **Study notes:** MBHC toggling is bundled with audio-route disable, implying coupling between jack detection and mic path in this profile.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/HeadphoneMicEnableSeq.conf`
- **Purpose:** Enables headset mic capture via ADC2 and activates MBHC.
- **Important symbols/config:** `ADC2 MUX=CH2_AMIC2`, `ADC2 Volume=10`, `TX1 MODE=ADC_LP`, `MBHC Switch=1`.
- **Dependencies:** ADC2 path, TX1 mode control, and MBHC support.
- **Integration role:** Headphone-jack microphone route activation, distinct from ADC1 analog mic routes.
- **Risks:** LP mode and gain are fixed; may trade quality/latency/power in ways not ideal for all products.
- **Study notes:** Uses `TX1`/`ADC2` lane, separating headset mic from primary ADC1 capture lanes.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd939x/init.conf`
- **Purpose:** Codec initialization defaults plus control remapping metadata.
- **Important symbols/config:** `BootSequence` sets `ADC1 Volume=12`, `ADC2 Volume=12`; `LibraryConfig.remap.Config` merges mono `HPHL/HPHR Volume` into synthetic stereo `HP Volume`.
- **Dependencies:** ALSA UCM2 library remap feature and exact control-name matching.
- **Integration role:** Establishes baseline capture gain at boot and improves UX by exposing a combined headphone volume control.
- **Risks:** Boot gain differs from route gain (`12` vs `10` in enable sequences), creating state-dependent behavior; remap failure would expose separate channel controls only.
- **Study notes:** Key file for global policy: default gain and mixer control abstraction for higher layers.

