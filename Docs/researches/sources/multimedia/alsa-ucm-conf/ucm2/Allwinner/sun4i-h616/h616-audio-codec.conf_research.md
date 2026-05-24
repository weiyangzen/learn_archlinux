# Research: sources/multimedia/alsa-ucm-conf/ucm2/Allwinner/sun4i-h616/h616-audio-codec.conf

Source group: `group-022924-3d2bf184d102`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Allwinner/sun4i-h616/HiFi.conf`

**Purpose**
Defines the HiFi playback device behaviors for the Allwinner H616 UCM profile, specifically `Speaker` and `Headphones`, including enable/disable mixer actions and mutual exclusion.

**Important symbols / configuration**
- `SectionDevice."Speaker"`: Internal speaker route.
- `EnableSequence` / `DisableSequence`:
  - `cset "name='Speaker Switch' on"` / `off` toggles speaker output at mixer level.
- `Value`:
  - `PlaybackMixerElem "Line Out"` selects mixer element used for playback path.
  - `PlaybackPCM "hw:${CardId},0"` binds playback to PCM device 0 of runtime card ID.
- `ConflictingDevice ["Headphones"]`: prevents simultaneous logical activation.
- `SectionDevice."Headphones"`:
  - Same `PlaybackMixerElem` and `PlaybackPCM`.
  - `JackControl "Headphone Jack"` ties availability/routing to jack detection control.
  - `ConflictingDevice ["Speaker"]` mirrors mutual exclusion.

**Dependencies**
- ALSA UCM2 parser and Syntax-compatible semantics.
- Mixer controls must exist in kernel/ASoC codec driver:
  - `Speaker Switch`
  - `Headphone Jack`
  - `Line Out`
- Runtime substitution of `${CardId}` by UCM manager.

**Integration role**
This file is the device-level routing policy consumed by the H616 use case (`HiFi`). It encodes policy (speaker vs headphones) while delegating actual card selection to `${CardId}` and hardware controls exposed by the driver.

**Risks / fragility**
- Control-name mismatch breaks sequences or jack logic silently/non-obviously.
- Both devices share the same PCM and mixer element; if board wiring differs, routing may be wrong without additional path controls.
- No explicit volume/mute safety besides `Speaker Switch`; pop/noise handling depends on driver/platform defaults.

**Study notes**
- Verify control names with `amixer -c <card> scontrols`.
- Validate jack behavior by plugging/unplugging and observing UCM-selected device.
- If adding outputs (e.g., HDMI), replicate `SectionDevice` pattern with precise `ConflictingDevice` policy.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Allwinner/sun4i-h616/h616-audio-codec.conf`

**Purpose**
Top-level UCM profile entry for the H616 codec; declares syntax version and exposes one use case (`HiFi`) by including the device definition file.

**Important symbols / configuration**
- `Syntax 3`: requires UCM syntax v3 parser behavior.
- `SectionUseCase."HiFi"`:
  - `File "/Allwinner/sun4i-h616/HiFi.conf"` imports route/device definitions.
  - `Comment "Play HiFi quality Music"` human-readable label.

**Dependencies**
- ALSA UCM loader resolving the referenced absolute UCM path.
- Presence and validity of `HiFi.conf`.

**Integration role**
Acts as the profile root that UCM clients select. It maps user-visible use case (`HiFi`) to concrete device/control logic defined in the companion file.

**Risks / fragility**
- Incorrect include path breaks the entire use case.
- Only one use case is defined; no dedicated voice/capture/low-power scenarios here.

**Study notes**
- This file is intentionally minimal; most behavior lives in included per-use-case files.
- Extending functionality generally means adding more `SectionUseCase` blocks pointing to additional config files.

