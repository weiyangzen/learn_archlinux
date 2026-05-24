# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/GoXLR/GoXLR-HiFi.conf

Source group: `group-023037-6c5005c6be5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/GoXLR/GoXLR-HiFi.conf`

**Purpose**
Defines the `HiFi` UCM device-level routing for GoXLR: splits a multichannel USB interface into user-facing stereo playback/capture endpoints (System/Game/Music/Chat/Sample/Stream mixes, etc.).

**Important symbols / configuration**
- `Include.pcm_split.File "/common/pcm/split.conf"`: imports shared split-PCM macros used throughout.
- `Macro.playback.SplitPCM` (`goxlr_stereo_out`):
  - Logical stereo stream (`Channels 2`) mapped over `${var:PlaybackChannels}` hardware channels.
  - Repeats FL/FR labels across HW channels `0..9`.
- `Macro.capture.SplitPCM` (`goxlr_stereo_in`):
  - Logical stereo capture mapped over `${var:CaptureChannels}`.
  - Channel labels defined through indices `0..24`, with comments indicating firmware cutoffs:
    - mini ends at `20`
    - standard ends at `22`
    - beta exposes `23/24` as FL/FR (Stream Mix 2)
- `SectionDevice.*` blocks expose named endpoints with priorities and fixed channel pairs:
  - Playback: `Speaker`(0/1), `Line1` Game(2/3), `Headphones` Chat(4/5), `Line2` Music(6/7), `Line3` Sample(8/9)
  - Capture: `Line4` Stream Mix 1(0/1), `Headset` Chat Mic(2/3), `Line5` Sampler(4/5)
- `If.mix2` condition:
  - Only when `${var:CaptureChannels} == "25"`, adds `Line6` Stream Mix 2 on channels `23/24`.

**Dependencies**
- Relies on variables from parent config (`PlaybackChannels`, `CaptureChannels`).
- Relies on common macro implementation in `/common/pcm/split.conf`.
- Requires ALSA UCM macro engine semantics for `Macro.*` and `SectionDevice`.

**Integration role**
Acts as the concrete `HiFi` profile payload loaded by `GoXLR.conf` `SectionUseCase."HiFi"`.

**Risks / edge cases**
- Channel-index assumptions are firmware-sensitive; wrong `CaptureChannels` value can hide/expose incorrect endpoints.
- `If.mix2` uses string equality (`"25"`), so mismatched type/format would skip Stream Mix 2.
- Priority overlaps (`CapturePriority 200` appears twice) may affect default selection order depending on policy handling.

**Study notes**
- This file is mostly routing metadata: no mixer controls, just channel slicing and endpoint naming.
- Comments are important documentation of device firmware channel layouts and should be preserved during edits.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/GoXLR/GoXLR.conf`

**Purpose**
Top-level UCM card profile for GoXLR family: sets channel-count/model defaults, detects mini/beta variants, and wires use cases.

**Important symbols / configuration**
- `Define` defaults:
  - `PlaybackChannels 10`
  - `CaptureChannels 23` (comment notes `25` for beta firmware)
  - `Model "GoXLR"`
- `If.mini`:
  - `RegexMatch` on `${CardComponents}` for `USB1220:8fe4`
  - Overrides to `Model "GoXLR Mini"` and `CaptureChannels 21`
- `If.beta`:
  - Checks descriptor byte via `${sys-card:[type=hex,pos=0x9c]device/../descriptors}`
  - Matches `"19"` (hex 0x19 => decimal 25 channels), then sets `CaptureChannels 25`
  - Inline note: requires `alsa-lib 1.2.14+ (Syntax 8)`
- `SectionUseCase."HiFi"` points to `/USB-Audio/GoXLR/GoXLR-HiFi.conf`.
- `Include.dhw.File "/common/directm.conf"` + `Macro.0.DirectUseCase` adds a direct use case with propagated channel counts.

**Dependencies**
- ALSA UCM variable/condition system (`RegexMatch`, `sys-card` lookup, string compare).
- Descriptor parsing support from newer alsa-lib for the beta detection path.
- External files:
  - `/USB-Audio/GoXLR/GoXLR-HiFi.conf`
  - `/common/directm.conf`

**Integration role**
Entry-point card definition that computes runtime vars (`Model`, `CaptureChannels`) consumed by the HiFi profile and direct-use-case macro.

**Risks / edge cases**
- Beta detection depends on descriptor offset `0x9c`; firmware or descriptor layout changes could break detection.
- Mini and beta conditions can both evaluate; ordering matters (mini first, beta second) and beta can override capture channels to `25`.
- On older alsa-lib versions, beta syntax/path may not function, potentially leaving incorrect channel count.

**Study notes**
- This file is policy/variant detection; actual endpoint mapping is delegated to `GoXLR-HiFi.conf`.
- Keep comments about syntax/version constraints; they explain non-obvious compatibility behavior.

