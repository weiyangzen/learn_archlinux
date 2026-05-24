# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/chtrt5650/chtrt5650.conf

Source group: `group-022955-22d1733b62e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/chtrt5650/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM verb and per-device routing/control sequences for Intel `chtrt5650` audio: speaker, headphones, internal mic, and headset mic.

**Important symbols / configuration**
- `SectionVerb`:
  - `TQ "HiFi"` use-case name.
  - Includes shared codec power/setup files:
    - `/codecs/rt5645/EnableSeq.conf`
    - `/codecs/rt5645/DisableSeq.conf`
  - Conditional platform include (`If.Controls`) when control exists:
    - Control probe: `name='media0_in Gain 0 Switch'`
    - If true, includes BYTCR platform enable/disable sequences.
  - Base `EnableSequence` sets codec controls:
    - `Speaker HWEQ` large coefficient blob
    - `DAC1 Playback Volume`, `Speaker ClassD Playback Volume`
    - `I2S2 Func Switch off`
    - `RT5650 IF1 ADC Mux 0`
- `SectionDevice."Speaker"`:
  - `PlaybackPCM "hw:${CardId}"`, priority `100`
  - Conflicts with `Headphones`
  - Includes `/codecs/rt5645/SpeakerEnableSeq.conf`
  - Disable turns off speaker switches.
- `SectionDevice."Headphones"`:
  - Playback on same PCM, priority `200`
  - `JackControl "Headphone Jack"`, `JackHWMute "Speaker"`
  - Conflicts with `Speaker`
  - Includes `/codecs/rt5645/HeadphonesEnableSeq.conf`
  - Disable turns off headphone switches.
- `SectionDevice."Mic1"` (internal):
  - Capture priority `100`
  - Enables `Int Mic Switch` + ADC2 mixer switches; disable reverses.
- `SectionDevice."Mic2"` (headset):
  - Capture priority `200`
  - `JackControl "Headset Mic Jack"`, `JackHWMute "Mic1"`
  - Includes headset mic enable/disable files
  - Extra boost handling: `IN1 Boost` on/off.

**Dependencies**
- External UCM fragments under:
  - `/codecs/rt5645/*.conf`
  - `/platforms/bytcr/*.conf` (conditionally)
- Runtime ALSA control names must match exactly (`cset` targets).

**Integration role**
- Core per-use-case policy file linked by board-level `chtrt5650.conf`.
- Encodes device arbitration (conflicts/priorities), jack-driven mute behavior, and register/control programming needed by user-space audio policy (via ALSA UCM).

**Risks**
- Fragile against kernel/driver control renames (all `cset` and `ControlExists` checks are string-sensitive).
- Hardcoded EQ/volume values may be board-specific; misuse can cause audio quality issues or clipping.
- Conditional BYTCR platform path can silently change bring-up behavior depending on control presence.

**Study notes**
- Validate device switching by tracing UCM verb/device transitions and resulting `amixer` state.
- Cross-read included codec/platform fragments to understand full power sequence and avoid partial reasoning from this file alone.
- Confirm priority/conflict interactions: headphones over speaker, headset mic over internal mic.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/chtrt5650/chtrt5650.conf`

**Purpose**
Top-level UCM profile entry for the Intel `chtrt5650` card; exposes one use case (`HiFi`).

**Important symbols / configuration**
- `Syntax 3`: uses UCM syntax version 3.
- `Comment "Intel SoC Audio Device"`: profile description.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/chtrt5650/HiFi.conf"`
  - `Comment "Default"`

**Dependencies**
- Depends directly on `/Intel/chtrt5650/HiFi.conf` for all actionable routing/control logic.

**Integration role**
- Acts as the board profile root that UCM loads first; delegates operational behavior to the `HiFi.conf` use-case file.

**Risks**
- Minimal locally; primary risk is broken path/reference to `HiFi.conf`.
- Single-use-case design means no alternate policy modes are defined here.

**Study notes**
- Treat this file as the profile index; detailed behavior lives in `HiFi.conf` and its includes.
- If debugging load failures, verify this file’s `Syntax` and `File` path resolution first.

