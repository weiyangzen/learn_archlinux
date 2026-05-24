# Research: sources/multimedia/alsa-ucm-conf/ucm2/HDA/DualCodecs/DualCodecs.conf

Source group: `group-022927-6911f419d433`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/HDA/DualCodecs/DualCodecs.conf`

**Purpose**
Defines the top-level UCM profile for an HDA setup with two HD-audio codecs, selecting the `HiFi` use case and baseline boot mixer state.

**Important symbols / configuration**
- `SectionUseCase."HiFi"` -> points to `/HDA/DualCodecs/HiFi.conf`.
- `Include.init1.File "/HDA/init.conf"` -> imports shared HDA init logic before/alongside local behavior.
- `BootSequence` mixer initialization:
  - Enables and maxes front playback and rear capture.
  - Sets `Input Source` to `'Rear Mic'`.

**Dependencies**
- Depends on UCM include target: `/HDA/init.conf`.
- Depends on verb/device definitions in `/HDA/DualCodecs/HiFi.conf`.
- Requires ALSA controls with exact names (`Front Playback Volume`, `Rear-Panel Capture Switch`, etc.).

**Integration role**
Acts as entrypoint profile wiring: it binds card/use-case selection to a concrete verb file and establishes hardware boot defaults likely expected by desktop audio policy layers (PipeWire/PulseAudio via ALSA UCM).

**Risks / edge cases**
- Hardcoded control names are codec/driver specific; missing controls can break sequence application.
- Boot defaults may conflict with runtime policy expectations (e.g., forcing rear mic input by default).
- Setting volumes to `100%` may be undesirable on some hardware gain curves.

**Study notes**
- This file is mostly orchestration, not routing complexity.
- Real behavior is dominated by `HiFi.conf` device priorities, jack logic, and conditional control existence checks.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/HDA/DualCodecs/HiFi.conf`

**Purpose**
Implements the `HiFi` verb for dual-codec HDA hardware: defines playback/capture devices, jack behavior, control sequences, and device conflicts.

**Important symbols / configuration**
- `SectionVerb`:
  - `TQ "HiFi"` quality tag.
  - Global `EnableSequence`/`DisableSequence` to mute front/rear/headphone paths initially.
- Conditional block `If.speaker` (`Type ControlExists`, `Speaker Playback Switch`):
  - Adds speaker on/off verb behavior only if speaker control exists.
  - Defines `SectionDevice."Speaker"` with `PlaybackPCM "hw:${CardId},4"`, mixer elem `Speaker`, priority `100`, conflict with `Headphones`.
- `SectionDevice."Line1"` (Line Out):
  - Priority `200`, PCM `hw:${CardId}`.
  - Conditional `PlaybackMixerElem "Front"` if front control exists.
  - Conditional jack control selection (`Line Out Front Jack` vs `Line Out Jack`) for S/PDIF/analog coexistence comment scenario.
- `SectionDevice."Headphones"`:
  - Explicit enable/disable of `Headphone Playback Switch`.
  - Priority `300`, PCM `hw:${CardId},4`, jack `Front Headphone Jack`.
  - Optional `JackHWMute "Speaker"` when speaker switch exists.
- Capture devices:
  - `Line2` (Rear Line In): priority `200`, sets `Input Source Line`, conflicts with `Mic2`.
  - `Mic2` (Rear Mic): priority `300`, sets `Input Source 'Rear Mic'`, `JackHWMute "Line2"`.
  - `Mic1` (Front Mic): priority `100`, uses codec `,4` path and front-panel controls.

**Dependencies**
- ALSA UCM parser features: `If.*`, `Condition Type ControlExists`, device conflict and jack directives.
- ALSA control namespace from codec driver (all `cset` names and jack controls must exist or be conditionally guarded).
- Runtime `${CardId}` substitution by UCM.

**Integration role**
Provides the policy layer mapping for dual-codec routing:
- Prioritizes endpoints (`Headphones` > `Line1` > `Speaker` for playback by numeric priority).
- Handles mutual exclusion and jack-driven mute behavior.
- Defines input source switching between rear line and rear mic with conflict metadata.

**Risks / edge cases**
- Partial guarding: some controls are checked via `ControlExists`, others are assumed; unguarded missing controls can fail sequence steps.
- Mixed codec PCMs (`hw:${CardId}` vs `hw:${CardId},4`) assume stable subdevice layout; hardware variants may differ.
- Priority choices may lead to unintuitive auto-selection in session managers.
- Jack control naming is fragile across BIOS/codec quirk variations.

**Study notes**
- Key pattern: conditional capability detection (`ControlExists`) prevents applying unsupported speaker/front-jack logic.
- Device conflict and `JackHWMute` together define intended exclusivity rather than relying only on userspace heuristics.
- The comments indicate practical hardware workarounds (e.g., preserving S/PDIF output behavior when analog jacks are absent).

