# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/UltraLite-mk5-HiFi.conf

Source group: `group-023042-b3a55e6225fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/D828-HiFi.conf`
- **Purpose:** Full HiFi UCM mapping for MOTU 828 factory-default routing (USB playback 32ch, capture 30ch), exposing many logical ALSA devices for physical I/O.
- **Important symbols/configuration:**
  - `Include.pcm_split.File "/common/pcm/split.conf"`
  - `SplitPCM` macros: `motu828_stereo_out`, `motu828_mono_in`, `motu828_stereo_in`.
  - Extensive `SectionDevice` entries with explicit `Channel0/1` index mapping and `PlaybackPriority`/`CapturePriority`.
  - `ConflictingDevice` used to prevent duplicate access between mono/stereo views (e.g., `Mic 1/2` vs `Mic 3`, stereo line-in pairs vs per-channel mono).
  - Inline TODOs note missing ADAT mode support, optical mode conflict switching, surround mapping, and headphone downmix behavior.
- **Dependencies:** Relies on shared split macro implementation in `/common/pcm/split.conf`; assumes stable MOTU USB channel order and factory CueMix layout.
- **Integration role:** Core per-device policy file referenced by `D828.conf` `HiFi` use case; defines user-visible ALSA UCM endpoints.
- **Risks:**
  - Hardware-side reconfiguration (notably loopback location, optical mode) can invalidate channel mapping.
  - ADAT/TOSLink mode switching unsupported, so optical behavior is incomplete.
  - No surround/downmix policy despite multichannel-capable hardware.
- **Study notes:** This is the most complex MOTU profile here; use it as template for large USB interface mapping patterns, conflict resolution, and priority ordering.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/D828.conf`
- **Purpose:** Top-level UCM card file for MOTU D828.
- **Important symbols/configuration:**
  - `SectionUseCase."HiFi"` points to `/USB-Audio/MOTU/D828-HiFi.conf`.
  - `Include.dhw.File "/common/directm.conf"`.
  - `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=32 CaptureChannels=30 }`.
- **Dependencies:** Depends on D828 HiFi profile and shared `directm.conf`.
- **Integration role:** Entry point selecting default HiFi mapping plus generic direct-hw use case.
- **Risks:** If HiFi channel counts diverge from `DirectUseCase`, user expectations may differ between use cases.
- **Study notes:** Pattern matches other MOTU `*.conf` wrappers: minimal metadata + HiFi include + DirectUseCase.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/M2-HiFi.conf`
- **Purpose:** HiFi mapping for MOTU M2 with 2x2 I/O and mono/stereo capture options.
- **Important symbols/configuration:**
  - Split macros: `m2_mono_in`, `m2_stereo_in` (`HWChannels 2`).
  - Playback: `Line1` uses direct `PlaybackPCM "hw:${CardId}"` (no split macro for output).
  - Capture: `Mic1`, `Mic2` mono; `Mic3` stereo with `ConflictingDevice` against mono pair.
- **Dependencies:** `/common/pcm/split.conf` for capture splitting; `${CardId}` runtime card substitution for playback PCM.
- **Integration role:** Defines user-facing controls for simple 2-channel interface.
- **Risks:** Mixed style (direct playback PCM vs split playback used elsewhere) can cause behavioral inconsistency across devices.
- **Study notes:** Good minimal example of mono/stereo conflict modeling on a small interface.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/M2.conf`
- **Purpose:** Top-level UCM card file for MOTU M2.
- **Important symbols/configuration:**
  - `HiFi` use case -> `M2-HiFi.conf`.
  - `DirectUseCase` set to `PlaybackChannels=2 CaptureChannels=2`.
- **Dependencies:** `M2-HiFi.conf`, `/common/directm.conf`.
- **Integration role:** Card entrypoint and direct-hardware fallback/use case.
- **Risks:** None obvious beyond consistency with HiFi mapping.
- **Study notes:** Canonical small-card wrapper structure.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/M4-HiFi.conf`
- **Purpose:** HiFi mapping for MOTU M4 (4 out, 4 in) with mono/stereo capture options and split playback buses.
- **Important symbols/configuration:**
  - Split macros: `m4_stereo_out`, `m4_mono_in`, `m4_stereo_in`.
  - Playback devices: `Line1` (main/headphone+monitor), `Line2` (line out 3-4).
  - Capture devices: mono `Mic1/2`, `Line3/4`; stereo aggregates `Mic3`, `Line5` with `ConflictingDevice`.
