# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Steinberg/UR22mkII-HiFi.conf

Source group: `group-023052-c0dd9df704a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Steinberg/UR22C-HiFi.conf`
- **Purpose:** HiFi device map for UR22C; exposes one stereo playback endpoint and two mono capture endpoints.
- **Important symbols/configuration:** `Include.pcm_split.File "/common/pcm/split.conf"`; `SplitPCM` template `steinberg_ur22c_mono_in`; `SectionDevice."Line 1"` uses raw `PlaybackPCM "hw:${CardId}"`; `Line 2/3` map mono capture to `Channel0 0` and `Channel0 1`; capture priorities `600` > `500`.
- **Dependencies:** Relies on `split.conf` macros and `var:DirectCaptureChannels` set by parent profile.
- **Integration role:** Referenced by `UR22C.conf` as the `HiFi` use case; provides user-visible logical lines over hardware channels.
- **Risks:** Split definition lists only two `HWChannelPos` entries while channel count is variable; behavior depends on macro defaults and may be fragile if capture channels differ from expected layout.
- **Study notes:** Verify how ALSA UCM handles extra hardware channels when only two mono positions are declared.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Steinberg/UR22C.conf`
- **Purpose:** Top-level UCM profile for UR22C with firmware-conditional capture channel count.
- **Important symbols/configuration:** `Define.DirectPlaybackChannels 2`, `Define.DirectCaptureChannels 4`; `If.fw` regex on `${sys-card:device/../bcdDevice}` (`0[12]..`) forces capture channels to `2`; `SectionUseCase."HiFi"` points to `UR22C-HiFi.conf`; `DirectUseCase` macro wired to computed channel vars.
- **Dependencies:** `/common/directm.conf` for `DirectUseCase`; child HiFi file.
- **Integration role:** Entry profile consumed by ALSA UCM loader for card initialization and direct-path capability declaration.
- **Risks:** Firmware regex may miss newer revision formats; wrong match means incorrect capture-channel exposure.
- **Study notes:** Cross-check actual `bcdDevice` values on UR22C hardware revisions and whether 2 vs 4 capture channels matches kernel driver reports.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Steinberg/UR22mkII-HiFi.conf`
- **Purpose:** HiFi mapping for UR22mkII with stereo playback and per-input mono capture devices.
- **Important symbols/configuration:** `SplitPCM` `steinberg_ur22mkii_mono_in` fixed `HWChannels 2`; `Line 1` stereo playback to `hw:${CardId}`; `Line 2/3` mono capture channel splits (`0` and `1`) with priorities `600` and `500`.
- **Dependencies:** `/common/pcm/split.conf`.
- **Integration role:** Operational routing definition selected by `UR22mkII.conf`.
- **Risks:** Assumes fixed 2-channel capture topology; no fallback for alternate firmware/channel modes.
- **Study notes:** Compare with UR22C profile to understand why mkII omits firmware-conditional logic.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Steinberg/UR22mkII.conf`
- **Purpose:** Root profile for UR22mkII.
- **Important symbols/configuration:** Single `HiFi` use case to `UR22mkII-HiFi.conf`; `DirectUseCase { PlaybackChannels=2 CaptureChannels=2 }`.
- **Dependencies:** `/common/directm.conf`, child HiFi file.
- **Integration role:** Declares static direct channel capabilities and use-case entrypoint.
- **Risks:** Static channel declarations can drift from driver behavior if quirks or altsettings change.
- **Study notes:** Validate direct-channel constants against runtime `arecord/aplay -L` and ALSA hw params.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Steinberg/UR24C-HiFi.conf`
- **Purpose:** HiFi routing for UR24C with two stereo output buses and two mono input lines.
- **Important symbols/configuration:** Two `SplitPCM` blocks: `steinberg_ur24c_stereo_out` (`HWChannels 4`) and `steinberg_ur24c_mono_in` (`HWChannels "${var:DirectCaptureChannels}"`); playback `Line 1` maps channels `0/1`, `Line 2` maps `2/3`; capture `Line 3/4` map mono inputs `0/1`; priorities encode default preference.
- **Dependencies:** `/common/pcm/split.conf`; parent-provided `DirectCaptureChannels`.
- **Integration role:** Converts multi-bus device topology into selectable logical lines in UCM.
- **Risks:** Capture split declares only two `HWChannelPos` entries while hardware channel count may be `4`; potential ambiguity for channels beyond 1.
- **Study notes:** Inspect split macro semantics for partial channel-position declarations and confirm expected routing on 4-channel capture firmware.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Steinberg/UR24C.conf`
- **Purpose:** Main UR24C profile with firmware-sensitive capture channels.
- **Important symbols/configuration:** `Define.DirectPlaybackChannels 4`, `Define.DirectCaptureChannels 4`; `If.fw` same `bcdDevice` regex downgrade to 2 capture channels; `HiFi` use case file `UR24C-HiFi.conf`; dynamic `DirectUseCase`.
- **Dependencies:** `/common/directm.conf`; HiFi child file.
- **Integration role:** Governs channel capability exposure and selects UR24C routing definitions.
- **Risks:** Same regex fragility as UR22C; mismatch can expose non-functional logical capture lines.
- **Study notes:** Track whether firmware versions `0x01xx/0x02xx` are the only limited-capture variants.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Steinberg/UR44-HiFi.conf`
- **Purpose:** Rich HiFi routing for UR44: dual stereo playback mixes plus extensive mono/stereo capture permutations across 6 inputs.
- **Important symbols/configuration:** `SplitPCM` definitions for `stereo_out` (`HWChannels 4`), `stereo_in` (`HWChannels 6`), `mono_in` (`HWChannels 6`); playback sections `Line 1/2` map mixes `0/1` and `2/3`; capture sections `Line 3..8` expose individual mono inputs; `Line 9..12` expose selected stereo pairs; descending `CapturePriority` controls device ordering/defaults.
- **Dependencies:** `/common/pcm/split.conf`.
- **Integration role:** Encapsulates complex interface I/O graph into many user-selectable ALSA UCM devices.
- **Risks:** Large manual mapping set is error-prone; inconsistent naming (`Front`, `Back`, `Mix`) may confuse UIs; overlapping stereo pair offerings can create ambiguous defaults in apps that pick “first available”.
- **Study notes:** Good reference file for advanced UCM split usage and priority-based presentation strategy.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Steinberg/UR44.conf`
- **Purpose:** Root UCM profile for UR44.
- **Important symbols/configuration:** `HiFi` use case points to `UR44-HiFi.conf`; `DirectUseCase { PlaybackChannels=4 CaptureChannels=6 }`.
- **Dependencies:** `/common/directm.conf`; HiFi child file.
- **Integration role:** Entry point that advertises direct hardware capabilities and binds to detailed HiFi routing.
- **Risks:** Fixed channel counts assume stable device mode; any driver/profile mismatch will propagate to all dependent sections.
- **Study notes:** Compare this static top-level structure with UR22C/UR24C dynamic firmware-aware profiles to understand when conditional defines are used.

