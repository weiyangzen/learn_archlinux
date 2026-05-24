# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/nau8824/MonoSpeaker.conf

Source group: `group-023080-216af18233f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/nau8824/DMIC1_2.conf`
- **Purpose**: Defines a `SectionDevice."Mic"` profile for **internal stereo digital mics** routed via `DMIC1` and `DMIC2`.
- **Important symbols/config**:
  - `CapturePriority 200`, `CapturePCM "hw:${CardId}"`.
  - `ConflictingDevice [ "Headset" ]` prevents simultaneous internal/headset mic route.
  - Key mux controls: `ADC CH0 Select=1`, `ADC CH1 Select=0` with explicit note that swap is intentional.
  - Enables: `Int Mic Switch`, `DMIC1 Enable Switch`, `DMIC2 Enable Switch`.
- **Dependencies**:
  - ALSA UCM2 parser and NAU8824 mixer controls exposed by kernel driver.
  - `${CardId}` variable supplied by parent UCM context.
- **Integration role**: Capture endpoint variant used by machine profiles that include this file for digital internal mic topology.
- **Risks**:
  - Channel swap comment indicates hardware-specific mapping; removing/changing this likely breaks L/R channel correctness.
  - Shares device name `"Mic"` with other files; inclusion choice in top-level UCM matters.
- **Study notes**: Compare with `InternalMic.conf` to see analog vs DMIC path differences using same logical device name.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/nau8824/EnableSeq.conf`
- **Purpose**: Codec-level baseline `EnableSequence` for playback/input/button thresholds.
- **Important symbols/config**:
  - Playback TDM source routing:
    - `DACL Channel Source=0`
    - `DACR Channel Source=${var:RightOutputChannel}`
  - Disables all DMIC paths by default (`DMIC1..4 Enable Switch off`).
  - Sets analog mic gains (`MIC1 Volume 14`, `MIC2 Volume 14`).
  - Configures key detection thresholds (`THD for key ...`).
- **Dependencies**:
  - Requires `${var:RightOutputChannel}` defined upstream.
  - Depends on presence of specific NAU8824 controls for DAC source and button thresholds.
- **Integration role**: Global initialization guardrail before per-device enable sequences; avoids stale routes from prior state.
- **Risks**:
  - Wrong `RightOutputChannel` value can misroute right playback.
  - Hardcoded key thresholds may be board/headset dependent.
- **Study notes**: This file is the shared baseline; device files then selectively override/enable paths.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/nau8824/HeadPhones.conf`
- **Purpose**: Playback `SectionDevice."Headphones"` route with jack-awareness.
- **Important symbols/config**:
  - `PlaybackPriority 200`, `PlaybackPCM "hw:${CardId}"`.
  - `JackControl "Headphone Jack"` for detection/policy integration.
  - `ConflictingDevice [ "Speaker" ]`.
  - Toggle: `Headphone Switch` on/off.
- **Dependencies**:
  - Kernel jack reporting for `"Headphone Jack"`.
  - NAU8824 control `Headphone Switch`.
- **Integration role**: Standard headphone sink; higher priority than speaker (`200` vs `100`) supports auto-preference when present.
- **Risks**: If jack control name mismatches actual control, auto-switch behavior may fail.
- **Study notes**: Minimal route file; most complex signal setup likely done in shared/base config.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/nau8824/HeadsetMic.conf`
- **Purpose**: Capture `SectionDevice."Headset"` for external headset microphone.
- **Important symbols/config**:
  - `CapturePriority 300` (higher than internal mic), `CapturePCM "hw:${CardId}"`.
  - `JackControl "Headset Mic Jack"`.
  - `ConflictingDevice [ "Mic" ]`.
  - ADC selection: `ADC CH0 Select=1`, `ADC CH1 Select=1`.
  - Enables headset-specific ADC switches (`Right/Left ADC HSMIC Switch`).
- **Dependencies**:
  - Headset jack control availability.
  - NAU8824 HSMIC path controls.
- **Integration role**: Preferred capture source when headset mic exists; conflict rule enforces single active capture path.
- **Risks**:
  - Hardwired ADC select values assume board wiring; mismatches can cause silence or wrong input source.
- **Study notes**: Priority (`300`) establishes intended policy precedence over internal mic (`200`).

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/nau8824/InternalMic.conf`
- **Purpose**: Analog internal mic `SectionDevice."Mic"` route.
- **Important symbols/config**:
  - `CapturePriority 200`, `CapturePCM "hw:${CardId}"`.
  - `ConflictingDevice [ "Headset" ]`.
  - ADC selection: `ADC CH0 Select=0`, `ADC CH1 Select=0`.
  - Enables `Int Mic Switch` and `Right/Left ADC MIC Switch`.
- **Dependencies**:
  - NAU8824 analog MIC path controls.
  - `${CardId}` context variable.
- **Integration role**: Default built-in mic path when no higher-priority headset capture route is active.
- **Risks**:
  - Same logical device name `"Mic"` as DMIC profile means machine-level include choice is critical.
- **Study notes**: Contrasts with `DMIC1_2.conf` by using ADC MIC switches instead of DMIC enables.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/nau8824/MonoSpeaker.conf`
- **Purpose**: Speaker profile for mono-board variants where physical channel wiring may vary.
- **Important symbols/config**:
  - `SectionDevice."Speaker"`, `PlaybackPriority 100`.
  - `ConflictingDevice [ "Headphones" ]`.
  - Sets all four speaker mixer crosspoints to `1`:
    - `Speaker Left DACL/DACR Volume`
    - `Speaker Right DACL/DACR Volume`
  - Enables `Ext Spk Switch`.
- **Dependencies**:
  - NAU8824 speaker matrix controls and external speaker switch.
- **Integration role**: Robust mono compatibility profile; duplicates L/R content across outputs to avoid board-specific channel loss.
- **Risks**:
  - Full cross-mix can reduce channel separation (intentional tradeoff).
- **Study notes**: Use when hardware wiring uncertainty exists across product SKUs.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/codecs/nau8824/Speaker.conf`
- **Purpose**: Standard stereo `SectionDevice."Speaker"` route.
- **Important symbols/config**:
  - `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId}"`.
  - `ConflictingDevice [ "Headphones" ]`.
  - Channel mapping is direct (no cross-mix):
    - Left: `DACL=1`, `DACR=0`
    - Right: `DACL=0`, `DACR=1`
  - `Ext Spk Switch` on/off.
- **Dependencies**:
  - Same NAU8824 speaker path controls as mono variant.
- **Integration role**: Default speaker sink for boards with correct stereo channel wiring.
- **Risks**:
  - On mono/miswired boards, this can mute one side or misplace audio; `MonoSpeaker.conf` exists as fallback strategy.
- **Study notes**: Primary difference from mono profile is matrix routing policy, not device identity or priority.

