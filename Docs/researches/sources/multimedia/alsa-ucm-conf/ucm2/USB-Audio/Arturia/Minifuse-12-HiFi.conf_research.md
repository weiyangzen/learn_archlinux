# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Arturia/Minifuse-12-HiFi.conf

Source group: `group-023027-bfea115d1d34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Arturia/Minifuse-12-HiFi.conf`

- **Purpose:** Defines the HiFi UCM2 device graph for Arturia Minifuse 1/2 family hardware, exposing logical playback/capture endpoints from a 4-channel USB interface.
- **Important symbols/config:**
  - `Include.pcm_split.File "/common/pcm/split.conf"` imports split-PCM helper macros.
  - `Define` flags (`HasLine3`, `HasMic1`, `HasMic2`) gate which SectionDevice blocks are emitted.
  - `If.minifuse1` checks `CardComponents` for `USB1c75:af80` and disables `Line3`/`Mic2` for the Minifuse 1 variant.
  - `Macro [ SplitPCM ... ]` declares reusable virtual PCMs:
    - `minifuse12_stereo_out` (Playback, 2ch view over 4ch HW)
    - `minifuse12_stereo_in` (Capture, 2ch view over 4ch HW)
    - `minifuse12_mono_in` (Capture, mono view over all HW channels)
  - `DefineMacro.ConflictingLine3` marks `Line3` as conflicting when present; used by `Mic1`/`Mic2`.
  - `SectionDevice` priorities control profile selection order (`Mic1` highest capture priority, `Line1` highest playback priority).
- **Dependencies:** Relies on common split PCM macro implementation (`/common/pcm/split.conf`) and UCM variables like `CardComponents`.
- **Integration role:** This is the concrete endpoint mapping used by `Minifuse-12.conf` `HiFi` use case; it turns raw 4ch USB streams into user-facing ports (main out, loopback, stereo in, mono mic inputs).
- **Risks/edge cases:**
  - USB ID match is string-based; unexpected `CardComponents` formatting could mis-detect model variant.
  - Conflict logic between `Mic*` and `Line3` depends on UCM conflict handling semantics; wrong behavior could hide expected devices.
  - Channel map assumes fixed hardware ordering; firmware/descriptor changes could swap logical routing.
- **Study notes:** Key pattern is conditional capability masking plus split PCM reuse to present multiple logical devices from one hardware PCM.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Arturia/Minifuse-12.conf`

- **Purpose:** Top-level UCM card file for Minifuse 1/2, selecting use cases and direct mode.
- **Important symbols/config:**
  - `SectionUseCase."HiFi"` points to `/USB-Audio/Arturia/Minifuse-12-HiFi.conf`.
  - `Include.dhw.File "/common/directm.conf"` enables direct-hw use case macro support.
  - `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=4 CaptureChannels=4 }` exposes a direct 4x4 path.
- **Dependencies:** Depends on the HiFi file above and shared `/common/directm.conf`.
- **Integration role:** Entry point ALSA UCM uses for this card; wires human-friendly HiFi profile plus low-level Direct profile.
- **Risks/edge cases:** If channel counts here diverge from actual interface descriptors or HiFi mappings, Direct mode behavior can be inconsistent.
- **Study notes:** Minimal “router” file; most behavior is delegated to included HiFi/common macro files.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Arturia/Minifuse-4-HiFi.conf`

- **Purpose:** HiFi UCM2 mapping for Arturia Minifuse 4, exposing multiple stereo outs/ins and mono mic views from a 6-channel device.
- **Important symbols/config:**
  - Uses `/common/pcm/split.conf` and defines 3 split PCMs:
    - `minifuse4_stereo_out` (2ch over 6ch playback)
    - `minifuse4_stereo_in` (2ch over 6ch capture)
    - `minifuse4_mono_in` (mono over 6ch capture)
  - `SectionDevice` mappings:
    - `Line1`: Main out ch0/1
    - `Line2`: Stereo out ch2/3
    - `Line3`: Loopback using playback+capture ch4/5
    - `Line4`: Stereo in 1+2 ch0/1
    - `Line5`: Stereo in 3+4 ch2/3
    - `Mic1`/`Mic2`: mono views of ch0/ch1
  - Priorities define defaults (`Mic1` highest capture priority, `Line2` highest playback priority).
- **Dependencies:** Shared split PCM macro library; ALSA UCM SectionDevice/SplitPCMDevice semantics.
- **Integration role:** Core logical port decomposition for Minifuse 4 HiFi profile consumed by `Minifuse-4.conf`.
- **Risks/edge cases:**
  - Fixed channel-index assumptions are critical; hardware/reporting changes could misroute I/O.
  - Multiple overlapping logical devices over same HW channels may confuse clients that do not handle UCM priority/conflicts cleanly.
- **Study notes:** This file is a straightforward static map (no model-condition branching unlike Minifuse-12 HiFi).

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Arturia/Minifuse-4.conf`

- **Purpose:** Top-level UCM card definition for Minifuse 4.
- **Important symbols/config:**
  - `SectionUseCase."HiFi"` -> `/USB-Audio/Arturia/Minifuse-4-HiFi.conf`.
  - Includes `/common/directm.conf`.
  - Defines `Direct` use case with `PlaybackChannels=6 CaptureChannels=6`.
- **Dependencies:** HiFi mapping file and common direct-mode macro file.
- **Integration role:** UCM entry file binding the Minifuse 4 card to its HiFi and Direct profiles.
- **Risks/edge cases:** Direct channel counts must stay aligned with actual USB interface and HiFi assumptions.
- **Study notes:** Mirrors Minifuse-12 top-level pattern, differing mainly by channel cardinality (6x6 vs 4x4).

