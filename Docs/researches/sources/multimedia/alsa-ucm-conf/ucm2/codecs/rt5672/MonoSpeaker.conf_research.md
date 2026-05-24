# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt5672/MonoSpeaker.conf

Source group: `group-023092-fb4721f82ec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `DMIC1.conf` — `SectionDevice."Mic1"`
- **Purpose:** Defines the internal digital mic route using DMIC1 for RT5672 UCM2 capture.
- **Important symbols/config:**
  - `ConflictingDevice`: `Mic2`, `Headset` (mutual exclusion among capture sources).
  - `EnableSequence`: turns on `Int Mic Switch`, selects `Stereo1 DMIC Mux=DMIC1`, routes ADC2-from-DMIC into STO1 ADC mix L/R.
  - `DisableSequence`: cleanly disables internal-mic/ADC2 mix path.
  - `Value`: `CapturePriority 100`, `CapturePCM "hw:${CardId}"`, mixer anchored to `ADC` with `ADC Capture Volume/Switch`.
- **Dependencies:** ALSA UCM runtime, RT5672 kernel controls matching exact `cset` names, card variable `${CardId}`.
- **Integration role:** One selectable capture endpoint in the codec profile; lower priority than `Mic2`/`Headset`.
- **Risks:** Breaks if control names differ by kernel/board; priority may cause it to lose default selection; DMIC gain relies on shared ADC digital gain only.
- **Study notes:** Compare with `DMIC2.conf`; only mux target and priority differ.

### `DMIC2.conf` — `SectionDevice."Mic2"`
- **Purpose:** Same as Mic1, but routes internal digital mic via DMIC2 input.
- **Important symbols/config:**
  - `ConflictingDevice`: `Mic1`, `Headset`.
  - `EnableSequence`: identical pattern, but `Stereo1 DMIC Mux=DMIC2`.
  - `Value`: `CapturePriority 200` (higher than Mic1), same PCM/mixer mapping.
- **Dependencies:** Same ALSA/UCM/driver control-name dependency set as Mic1.
- **Integration role:** Alternate internal mic endpoint, likely preferred over Mic1 due to priority.
- **Risks:** Priority asymmetry can mask Mic1 in auto/default selection; same fragility on mixer-control naming.
- **Study notes:** Useful for boards with two DMIC data lines; confirms topology flexibility via single mux switch.

### `EnableSeq.conf` — profile-level `EnableSequence`
- **Purpose:** Initializes baseline playback/capture routing and sane defaults when the verb/profile is enabled.
- **Important symbols/config:**
  - Playback core path: `DAC1 L/R Mux`, `DAC1 MIX*`, `Stereo DAC MIX*` set to IF1 DAC stereo routing.
  - Output prep: speaker path via `PDM1 L/R Mux`, headphone path via `HPOVOL` and `HPO MIX`.
  - Capture defaults: `ADC Capture Volume=79` (~+12dB per comments), `ADC Capture Switch=on`, `STO1 ADC Boost Gain=0`, `IN1 Boost Volume=1` (+20dB first step).
  - Safety baseline: explicitly disables all endpoint switches/mixes (`Ext Spk`, `Headphone`, `Int Mic`, `Headset Mic`, ADC mix legs, RECMIX boosts).
- **Dependencies:** Correct RT5672 control map; assumes IF1/I2S1 playback topology.
- **Integration role:** Shared base state used before per-device `EnableSequence` toggles activate a concrete endpoint.
- **Risks:** Hardcoded gains may clip/noise on some hardware; comments indicate intentional “soft mic” compensation but not adaptive.
- **Study notes:** This file is the state-reset contract; device files depend on these defaults being known and deterministic.

### `HeadPhones.conf` — `SectionDevice."Headphones"`
- **Purpose:** Defines headphone playback endpoint and jack-aware control binding.
- **Important symbols/config:**
  - `ConflictingDevice`: `Speaker1`, `Speaker2`.
  - `Enable/Disable`: toggles `Headphone Switch`.
  - `Value`: `PlaybackPriority 300`, `JackControl "Headphone Jack"`, mixer `HP`, master `DAC1`, volume `HP Playback Volume`.
- **Dependencies:** Headphone jack detection control must exist; HP and DAC1 mixer controls must match driver.
- **Integration role:** Highest-priority playback sink among listed outputs; likely preferred when jack state is present.
- **Risks:** If `JackControl` is missing/misnamed, policy routing may degrade; conflict policy can force speaker shutdown on activation.
- **Study notes:** Minimal sequence implies heavy lifting is already in `EnableSeq.conf`.

### `HeadsetMic.conf` — `SectionDevice."Headset"`
- **Purpose:** Defines analog headset microphone capture path (IN1/boost/RECMIX/ADC1 route).
- **Important symbols/config:**
  - `ConflictingDevice`: `Mic1`, `Mic2`.
  - `EnableSequence`: enables `Headset Mic Switch`, `RECMIXL/R BST1`, and `Sto1 ADC MIXL/R ADC1`.
  - `Value`: `CapturePriority 300`, `JackControl "Headset Mic Jack"`, `CaptureMixerElem "IN1 Boost"`, `CaptureMasterElem "ADC"`, volume via `IN1 Boost Volume`.
- **Dependencies:** Jack detect and BST1/ADC1 path controls in driver.
- **Integration role:** Highest-priority capture endpoint, intended to supersede internal mics when headset mic is used.
- **Risks:** Fixed 20dB baseline boost (from global enable file) plus user boost can raise noise/clipping risk.
- **Study notes:** Complements DMIC routes by using ADC1 + analog boost path, not ADC2 DMIC path.

### `MonoSpeaker.conf` — `SectionDevice."Speaker2"`
- **Purpose:** Defines mono speaker mode by downmixing/right-channel behavior before enabling external speaker.
- **Important symbols/config:**
  - `ConflictingDevice`: `Speaker1`, `Headphones`.
  - `EnableSequence`: disables `Stereo DAC MIXR DAC R1`, enables `Stereo DAC MIXL DAC R1` (route R into L path), then `Ext Spk Switch on`.
  - `DisableSequence`: restores stereo mix defaults and disables speaker.
  - `Value`: `PlaybackPriority 100`, mixer uses `DAC1` master controls.
- **Dependencies:** Assumes these stereo DAC mix switches exist and can be toggled live.
- **Integration role:** Optional low-priority mono output profile for single-speaker hardware variants.
- **Risks:** Channel remap assumptions may be board-specific; incorrect restore sequencing could leave playback matrix altered.
- **Study notes:** Restoration logic is explicit, which reduces persistent state leakage across endpoint switches.

### `Speaker.conf` — `SectionDevice."Speaker1"`
- **Purpose:** Standard stereo speaker playback endpoint.
- **Important symbols/config:**
  - `ConflictingDevice`: `Speaker2`, `Headphones`.
  - `Enable/Disable`: toggles `Ext Spk Switch`.
  - `Value`: `PlaybackPriority 200`, uses `DAC1` playback volume/switch as effective control.
- **Dependencies:** External speaker switch and DAC1 controls must map correctly.
- **Integration role:** Default speaker sink between mono mode (lower priority) and headphones (higher priority).
- **Risks:** No dedicated analog speaker-volume control in path; all gain rides on shared DAC1 master, affecting other outputs depending on policy.
- **Study notes:** Simple endpoint by design; relies on baseline stereo routing configured in `EnableSeq.conf`.

