# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/DigitalMicDisableSeq.conf

Source group: `group-023090-02bd42501d55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [AnalogMic.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/AnalogMic.conf)
- **Purpose:** Defines UCM `SectionDevice."Mic"` for the internal **analog** microphone capture path.
- **Important symbols/config:** `CapturePriority 100`, `CapturePCM "hw:${CardId}"`; enables `Int Analog Mic Switch`, routes ADC1 into `Sto1 ADC MIX*` and `Mono ADC MIX*`, enables `RECMIX* BST2`.
- **Dependencies:** ALSA UCM2 parser, `${CardId}` substitution, and RT5645 kcontrols with exact names.
- **Integration role:** Device-level mic route used by higher-level profile/verb logic; explicitly disables ADC2 (digital mic path) while enabling ADC1 analog route.
- **Risks:** Control-name drift across kernel/board variants; simultaneous route conflicts if other mic sequences are active; missing disable can leave stale capture routing.
- **Study notes:** Verify with `amixer scontrols`/`amixer cget`; test `arecord` noise floor and channel mapping after toggling analog vs digital/headset mic.

### [DigitalMicDisableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/DigitalMicDisableSeq.conf)
- **Purpose:** Turns off digital mic (DMIC/ADC2) capture path.
- **Important symbols/config:** Disables `Sto1 ADC MIX* ADC2`, `Mono ADC MIX* ADC2`, and `Int Mic Switch`.
- **Dependencies:** Same RT5645 mixer controls must exist.
- **Integration role:** Cleanup counterpart to digital mic enable sequence; prevents ADC2 path from remaining active.
- **Risks:** If called without enabling alternate mic path, capture can go silent.
- **Study notes:** Check power/path teardown via `amixer cget` before/after disable.

### [DigitalMicEnableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/DigitalMicEnableSeq.conf)
- **Purpose:** Enables internal digital mic capture route.
- **Important symbols/config:** `Int Mic Switch on`; disables ADC1 mixes and enables ADC2 mixes for both stereo and mono ADC paths.
- **Dependencies:** RT5645 controls for ADC1/ADC2 matrix.
- **Integration role:** Enforces ADC2-only capture selection to avoid mixed analog/digital input paths.
- **Risks:** Wrong board wiring or control mapping causes silent/incorrect source capture.
- **Study notes:** Confirm expected source by recording and tapping analog vs digital mic physically.

### [DisableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/DisableSeq.conf)
- **Purpose:** Global shutdown sequence for playback and capture data paths.
- **Important symbols/config:** Disables output path (`codec_out1`, `media0_out`, gain switches) and input path (`pcm1_out`, `media_loop2_out`, `codec_in0`).
- **Dependencies:** Platform-specific controls (`media*`, `pcm*`, `codec_*`) likely from ASoC/SoF topology.
- **Integration role:** Power/path cleanup when leaving verb/device states.
- **Risks:** Highly platform-coupled names; missing controls can break transition logic or leave partial routes active.
- **Study notes:** Map these controls to topology graph to understand loopback/media pipeline directionality.

### [EnableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/EnableSeq.conf)
- **Purpose:** Global bring-up for playback/capture on RT5645 with tuned gains.
- **Important symbols/config:** DAC mux/routing for IF1+IF2, headphone/speaker mixer switches, input config (`Stereo1 DMIC Mux`, `Stereo1 ADC2 Mux`, `ADC Capture Switch`), fixed capture volumes (`ADC 55/63`, boost `0`, input `27/31`).
- **Dependencies:** Full RT5645 kcontrol set plus card topology exposing IF1/IF2 and mixer nodes.
- **Integration role:** Baseline codec route and levels that other per-device sequences (speaker/headphone/mic variants) build on.
- **Risks:** Hardcoded gains may be noisy or too quiet across boards; comments already note white-noise/crackling sensitivity.
- **Study notes:** Treat volume constants as board tuning knobs; validate with regression tests for noise, clipping, and mic intelligibility.

### [HSMicDisableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/HSMicDisableSeq.conf)
- **Purpose:** Disables headset microphone capture path.
- **Important symbols/config:** `Headset Mic Switch off`, `RECMIX* BST1 off`, `Sto1 ADC MIX* ADC1 off`.
- **Dependencies:** RT5645 BST1/front-end controls.
- **Integration role:** Tears down headset-specific analog input route.
- **Risks:** If other ADC1 consumers depend on same switches, disabling can affect them.
- **Study notes:** Check interaction with internal analog mic path (also ADC1-based) to avoid route contention.

### [HSMicEnableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/HSMicEnableSeq.conf)
- **Purpose:** Enables headset microphone capture.
- **Important symbols/config:** `Headset Mic Switch on`, enables `Sto1 ADC MIX* ADC1`, enables `RECMIX* BST1`.
- **Dependencies:** Board jack wiring and RT5645 BST1 path.
- **Integration role:** Selects external headset mic as ADC1 source path.
- **Risks:** No explicit ADC2 shutdown here; correctness depends on call order with digital-mic sequences.
- **Study notes:** Validate jack-detect policy in parent UCM to ensure proper automatic route switching.

### [HeadphonesEnableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/HeadphonesEnableSeq.conf)
- **Purpose:** Activates headphone output and disables speaker output.
- **Important symbols/config:** `Ext Spk Switch off`, `Speaker Channel Switch off`, `Headphone Switch on`, `Headphone Channel Switch on`, playback volume `25/39`.
- **Dependencies:** Proper remapped switch naming in init and matching codec controls.
- **Integration role:** Output-device selection sequence for private listening.
- **Risks:** Fixed volume may still be high/low on some hardware; crackling note indicates board variance.
- **Study notes:** Confirm pop/click behavior during transition; may need ramp/mute timing elsewhere.

### [SpeakerEnableSeq.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/SpeakerEnableSeq.conf)
- **Purpose:** Activates speaker output and disables headphone output.
- **Important symbols/config:** `Headphone* off`, `Ext Spk Switch on`, `Speaker Channel Switch on`, `Speaker Playback Volume 31`.
- **Dependencies:** Speaker path controls exposed by codec/card.
- **Integration role:** Complementary output-device selector to headphone enable sequence.
- **Risks:** Abrupt switching can cause artifacts; fixed gain might distort on small speakers.
- **Study notes:** Compare loudness/distortion across boards; may need per-machine override.

### [init.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5645/init.conf)
- **Purpose:** Defines control-name remapping aliases in `LibraryConfig.remap.Config`.
- **Important symbols/config:** Maps generic/legacy names (`IN1 Boost`, `Headphone Channel Switch`, etc.) to concrete capture/playback control names.
- **Dependencies:** ALSA UCM library remap support and existence of target control names.
- **Integration role:** Compatibility shim so other UCM snippets can use stable logical names across control naming differences.
- **Risks:** Incorrect remap silently points sequences to wrong controls; can break all downstream enable/disable snippets.
- **Study notes:** Audit remap targets first when debugging “sequence runs but no effect” issues.

