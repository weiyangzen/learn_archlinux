# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/wm5102/IN1-InternalMic.conf

Source group: `group-023109-6ab0896c2ea9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wm5102/EnableSeq.conf`
- **Purpose:** Base bring-up sequence for WM5102 UCM use case; pre-routes playback paths and sets initial safe/off switch state.
- **Important symbols/config:**
  - `EnableSequence [...]` with `cset` mixer writes.
  - Routes `AIF1RX1/2` into `SPKOUTL/R`, `HPOUT1L/R`, `HPOUT2L/R`.
  - Boosts input gains: `IN1L/IN2L/IN3L Volume = 28`.
  - Forces endpoint toggles off initially: `Headphone/Headset Mic/Internal Mic/Speaker Switch off`.
- **Dependencies:** ALSA UCM parser, ALSA control names exposed by WM5102 machine driver, `${CardId}` usage elsewhere in linked device files.
- **Integration role:** Establishes baseline routing + gain before per-device `EnableSequence` toggles turn on specific endpoints.
- **Risks:** Hardcoded gain `28` may clip/noise on some hardware; control-name mismatch breaks sequence silently at runtime depending on UCM error handling.
- **Study notes:** Verify with `amixer -c <card> controls` and inspect whether this file is included globally by the parent verb/use-case.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wm5102/HPOut2-Speaker.conf`
- **Purpose:** Defines a speaker playback device driven via `HPOUT2`.
- **Important symbols/config:**
  - `SectionDevice."Speaker"`.
  - `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId}"`.
  - `ConflictingDevice ["Headphones"]`.
  - Enable/disable via `HPOUT2 Digital Switch` + logical `Speaker Switch`.
- **Dependencies:** Requires those two mixer controls; depends on conflict logic in UCM core.
- **Integration role:** Alternative speaker topology variant (speaker output tied to HP out path).
- **Risks:** Same device name `"Speaker"` appears in another file; only one variant should be selected by higher-level include logic.
- **Study notes:** Compare with `Speaker.conf` to identify board-specific output wiring choice.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wm5102/HeadPhones.conf`
- **Purpose:** Headphone playback endpoint definition.
- **Important symbols/config:**
  - `SectionDevice."Headphones"`.
  - `PlaybackPriority 200` (higher than speaker).
  - `JackControl "Headphone Jack"` for jack detection/policy.
  - Enables `HPOUT1 Digital Switch` and `Headphone Switch`.
  - Conflicts with `"Speaker"`.
- **Dependencies:** Jack control must exist in kernel control set; HPOUT1 path must be routed by base config.
- **Integration role:** Preferred playback target when headphone jack is present.
- **Risks:** If jack control naming differs, auto-switching may fail; conflicting-device behavior depends on correct profile composition.
- **Study notes:** Confirm whether priority + jack events are used by policy daemon (PipeWire/UCM consumer).

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wm5102/IN1-HeadsetMic.conf`
- **Purpose:** Capture device for headset mic sourced from `IN1L`.
- **Important symbols/config:**
  - `SectionDevice."Headset"`, `CapturePriority 200`.
  - Routes `AIF1TX1/2 Input 1 -> IN1L` (mono duplicated to L/R TX).
  - `JackControl "Headset Mic Jack"`.
  - `Headset Mic Switch on/off`.
  - Conflicts with `"Mic"`.
- **Dependencies:** TX mux controls and headset-mic switch controls must exist.
- **Integration role:** One of multiple analog-input mapping variants for headset capture.
- **Risks:** Mono duplication may not match expected channel behavior; wrong IN pin selection yields silent capture.
- **Study notes:** This is a pin-mux variant; compare against IN2 variant to match board schematic.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wm5102/IN1-InternalMic.conf`
- **Purpose:** Internal mic capture from `IN1L`.
- **Important symbols/config:**
  - `SectionDevice."Mic"`, `CapturePriority 100`.
  - Routes `AIF1TX1/2 Input 1 -> IN1L`.
  - Toggles `Internal Mic Switch`.
  - Conflicts with `"Headset"`.
- **Dependencies:** Same TX mux controls; internal mic switch control present.
- **Integration role:** Lower-priority fallback capture device when headset mic is absent.
- **Risks:** If both headset/internal variants are simultaneously included incorrectly, naming conflicts or wrong source selection can occur.
- **Study notes:** Priority pairing (`Headset` 200 vs `Mic` 100) encodes expected default preference.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wm5102/IN2-HeadsetMic.conf`
- **Purpose:** Headset mic capture variant sourced from `IN2L`.
- **Important symbols/config:**
  - Same structure as IN1 headset file, but `AIF1TX1/2 -> IN2L`.
  - `CapturePriority 200`, `JackControl "Headset Mic Jack"`, conflict with `"Mic"`.
- **Dependencies:** IN2L-capable hardware routing and matching controls.
- **Integration role:** Board-specific alternative where headset mic is wired to IN2 instead of IN1.
- **Risks:** Choosing wrong variant leads to no-input behavior despite “enabled” state.
- **Study notes:** Treat IN1/IN2 headset files as mutually exclusive profile options.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wm5102/IN3-InternalMic.conf`
- **Purpose:** Internal mic capture variant sourced from `IN3L`.
- **Important symbols/config:**
  - `SectionDevice."Mic"` with `CapturePriority 100`.
  - `AIF1TX1/2 -> IN3L`.
  - `Internal Mic Switch` enable/disable.
  - Conflicts with `"Headset"`.
- **Dependencies:** IN3L route support and named controls.
- **Integration role:** Alternative internal-mic wiring profile for specific boards.
- **Risks:** Same as other input variants: incorrect include selection causes silent or wrong-source capture.
- **Study notes:** IN1 vs IN3 internal mic files likely selected by machine-specific UCM include tree.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/wm5102/Speaker.conf`
- **Purpose:** Standard speaker playback endpoint (non-HPOUT2 variant).
- **Important symbols/config:**
  - `SectionDevice."Speaker"`, `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId}"`.
  - Conflicts with `"Headphones"`.
  - Uses `Speaker Digital Switch` + `Speaker Switch`.
- **Dependencies:** Speaker digital switch control must exist (different from HPOUT2 variant).
- **Integration role:** Default speaker definition for boards with dedicated speaker digital path.
- **Risks:** Duplicate `"Speaker"` section name across files requires correct higher-level selection; wrong variant may reference nonexistent control.
- **Study notes:** Distinguish this from `HPOut2-Speaker.conf` by the digital control name (`Speaker` vs `HPOUT2`).