- **Dependencies:** `/common/pcm/split.conf`.
- **Integration role:** Mid-size MOTU profile, demonstrating both split playback and flexible capture exposure.
- **Risks:** Priority ties (`CapturePriority 100` repeated) may produce non-obvious default device ordering in some UCM consumers.
- **Study notes:** Clear channel-pair layout; useful baseline for extending to similar 4x4 USB interfaces.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/M4.conf`
- **Purpose:** Top-level UCM card file for MOTU M4.
- **Important symbols/configuration:**
  - `HiFi` -> `M4-HiFi.conf`.
  - `DirectUseCase` uses `PlaybackChannels=4 CaptureChannels=4`.
- **Dependencies:** `M4-HiFi.conf`, `/common/directm.conf`.
- **Integration role:** Wrapper that registers HiFi and direct use cases.
- **Risks:** Low; mostly declarative routing.
- **Study notes:** Mirrors M2/M6 wrapper pattern.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/M6-HiFi.conf`
- **Purpose:** HiFi mapping for MOTU M6 (4 playback channels, 6 capture channels) with mono and stereo capture variants.
- **Important symbols/configuration:**
  - Split macros: `m6_stereo_out` (`HWChannels 4`), `m6_mono_in`/`m6_stereo_in` (`HWChannels 6`).
  - Playback: `Line1` main/headphones, `Line2` line out 3-4.
  - Capture mono devices: `Mic1-4`, `Line5-6`; stereo aggregates: `Mic5`, `Mic6`, `Line7` with `ConflictingDevice` links.
- **Dependencies:** `/common/pcm/split.conf`.
- **Integration role:** Extends M4-style model to additional input pairs.
- **Risks:** Heavy reuse of `CapturePriority 100` may reduce deterministic preferred-device ordering.
- **Study notes:** Good reference for scaling mono/stereo conflict patterns across multiple input pairs.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/M6.conf`
- **Purpose:** Top-level UCM card file for MOTU M6.
- **Important symbols/configuration:**
  - `HiFi` -> `M6-HiFi.conf`.
  - `DirectUseCase` set to `PlaybackChannels=4 CaptureChannels=6`.
- **Dependencies:** `M6-HiFi.conf`, `/common/directm.conf`.
- **Integration role:** Card-level use case registration.
- **Risks:** Low; correctness depends on downstream HiFi mapping consistency.
- **Study notes:** Straightforward wrapper, same architecture as other MOTU card files.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/UltraLite-mk5-HiFi.conf`
- **Purpose:** Large HiFi mapping for UltraLite mk5 (22 playback, 20 capture) across main/line/headphones/SPDIF/optical and multiple input groups.
- **Important symbols/configuration:**
  - Split macros: `ultralite_mk5_stereo_out`, `ultralite_mk5_mono_in`, `ultralite_mk5_stereo_in`.
  - Playback devices cover channel pairs 0–21 (`Line1-5`, `Headphones1`, `SPDIF1-5`).
  - Capture devices cover channel pairs 0–19 (`Mic1/2`, stereo `Line6` conflicting with Mic mono pair, plus line/loopback/SPDIF/optical `Line7-10`, `SPDIF6-10`).
  - Priority ladder decreases with channel groups, indicating intended default preference.
- **Dependencies:** `/common/pcm/split.conf`; assumes fixed USB channel map.
- **Integration role:** Full endpoint declaration for mk5 in HiFi mode, enabling granular routing exposure.
- **Risks:**
  - If firmware/mixer routing changes channel order, mappings become wrong silently.
  - Only first input pair has explicit mono-vs-stereo conflict handling; other groups are stereo-only exposure.
- **Study notes:** Similar structure to D828 but cleaner and without unresolved TODO comments; useful for high-channel-count mapping style.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/MOTU/UltraLite-mk5.conf`
- **Purpose:** Top-level UCM card file for UltraLite mk5.
- **Important symbols/configuration:**
  - `HiFi` -> `UltraLite-mk5-HiFi.conf`.
  - `DirectUseCase` configured as `PlaybackChannels=22 CaptureChannels=20`.
- **Dependencies:** `UltraLite-mk5-HiFi.conf`, `/common/directm.conf`.
- **Integration role:** Registers mk5 use cases and direct hardware path.
- **Risks:** Minimal wrapper risk; channel count mismatch would be primary failure mode.
- **Study notes:** Largest channel-count `DirectUseCase` in this set; pairs directly with the extensive HiFi mapping file.

