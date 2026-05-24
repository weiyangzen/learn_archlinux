# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/max98090/InternalMic.conf

Source group: `group-023079-a1e3279cdd39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/max98090/EnableSeq.conf`
- **Purpose**: Baseline codec bring-up sequence for MAX98090 use-cases; initializes playback/capture path defaults and gain/mux state.
- **Important symbols/config**
  - Output routing: enables `Left/Right Speaker Mixer ... DAC Switch`.
  - DSP/EQ defaults: disables `Digital EQ 3/5/7 Band Switch` and `Biquad Switch`; sets `Filter Mode` to `Music`.
  - Capture front-end defaults: `DMIC Mux=DMIC`, `MIC2 Mux=IN34`, MIC2/ADC boost and volume levels.
  - Output gain defaults: `Headphone Volume`, `Speaker Volume`, speaker mixer volumes.
  - Signal conditioning: `Playback Path DC Blocking=on`; `ADC Oversampling Rate=0`.
- **Dependencies**
  - Relies on ALSA control names existing exactly as written for this codec driver.
  - Later device files assume these baseline states (notably `DMIC Mux`, ADC mixer/gain context).
- **Integration role**: Common initialization layer that device-specific `EnableSequence`/`DisableSequence` files refine.
- **Risks**
  - Hardcoded gain values can cause low level, clipping, or mismatch across board designs.
  - Baseline `DMIC Mux=DMIC` can conflict with analog headset-mic expectations unless overridden.
- **Study notes**: Treat this as “global default policy”; compare with board-specific UCM profiles to see whether gains and filter defaults are tuned per hardware.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/max98090/Headphones.conf`
- **Purpose**: Defines playback device path for headphones.
- **Important symbols/config**
  - `SectionDevice."Headphones"` with `PlaybackPriority 200`, `PlaybackPCM "hw:${CardId}"`, `JackControl "Headphone Jack"`.
  - Conflict rule: `ConflictingDevice ["Speaker"]`.
  - Enable/disable toggles: `Headphone Left/Right Switch` and aggregate `Headphone Switch`.
- **Dependencies**
  - Depends on jack detection/control named `Headphone Jack`.
  - Depends on shared playback path already initialized (DAC/mixer in baseline sequence).
- **Integration role**: Higher-priority playback endpoint than speaker; selected when headphone path is active/available.
- **Risks**
  - If only some of the three headphone switches are effective on a platform, behavior may be inconsistent.
  - Missing/incorrect jack control name breaks auto-routing.
- **Study notes**: Priority `200` vs speaker `100` indicates intended preference order when both are candidates.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/max98090/HeadsetMic.conf`
- **Purpose**: Capture device definition for analog headset microphone on MIC2 path.
- **Important symbols/config**
  - `SectionDevice."Headset"` with `CapturePriority 200`, `CapturePCM`, `JackControl "Headset Mic Jack"`.
  - Conflict rule: `ConflictingDevice ["Mic"]` (internal mic).
  - Routing on enable: `Headset Mic Switch=on`, `DMIC Mux=ADC`, `Record Path DC Blocking=on`, enable left/right ADC MIC2 mixer switches.
  - Disable restores internal-mic-oriented defaults (`DMIC Mux=DMIC`, DC blocking off, ADC MIC2 switches off).
- **Dependencies**
  - Requires jack control `Headset Mic Jack`.
  - Requires MIC2/ADC controls and mixer switch names to match codec driver exports.
- **Integration role**: Overrides internal DMIC capture path when headset mic is chosen/present.
- **Risks**
  - State coupling with internal mic file via shared `DMIC Mux` and `Record Path DC Blocking`; ordering bugs could leave wrong capture source.
  - Aggressive toggling can produce pops/noise if transitions are not synchronized with stream state.
- **Study notes**: This file explicitly models analog-vs-digital mic source switching; it is the key source-selection logic in this set.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/max98090/InternalMic.conf`
- **Purpose**: Capture device definition for internal digital microphone (DMIC).
- **Important symbols/config**
  - `SectionDevice."Mic"` with `CapturePriority 100`, `CapturePCM`.
  - Conflict rule: `ConflictingDevice ["Headset"]`.
  - Enable: `Int Mic Switch=on`, `DMIC Mux=DMIC`, `Record Path DC Blocking=off`.
  - Disable: inverse settings (`DMIC Mux=ADC`, DC blocking on).
- **Dependencies**
  - Depends on `Int Mic Switch` and `DMIC Mux` controls being available.
  - Interacts directly with headset mic profile through conflicting-device and opposite mux policy.
- **Integration role**: Default/lower-priority capture endpoint when headset mic is not active.
- **Risks**
  - `Record Path DC Blocking` policy is opposite to headset path; transition mistakes can affect low-frequency response or introduce artifacts.
  - Lower priority means it may never be selected if jack state handling is noisy/misreported.
- **Study notes**: Priority asymmetry (`100` vs headset `200`) plus conflict pair enforces “prefer headset mic when present.”

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/max98090/Speaker.conf`
- **Purpose**: Defines playback device path for built-in/external speaker amp path.
- **Important symbols/config**
  - `SectionDevice."Speaker"` with `PlaybackPriority 100`, `PlaybackPCM`.
  - Conflict rule: `ConflictingDevice ["Headphones"]`.
  - Enable/disable controls: `Speaker Left Switch`, `Speaker Right Switch`, `Ext Spk Switch`.
- **Dependencies**
  - Requires speaker and external speaker switch controls to exist.
  - Depends on baseline playback mixer/DAC enable from `EnableSeq.conf`.
- **Integration role**: Fallback/default playback endpoint when headphones are not active.
- **Risks**
  - `Ext Spk Switch` semantics can vary by board wiring; wrong mapping could mute or misroute output.
  - If conflict handling fails, simultaneous headphone/speaker output leakage is possible.
- **Study notes**: Lower playback priority than headphones encodes expected user-facing routing precedence.

