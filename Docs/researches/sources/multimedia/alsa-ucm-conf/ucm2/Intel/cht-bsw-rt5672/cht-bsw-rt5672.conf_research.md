# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/cht-bsw-rt5672/cht-bsw-rt5672.conf

Source group: `group-022951-180a5c822639`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/cht-bsw-rt5672/HiFi.conf`

**Purpose**
- Defines the `HiFi` verb behavior for Intel CHT/BSW + RT5672 machines.
- Dynamically enables/removes/renames playback/capture devices based on runtime hardware hints (`CardComponents`) and fallback DMI matching (`CardLongName`).

**Important symbols / configuration**
- Feature flags initialized to `"yes"`: `Speaker`, `Headphones`, `MonoSpeaker`, `DigitalMic1`, `DigitalMic2`, `HeadsetMic`.
- Component-driven overrides:
  - `cfg-spk:2` clears `MonoSpeaker` (use stereo speaker path).
  - `cfg-mic:dmic1` clears `DigitalMic2` (single DMIC1 layout).
  - `cfg-mic:dmic2` clears `DigitalMic1` (single DMIC2 layout).
- DMI fallback overrides:
  - Lenovo Miix210 / ThinkPad10 => mono speaker + DMIC1-only behavior.
  - ThinkPad8 => mono speaker + DMIC2-only behavior.
- `SectionVerb` includes codec enable sequence and conditionally includes BYTCR platform enable/disable sequences if control `media0_in Gain 0 Switch` exists.
- Device-level conditional includes/remaps:
  - Speaker: choose stereo (`Speaker.conf`) vs mono (`MonoSpeaker.conf`) and rename/remove speaker nodes accordingly.
  - Headphones: include `HeadPhones.conf` when present.
  - DMIC1/DMIC2: include respective conf, remove missing mic nodes, and rename surviving one to generic `Mic`.
  - Headset mic: include `HeadsetMic.conf` when present.

**Dependencies**
- External UCM snippets:
  - `/codecs/rt5672/EnableSeq.conf`
  - `/codecs/rt5672/Speaker.conf`
  - `/codecs/rt5672/MonoSpeaker.conf`
  - `/codecs/rt5672/HeadPhones.conf`
  - `/codecs/rt5672/DMIC1.conf`
  - `/codecs/rt5672/DMIC2.conf`
  - `/codecs/rt5672/HeadsetMic.conf`
  - `/platforms/bytcr/PlatformEnableSeq.conf`
  - `/platforms/bytcr/PlatformDisableSeq.conf`
- ALSA UCM runtime vars/metadata: `CardComponents`, `CardLongName`, control existence checks.

**Integration role**
- Acts as the central topology selector for this machine profile, composing codec + platform sequence fragments into a usable end-user device set (Speaker/Headphones/Mic/Headset).

**Risks**
- DMI regex fallback is inherently brittle and model-specific.
- Behavior depends on kernel-exposed `CardComponents`; missing/changed strings can mis-detect topology.
- Conditional rename/remove logic can hide expected device nodes if flags are wrong.
- Commented-out removal lines for headphones/headset indicate intentionally conservative behavior, but can leave stale logical devices visible.

**Study notes**
- Priority flow: initialize all features enabled, then selectively clear flags, then include/remove/rename devices.
- `Empty "${var:...}"` is used as feature-disabled test.
- Good file to trace when debugging “missing mic/speaker variant” on Cherry Trail/Braswell RT5672 devices.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/cht-bsw-rt5672/cht-bsw-rt5672.conf`

**Purpose**
- Top-level UCM profile entry for this card.
- Declares syntax version and maps the `HiFi` use case to `HiFi.conf`.

**Important symbols / configuration**
- `Syntax 6`.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/cht-bsw-rt5672/HiFi.conf"`
  - User-facing comment: `"Play HiFi quality Music"`.
- Includes shared LED control helpers: `/common/ctl/led.conf`.
- Defines LED attachment macros:
  - Speaker LED attached to `DAC1 Playback Switch`.
  - Mic LED attached to `ADC Capture Switch`.

**Dependencies**
- `HiFi.conf` in same profile directory.
- Shared LED macro implementation in `/common/ctl/led.conf`.
- Mixer control IDs `DAC1 Playback Switch` and `ADC Capture Switch` must exist for LED behavior.

**Integration role**
- Entry-point file loaded by UCM for this hardware profile.
- Connects high-level use case selection and optional LED policy to the detailed device logic in `HiFi.conf`.

**Risks**
- If referenced control IDs differ on a variant, LED attach macros may be ineffective.
- Relies on compatibility with UCM `Syntax 6` parser behavior.

**Study notes**
- This file is intentionally minimal; most behavioral complexity lives in `HiFi.conf`.
- Useful starting point for profile discovery, then follow includes/macros into codec/platform fragments.

