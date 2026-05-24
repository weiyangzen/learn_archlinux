# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/da7213/HeadphoneMic2DisableSeq.conf

Source group: `group-023075-3347b091ef8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/da7213/HeadphoneDisableSeq.conf`

- **Purpose:** Power down/mute headphone playback path for DA7213 by disabling DAC-to-mixout routes and headphone output switch.
- **Important symbols/config:**  
  `Mixout Left DAC Left Switch=off`, `Mixout Right DAC Right Switch=off`, `Headphone Switch=off`.
- **Dependencies:** ALSA UCM sequence execution plus DA7213 kernel control names exposed via ALSA kcontrols.
- **Integration role:** Likely referenced by a UCM verb/device transition when headphone output is deselected or suspended.
- **Risks:** If other paths share these mixout routes, this may unintentionally mute broader playback; no ramp-down/zero-cross handling here.
- **Study notes:** Verify ordering against pop-noise behavior (route-off before output-off may or may not be optimal per codec behavior).

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/da7213/HeadphoneEnableSeq.conf`

- **Purpose:** Enable headphone playback signal chain and set a default headphone gain.
- **Important symbols/config:**  
  `Mixout Left DAC Left Switch=on`, `Mixout Right DAC Right Switch=on`, `Headphone Switch=on`, `Headphone Volume=84`.
- **Dependencies:** Same ALSA UCM + DA7213 kcontrol namespace; volume scale depends on driver-defined range.
- **Integration role:** Activation sequence for headphone playback endpoint in this codec profile.
- **Risks:** Hardcoded volume `84` may be too loud/too quiet across platforms; enabling switch before gain sanity checks can cause user-experience issues.
- **Study notes:** Confirm `Headphone Volume` range mapping (raw steps vs dB) and whether policy layer should override this default.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/da7213/HeadphoneMic2DisableSeq.conf`

- **Purpose:** Tear down Mic 2 analog capture path into ADC.
- **Important symbols/config:**  
  Disables `Mic 2 Switch`, both `Mixin * Mic 2 Switch`, `Mixin PGA Switch`, and `ADC Switch`.
- **Dependencies:** DA7213 capture-path controls must exist and be writable in current power state.
- **Integration role:** Used when stopping capture from Mic 2 (likely headset mic path), reducing power and preventing unintended capture.
- **Risks:** Global `ADC Switch=off` could impact other concurrent capture routes if shared.
- **Study notes:** Check whether per-channel ADC gating exists; current sequence assumes symmetric full shutdown.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/da7213/HeadphoneMic2EnableSeq.conf`

- **Purpose:** Configure and enable Mic 2 analog capture route to DAI left/right channels.
- **Important symbols/config:**  
  `DMIC Switch=off` (forces analog source), `Mic 2 Amp Source MUX=MIC_P`, enable Mic2/mixins/PGA/ADC, set `Mic 2 Volume=4`, `Mixin PGA Volume=10,10`, route `DAI Left Source MUX=ADC Left`, `DAI Right Source MUX=ADC Right`.
- **Dependencies:** Correct mux enums (`MIC_P`, `ADC Left/Right`) must match driver strings; relies on ADC path and DAI source controls.
- **Integration role:** Main bring-up sequence for headset/analog mic capture path in this codec profile.
- **Risks:** Forcing `DMIC Switch=off` can break digital-mic scenarios; fixed gain values may clip or underdrive depending on hardware mic bias/sensitivity.
- **Study notes:** Validate gain staging end-to-end (Mic2 preamp + PGA + ADC) and confirm no conflict with other active capture verbs.

## `sources/multimedia/alsa-ucm-conf/ucm2/codecs/da7213/init.conf`

- **Purpose:** Codec boot-time safe baseline: disable DMIC and headphone playback path, set headphone volume to zero.
- **Important symbols/config:**  
  Boot sequence sets `DMIC Switch=off`, `Headphone Volume=0`, `Headphone Switch=off`, both mixout DAC switches `off`.
- **Dependencies:** Executed by UCM initialization flow for this codec; assumes these controls are present at boot.
- **Integration role:** Establishes deterministic startup state before any verb/device-specific enable sequence runs.
- **Risks:** Global `DMIC Switch=off` may surprise platforms expecting digital mic default; startup defaults may briefly diverge from policy daemon expectations.
- **Study notes:** Good defensive baseline for pop/misroute prevention; confirm higher-level profile explicitly re-enables required paths for each use case.

