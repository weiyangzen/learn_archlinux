# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/HeadphoneMicDisableSeq.conf

Source group: `group-023105-73e1afae5467`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/DefaultDisableSeq.conf`
- **Purpose:** Defines baseline teardown for WCD934x default path when a UCM use-case is disabled.
- **Important symbols/config:** `DisableSequence` with `cset` resets speaker-side RX mixers (`RX INT7_1/INT8_1 MIX1 INP0`), internal muxes (`RX INT1_2 MUX`, `RX INT2_2 MUX`), and TX source (`CDC_IF TX0 MUX`) to `ZERO`.
- **Dependencies:** Requires ALSA controls with exact names exported by the WCD934x codec driver; depends on UCM engine executing disable hooks.
- **Integration role:** Pairs with `DefaultEnableSeq.conf` to avoid stale routing between profile transitions.
- **Risks:** Control-name drift across kernel versions breaks sequence silently at runtime; incomplete reset can leak audio routes/pop noise.
- **Study notes:** `ZERO` is used as a “null route” sentinel across this codec’s UCM snippets.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/DefaultEnableSeq.conf`
- **Purpose:** Establishes default digital routing for playback/capture.
- **Important symbols/config:** Maps `SLIM RX0..3 MUX` to `AIF1_PB`/`AIF2_PB`; enables capture link via `AIF1_CAP Mixer SLIM TX0 = 1`; sets `CDC_IF TX0 MUX` to `DEC0`.
- **Dependencies:** Assumes SLIMbus + AIF endpoints are available and codec controls are present.
- **Integration role:** Base route used before endpoint-specific sequences (headphone/speaker/mic) layer on top.
- **Risks:** Wrong AIF mapping causes silent playback or wrong stream binding; missing `DEC0` route can break capture.
- **Study notes:** This file encodes the “digital fabric” while analog endpoint tuning is handled elsewhere.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/HeadphoneDisableSeq.conf`
- **Purpose:** Tears down headphone output signal chain.
- **Important symbols/config:** Disables companders (`COMP1/2`), clears RX input mixes, reverts DEM muxes to `NORMAL_DSM_OUT`, and sets `RX HPH Mode` to `CLS_H_INVALID`.
- **Dependencies:** Requires headphone-related RX/DEM/CLSH controls in codec driver.
- **Integration role:** Counterpart to headphone enable sequence; ensures safe power-down/state reset.
- **Risks:** Incorrect mode rollback may leave amplifier in invalid state or create artifacts on next enable.
- **Study notes:** Explicit `CLS_H_INVALID` indicates intentional full disable rather than fallback playback mode.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/HeadphoneEnableSeq.conf`
- **Purpose:** Activates headphone playback path with class-H/DSM processing.
- **Important symbols/config:** Enables `COMP1/2`; routes `RX INT1_1` from `RX2` and `RX INT2_1` from `RX3`; sets DEM muxes to `CLSH_DSM_OUT`; sets `RX HPH Mode` to `CLS_H_LOHIFI`.
- **Dependencies:** Requires RX2/RX3 upstream routing (from default sequence) and class-H controls support.
- **Integration role:** Endpoint-specific analog/processing enable on top of default digital routes.
- **Risks:** Route mismatch (`RX2/3` absent) yields no output; aggressive mode changes can cause pops without proper sequencing.
- **Study notes:** Naming suggests stereo headphone legs are driven by dedicated internal RX lanes.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/HeadphoneMicDisableSeq.conf`
- **Purpose:** Disables headset microphone capture path.
- **Important symbols/config:** Sets `AMIC MUX0` to `ZERO`; mutes `ADC2 Volume` to `0`.
- **Dependencies:** Depends on analog mic (`AMIC`) and ADC2 controls.
- **Integration role:** Clean shutdown for headset mic use-case; complements enable sequence and init volume defaults.
- **Risks:** If only mux is reset but gain elsewhere persists, noise paths may remain; here volume mute helps mitigate.
- **Study notes:** This disable path is minimal and focused on a single ADC lane.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/HeadphoneMicEnableSeq.conf`
- **Purpose:** Enables analog headset mic into ADC path.
- **Important symbols/config:** Routes `AMIC MUX0 -> ADC2` and `ADC MUX0 -> AMIC`.
- **Dependencies:** Assumes ADC2 gain/init is handled elsewhere (`init.conf` sets `ADC2 Volume`).
- **Integration role:** Capture-side activation used with headphone/headset profile.
- **Risks:** Missing explicit unmute/gain in this file means behavior relies on prior boot/init state.
- **Study notes:** Enable sequence configures topology, not level; gain policy is centralized in init.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/SpeakerDisableSeq.conf`
- **Purpose:** Shuts down speaker playback path.
- **Important symbols/config:** Disables `COMP7/8`; clears `RX INT7_1`/`RX INT8_1` mixer inputs to `ZERO`.
- **Dependencies:** Requires speaker compander and RX INT controls.
- **Integration role:** Reverses `SpeakerEnableSeq.conf` and prevents residual routing.
- **Risks:** If companders stay enabled unintentionally, power/noise penalties may occur.
- **Study notes:** Mirrors headphone pattern but uses speaker-specific RX lanes (`7/8`).

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/SpeakerEnableSeq.conf`
- **Purpose:** Activates speaker playback signal path.
- **Important symbols/config:** Enables `COMP7/8`; routes `RX INT7_1 <- RX0` and `RX INT8_1 <- RX1`.
- **Dependencies:** Assumes default digital route provides valid `RX0/RX1` playback streams.
- **Integration role:** Endpoint-specific speaker bring-up layered over default SLIM/AIF routing.
- **Risks:** Wrong RX lane mapping can swap/silence channels; absent sequencing delays (not shown) may impact click/pop behavior.
- **Study notes:** Distinct RX lane usage (`0/1` for speaker, `2/3` for headphone) implies parallel internal topology design.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wcd934x/init.conf`
- **Purpose:** Boot-time baseline levels and control remapping for user-facing mixer UX.
- **Important symbols/config:**  
  - `BootSequence` sets digital playback volumes (`RX1/2/7/8 = 80`) and mic gain baseline (`ADC2 Volume = 12`).  
  - `LibraryConfig.remap.Config` defines merged stereo controls:  
    - `HP Digital Volume` maps to `RX1` (L) + `RX2` (R) via `vindex`.  
    - `Speaker Digital Volume` maps to `RX7` (L) + `RX8` (R).
- **Dependencies:** Depends on ALSA UCM remap support and existing mono controls in codec driver.
- **Integration role:** Centralizes initial gain policy and presents cleaner logical controls to higher layers (e.g., mixers/UI).
- **Risks:** Boot gains may be too high/low for some hardware tuning; remap mismatches can desync channel controls.
- **Study notes:** This is the only file here defining both hardware init state and UX-oriented control abstraction.

