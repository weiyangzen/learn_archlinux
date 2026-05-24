# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/BOSS/Katana-HiFi.conf

Source group: `group-023029-c677a1f9907a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/BOSS/Katana-HiFi.conf`

**Purpose**
- Defines the Katana device’s `HiFi` routing details for ALSA UCM: two playback endpoints and two capture endpoints, each exposed as stereo views over 4-channel USB streams.

**Important symbols / configuration**
- `Include.pcm_split.File "/common/pcm/split.conf"`: pulls in shared split-PCM macros.
- `Macro` block creates two reusable split PCMs:
  - `katana_stereo_out` (`Playback`, logical 2ch over HW 4ch)
  - `katana_stereo_in` (`Capture`, logical 2ch over HW 4ch)
- Channel position mapping repeats `FL/FR` across all HW channels (`0..3`), then per-device sections choose which pair to expose.
- `SectionDevice` entries:
  - `Line1` “Music Playback”, `PlaybackPriority 200`, maps HW channels `0,1`.
  - `Line2` “DI Playback”, `PlaybackPriority 100`, maps HW channels `2,3`.
  - `Line3` “Processed Signal”, `CapturePriority 200`, maps HW channels `0,1`.
  - `Line4` “DI Capture”, `CapturePriority 100`, maps HW channels `2,3`.

**Dependencies**
- Depends on shared macro implementation in `/common/pcm/split.conf`.
- Uses UCM2 macro invocation style (`Macro.pcm_split.SplitPCMDevice`) and ALSA channel semantics (`FL`, `FR`).

**Integration role**
- This is the functional per-use-case device map used by the parent `Katana.conf` `HiFi` use case.
- Priorities suggest default selection behavior: processed/music paths preferred over DI paths.

**Risks / caveats**
- Correct behavior is tightly coupled to assumed USB channel ordering (0/1 vs 2/3). Firmware/device variants could break expectations.
- Duplicate `FL/FR` positional declarations across all 4 HW channels may be non-obvious to maintainers; real distinction is in `Channel0/1` selection per section.

**Study notes**
- To understand runtime node naming and control exposure, inspect `split.conf` macro expansion behavior.
- Validate how session managers consume `PlaybackPriority` / `CapturePriority` for default device picking.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/BOSS/Katana.conf`

**Purpose**
- Top-level UCM profile entry for BOSS Katana USB audio; registers one use case (`HiFi`).

**Important symbols / configuration**
- `Comment "BOSS Katana USB-Audio"`: profile description.
- `SectionUseCase."HiFi"`:
  - `File "/USB-Audio/BOSS/Katana-HiFi.conf"`
  - `Comment "Default"`

**Dependencies**
- Directly depends on `Katana-HiFi.conf` for all actual device routing definitions.

**Integration role**
- Acts as the profile dispatcher: when `HiFi` is selected, ALSA loads the referenced file.
- Minimal wrapper file, common in UCM layout patterns.

**Risks / caveats**
- Single-use-case design: no alternate modes declared here (e.g., pro-audio/voice variants).
- If path or filename changes, the profile breaks immediately since this file is just an indirection layer.

**Study notes**
- Treat this file as index/entrypoint; substantive behavior lives entirely in `Katana-HiFi.conf`.

