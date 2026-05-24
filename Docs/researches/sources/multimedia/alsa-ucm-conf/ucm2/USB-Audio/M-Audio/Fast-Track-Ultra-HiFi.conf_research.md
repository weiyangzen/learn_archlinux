# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/M-Audio/Fast-Track-Ultra-HiFi.conf

Source group: `group-023041-c894c225f693`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/M-Audio/Fast-Track-Ultra-HiFi.conf`

- **Purpose**
  - Defines the full `HiFi` UCM behavior for M-Audio Fast Track Ultra: exposed playback/capture devices, channel-splitting macros, startup mixer sanitization, and mixer control remapping.

- **Important symbols / configuration**
  - `Include.pcm_split.File "/common/pcm/split.conf"`: imports shared split-PCM macros.
  - `Macro` block:
    - `SplitPCM` `fast_track_ultra_stereo_out`: logical stereo playback views over 8 hardware channels.
    - `SplitPCM` `fast_track_ultra_mixed_in`: logical mono/stereo capture views over 8 hardware channels (0-3 mono, 4-7 stereo pairs).
  - `SectionVerb.EnableSequence`: large `cset` reset matrix forcing many internal mixer routes/effect sends/returns to `0%` to prevent unwanted monitoring/feedback/effects bleed.
  - `LibraryConfig.remap.Config`: creates user-facing `Line1..Line4 Playback Volume` controls mapped to diagonal `DInN - OutN` pairs.
  - `SectionDevice` entries:
    - Playback outputs: `Line:12`, `Line:34`, `Line:56`, `Line:78`.
    - Capture inputs: `Mic:1..4`, `Line:56` (5/6 stereo), `SPDIF:78`.

- **Dependencies**
  - ALSA UCM2 parser and runtime (`alsaucm`/alsa-lib).
  - Control names must exactly match kernel driver-exposed mixer elems (`AIn*`, `DIn*`, `Effect*`).
  - Shared split macro implementation from `/common/pcm/split.conf`.

- **Integration role**
  - This is the operative profile consumed when the card is put in `HiFi` use case (selected by the companion `.conf` file).
  - Presents pro-audio-style multi-I/O endpoints in desktop audio stacks (PipeWire/PulseAudio via ALSA UCM).

- **Risks / edge cases**
  - Possible typo/inconsistency: one device uses `Name "fasttrackultra_stereo_out"` while macro is defined as `fast_track_ultra_stereo_out`; could break that endpoint if unresolved.
  - Repeated device identifier `SectionDevice."Line:56"` appears for both playback and capture; parser behavior with duplicate section keys should be verified.
  - Hardcoded `0%` reset is safe for routing isolation but may surprise users expecting hardware mixer defaults/persisted state.
  - Tight coupling to exact mixer element names makes this fragile across firmware/driver naming changes.

- **Study notes**
  - Treat this as a “route sanitization + split exposure” profile.
  - For debugging: verify device list (`_devices/HiFi`), then confirm relevant controls exist with `amixer -c <card> controls`.
  - Validate channel maps end-to-end by testing each logical endpoint (especially output `1/2` due to name mismatch risk).

---

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/M-Audio/Fast-Track-Ultra.conf`

- **Purpose**
  - Minimal top-level UCM entry that declares one use case: `SectionUseCase."HiFi"`.

- **Important symbols / configuration**
  - `File "/USB-Audio/M-Audio/Fast-Track-Ultra-HiFi.conf"`: delegates all real behavior to the HiFi profile file.

- **Dependencies**
  - Depends entirely on the referenced `Fast-Track-Ultra-HiFi.conf` path existing and being valid.

- **Integration role**
  - Acts as the card-level dispatcher for UCM: when `HiFi` is selected, ALSA loads the referenced detailed profile.

- **Risks**
  - Single-point dependency: if target file path/name changes, the card loses usable UCM behavior.

- **Study notes**
  - This file is intentionally thin; almost all research effort belongs in the `-HiFi.conf` target.

