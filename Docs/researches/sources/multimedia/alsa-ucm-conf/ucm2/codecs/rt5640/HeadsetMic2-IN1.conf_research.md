# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/HeadsetMic2-IN1.conf

Source group: `group-023089-848fa0084d78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/DigitalMics.conf`
- **Purpose:** Defines `SectionDevice."Mic"` for internal digital mic (DMIC/ADC2) capture path.
- **Important symbols/config:** `If.have-headset` checks `${var:HaveHeadsetMic}` and marks `"Headset"` as conflicting when present; `EnableSequence` sets `Stereo ADC2 Mux` from `${var:StereoADC2Mux}` and enables ADC2 mix switches; `DisableSequence` clears those switches.
- **Dependencies:** UCM vars `${CardId}`, `${var:HaveAif}`, `${var:HaveHeadsetMic}`, `${var:StereoADC2Mux}`; RT5640 mixer controls (`Stereo/Mono ADC*`).
- **Integration role:** Provides internal-mic capture endpoint with `CapturePriority 100`, selecting capture control set by AIF (`ADC*` for AIF1, `Mono ADC*` for AIF2).
- **Risks:** Wrong `StereoADC2Mux` or `HaveAif` value can route silence; shared ADC mix controls can conflict with other capture devices if sequencing is incomplete.
- **Study notes:** Compare with analog internal-mic files (`IN1-InternalMic.conf`, `IN3-InternalMic.conf`) to understand ADC1 vs ADC2 pathing.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/EnableSeq.conf`
- **Purpose:** Global codec bring-up baseline (`EnableSequence`) for RT5640 playback/capture routing and default levels.
- **Important symbols/config:** Enables DAC/OUT/SPK mix paths; sets `SDI select`/`DAI select` to `0`; enables `DAC2 Playback Switch`; configures ADC muxes and capture switches; sets capture volumes to `71`; sets `ADC Boost Gain` to `0`; sets `IN1/IN2/IN3 Boost`; explicitly turns many route switches off; sets initial HP/Speaker playback volumes.
- **Dependencies:** RT5640 control names and AIF topology; comment notes AIF swap (`SDI/DAI = 1`) requires SSP0 firmware support.
- **Integration role:** Establishes clean initial state so per-device `EnableSequence` blocks can safely toggle only needed controls.
- **Risks:** Hardcoded gains/volumes may be noisy or clip on some boards; wrong DAI/SDI setting can break audio links; default-off playback requires later device activation to hear output.
- **Study notes:** This file is the state-reset anchor; device files rely on these switches starting from known OFF/ON defaults.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/HeadPhones.conf`
- **Purpose:** Defines primary headphone playback device.
- **Important symbols/config:** Conditional conflict with `"Speaker"` when `${var:HaveSpeaker}` exists; enables `HPO MIX HPVOL`, `HP Channel Switch`, `HP L/R Playback Switch`; `PlaybackPriority 300`; `JackControl "Headphone Jack"`; `PlaybackMixerElem "HP"` + `HP Playback Volume`; AIF-dependent `PlaybackMasterElem` (`DAC1`/`DAC2`).
- **Dependencies:** `${CardId}`, `${var:HaveAif}`, `${var:HaveSpeaker}`, RT5640 HP controls.
- **Integration role:** Main jack-based headphone sink with higher priority than speakers.
- **Risks:** If jack control naming differs on a platform, auto-selection may fail; AIF mismatch can point volume/master to wrong path.
- **Study notes:** Priority and conflicts govern arbitration with `Speaker.conf` and `HeadPhones2.conf`.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/HeadPhones2.conf`
- **Purpose:** Defines second headphone/line-out path using external headphone amp.
- **Important symbols/config:** Always conflicts with `"Speaker"` and `"Headphones"`; enables `LOUT MIX OUTVOL L/R` + `OUT Channel Switch`; `PlaybackPriority 400`; `JackControl "Line Out Jack"`; mixer/volume on `OUT`; AIF-dependent master (`DAC1`/`DAC2`).
- **Dependencies:** `${CardId}`, `${var:HaveAif}`, line-out and OUT mixer controls.
- **Integration role:** Alternate, highest-priority personal-output endpoint for dual-jack designs.
- **Risks:** Strong conflict policy can preempt normal headphone/speaker routes; external amp assumptions may not hold on all boards.
- **Study notes:** Distinct from `HeadPhones.conf` by OUT/LOUT control domain and jack identity.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/HeadsetMic.conf`
- **Purpose:** Defines headset microphone capture (IN2/BST2 path).
- **Important symbols/config:** Conditional conflict with internal `"Mic"` via `${var:HaveInternalMic}`; enables `RECMIX* BST2` and ADC1 stereo/mono mix switches; disables them in reverse; `CapturePriority 200`; `JackControl "Headset Mic Jack"`; capture volume on `IN2 Boost`; AIF-dependent `CaptureMasterElem` (`ADC`/`Mono ADC`).
- **Dependencies:** `${CardId}`, `${var:HaveAif}`, `${var:HaveInternalMic}`, BST2/ADC1 controls.
- **Integration role:** External mic endpoint favored over internal mics due to higher capture priority.
- **Risks:** Concurrent use with internal mic is blocked by conflict logic; wrong boost defaults can saturate loud headset mics.
- **Study notes:** Uses ADC1 mixing, unlike `DigitalMics.conf` which uses ADC2/DMIC path.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/HeadsetMic2-IN1.conf`
- **Purpose:** Defines second headset mic input mapped to IN1/BST1.
- **Important symbols/config:** Conflicts with `"Mic"` and `"Headset"`; enables `RECMIX* BST1` and ADC1 stereo/mono mix switches; `CapturePriority 300`; `JackControl "Headset Mic 2 Jack"`; capture on `IN1 Boost`; AIF-based master selection.
- **Dependencies:** `${CardId}`, `${var:HaveAif}`, BST1/ADC1 controls.
- **Integration role:** Alternate external mic route for dual-mic-jack hardware; higher priority than primary headset mic and internal mic.
- **Risks:** Aggressive conflicts may disable expected fallback paths; IN1 gain may need board-specific tuning.
- **Study notes:** Structurally mirrors `HeadsetMic.conf` but swaps BST source and jack identity.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/IN1-InternalMic.conf`
- **Purpose:** Defines internal analog mic on IN1.
- **Important symbols/config:** Conditional conflict with `"Headset"` via `${var:HaveHeadsetMic}`; enables `RECMIX* BST1` + ADC1 stereo/mono mix; `CapturePriority 100`; capture mixer/volume `IN1 Boost`; AIF-dependent master (`ADC`/`Mono ADC`).
- **Dependencies:** `${CardId}`, `${var:HaveAif}`, `${var:HaveHeadsetMic}`, BST1/ADC1 controls.
- **Integration role:** Default low-priority internal-mic endpoint when no headset mic is active.
- **Risks:** Shared ADC1 switches overlap with headset mic paths, so sequencing correctness is critical.
- **Study notes:** One of two analog internal-mic variants (`IN1` vs `IN3`) chosen by board wiring.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/IN3-InternalMic.conf`
- **Purpose:** Defines internal analog mic on IN3.
- **Important symbols/config:** Same pattern as IN1 variant, but uses `RECMIX* BST3` and `IN3 Boost`; `CapturePriority 100`; AIF-gated master selection.
- **Dependencies:** `${CardId}`, `${var:HaveAif}`, `${var:HaveHeadsetMic}`, BST3/ADC1 controls.
- **Integration role:** Internal-mic endpoint for boards wiring internal mic to IN3 instead of IN1.
- **Risks:** If board wiring or jack-detect vars are wrong, mic selection/conflicts can be inverted.
- **Study notes:** Functionally equivalent to IN1 file except preamp source and gain control name.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/MonoSpeaker.conf`
- **Purpose:** Defines mono speaker playback mapping.
- **Important symbols/config:** Conflicts with `"Headphones"`; enables `SPOL MIX SPKVOL L` and (for mono fold) `SPOL MIX SPKVOL R`; enables speaker channel and L/R playback switches; `PlaybackPriority 100`; mixer `Speaker`, volume `Speaker Playback Volume`; AIF-based DAC master.
- **Dependencies:** `${CardId}`, `${var:HaveAif}`, SPOL/SPKVOL/speaker switch controls.
- **Integration role:** Mono output profile that folds right content into left speaker path.
- **Risks:** Channel fold configuration is easy to mis-set; disable sequence does not explicitly undo SPOL mix bits (relies on baseline/init behavior).
- **Study notes:** Compare with `Speaker.conf`, which explicitly disables the mono fold-back bit.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/Speaker.conf`
- **Purpose:** Defines stereo speaker playback.
- **Important symbols/config:** Conflicts with `"Headphones"`; enables `SPOL MIX SPKVOL L` and `SPOR MIX SPKVOL R`; explicitly turns `SPOL MIX SPKVOL R` off to undo mono routing; enables speaker channel and playback switches; `PlaybackPriority 100`; AIF-gated `PlaybackMasterElem`.
- **Dependencies:** `${CardId}`, `${var:HaveAif}`, speaker mix controls.
- **Integration role:** Standard speaker endpoint for stereo-capable designs.
- **Risks:** Assumes mono profile may have been active earlier; explicit undo helps but state coupling remains.
- **Study notes:** Intentional counteraction of mono mix is the key differentiator from `MonoSpeaker.conf`.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5640/init.conf`
- **Purpose:** ALSA control-name remap layer (`LibraryConfig.remap.Config`) for clearer/more-consistent mixer naming.
- **Important symbols/config:** Renames boost controls to `* Capture Volume`; renames headphone/speaker DAPM pin switches to avoid grouping collisions with playback volume controls; maps `HP Channel Switch` -> `Headphone Playback Switch` and `Speaker Channel Switch` -> `Speaker Playback Switch`.
- **Dependencies:** ALSA remap support and exact original control names exported by codec driver.
- **Integration role:** Normalizes UX/control surface so UCM UI and mixer grouping behave predictably.
- **Risks:** If kernel control names change, remap rules can become stale and break expected control discovery.
- **Study notes:** This is metadata-level integration glue, not signal routing; it affects how controls are presented/selected.

