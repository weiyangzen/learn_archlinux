# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8365-evk/mt8365-evk.conf

Source group: `group-023169-4dddd4db0755`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8365-evk/mt8365-evk.conf`

**Purpose**
- Top-level ALSA UCM2 profile entry for the MediaTek `mt8365-evk` board.
- Establishes core capture/playback device/channel defaults and pulls in board-specific initialization logic.

**Important symbols / configuration**
- `Syntax 4`
  - Declares UCM syntax version expected by parser.
- `Define` block:
  - `PlayDevN "0"`: default playback PCM/control device index appears to be `0`.
  - `CapDevN "2"`: default capture device index appears to be `2`.
  - `CapChanN "1"`: default capture channel count appears to be mono (`1`).
- `Include.init.File "/MediaTek/mt8365-evk/init.conf"`
  - Delegates additional setup to an init include file (not shown here).

**Dependencies**
- ALSA UCM2 loader/parser supporting `Syntax 4`.
- Included file path: `/MediaTek/mt8365-evk/init.conf` must exist in UCM search layout.
- Runtime dependency on kernel/ASoC card exposing device numbers matching these definitions.

**Integration role**
- Acts as a thin board selector/glue file: defines macros used by deeper profile fragments and imports initialization behavior.
- Likely consumed by higher-level audio stack components (ALSA/PulseAudio/PipeWire via ALSA UCM).

**Risks / fragility**
- Hardcoded device numbers (`0`, `2`) can break if card topology or kernel driver numbering changes.
- `CapChanN "1"` may force mono capture unexpectedly if hardware/app expects stereo.
- Include path is absolute-like within UCM namespace; packaging/layout mismatches can cause profile load failure.
- No fallback logic in this file; correctness depends on included `init.conf`.

**Study notes**
- Next step for full understanding: inspect `MediaTek/mt8365-evk/init.conf` and any verb/device sections that consume `PlayDevN/CapDevN/CapChanN`.
- Validate actual ALSA node mapping on target (`arecord -l`, `aplay -l`) against these constants.
- Confirm whether downstream configs override these `Define` values per use case (speaker/headset/mic modes).

