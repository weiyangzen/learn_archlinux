# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Audient/Audient-EVO4-HiFi-0006.conf

Source group: `group-023028-e29912b071ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Audient/Audient-EVO4-0006.conf`
- **Purpose:** UCM entry profile for Audient EVO4 (`0006`), defining one `HiFi` use case.
- **Important symbols/config:** `SectionUseCase."HiFi"` points to `Audient-EVO4-HiFi-0006.conf`; `Macro.0.DirectUseCase` sets `PlaybackChannels=4`, `CaptureChannels=4`.
- **Dependencies:** Includes `/common/directm.conf`.
- **Integration role:** Top-level card selector that links ALSA use-case manager to the detailed HiFi routing file.
- **Risks:** If direct-channel counts diverge from real device altsetting, direct mode clients can misbehave.
- **Study notes:** This file is mostly dispatch/metadata; real routing logic is in the paired HiFi file.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Audient/Audient-EVO4-HiFi-0006.conf`
- **Purpose:** Detailed playback/capture split mapping for EVO4 4-channel I/O, including physical I/O and loopback lanes.
- **Important symbols/config:** `SplitPCM` macros: `evo4_stereo_out`, `evo4_mono_in`, `evo4_stereo_in`; devices `Headphones`, `Line1`..`Line4`, `Mic1`, `Mic2`; priorities prefer `Headphones` playback and `Mic1` capture.
- **Dependencies:** Includes `/common/pcm/split.conf` and uses `Macro.pcm_split.SplitPCMDevice`.
- **Integration role:** Exposes user-facing ALSA devices by slicing shared 4-channel hardware streams into semantic endpoints.
- **Risks:** `SectionDevice."Line2"` is capture-directed but sets `PlaybackPriority` (likely inconsistency/typo); channel-map mistakes would swap loopback vs mic paths.
- **Study notes:** Channels `0/1` are primary analog paths, `2/3` are loopback; mono and stereo capture views coexist.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Audient/Audient-iD14-0008.conf`
- **Purpose:** UCM entry profile for Audient iD14 MK2 (`0008`) with a single `HiFi` use case.
- **Important symbols/config:** `Macro.0.DirectUseCase` sets large direct topology: `PlaybackChannels=6`, `CaptureChannels=12`.
- **Dependencies:** Includes `/common/directm.conf`; delegates to `Audient-iD14-HiFi-0008.conf`.
- **Integration role:** Announces raw device channel capacity and binds to detailed split map.
- **Risks:** Any mismatch with firmware-reported stream format can break direct clients.
- **Study notes:** Much higher channel count than iD4/EVO4, reflecting multistream interface design.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Audient/Audient-iD14-HiFi-0008.conf`
- **Purpose:** HiFi routing for iD14 MK2, splitting 12 capture channels and 6 playback channels into practical endpoints.
- **Important symbols/config:** `id14_mono_in` (capture, `S32_LE`, 12 HW channels), `id14_stereo_out` (playback, `S32_LE`, 6 HW channels); devices `Headphones`, `Line1`, `Mic1`, `Mic2`.
- **Dependencies:** Includes `/common/pcm/split.conf`.
- **Integration role:** Maps only selected channels (playback 0/1 and 2/3; capture 0 and 1) into default exposed devices.
- **Risks:** Remaining capture/playback channels are not surfaced here, so users may miss ADAT/loopback-style sources unless using raw/direct paths.
- **Study notes:** Explicit `S32_LE` suggests format sensitivity; this is stricter than other Audient profiles shown.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Audient/Audient-iD4-0003.conf`
- **Purpose:** UCM entry for older iD4 USB ID (`0003`) with basic 2x2 direct topology.
- **Important symbols/config:** `HiFi` points to `Audient-iD4-HiFi-0003.conf`; direct macro sets `PlaybackChannels=2`, `CaptureChannels=2`.
- **Dependencies:** Includes `/common/directm.conf`.
- **Integration role:** Variant selector for a lower-channel iD4 hardware/firmware revision.
- **Risks:** Wrong USB ID binding would apply incorrect channel model.
- **Study notes:** Contrast with `0009` variant (4x4 direct) shows hardware/protocol revision split.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Audient/Audient-iD4-0009.conf`
- **Purpose:** UCM entry for newer iD4 USB ID (`0009`) with expanded 4x4 direct channels.
- **Important symbols/config:** `HiFi` points to `Audient-iD4-HiFi-0009.conf`; direct macro sets `PlaybackChannels=4`, `CaptureChannels=4`.
- **Dependencies:** Includes `/common/directm.conf`.
- **Integration role:** Same product family, different USB profile selecting different split map.
- **Risks:** If used on 2x2 variant, endpoint mapping will be invalid.
- **Study notes:** Channel-count jump implies added loopback or alternate output/input pairs.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Audient/Audient-iD4-HiFi-0003.conf`
- **Purpose:** HiFi config for 2x2 iD4: direct playback plus mono-split capture endpoints.
- **Important symbols/config:** `id4_mono_in` split over 2 HW capture channels; devices `Mic` (ch0), `Line` (ch1); `Headphones` playback uses raw `PlaybackPCM "hw:${CardId}"`.
- **Dependencies:** Includes `/common/pcm/split.conf`.
- **Integration role:** Keeps playback simple/raw while exposing two capture sources as separate mono devices.
- **Risks:** Raw `hw` playback bypasses split abstraction, so behavior depends on client channel handling.
- **Study notes:** Uses FL/FR positions for mono source container, then remaps to `MONO` per exposed device.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Audient/Audient-iD4-HiFi-0009.conf`
- **Purpose:** HiFi config for 4x4 iD4 revision, with separate speaker/headphone playback targets and two capture groups.
- **Important symbols/config:** `id4_stereo_out`, `id4_stereo_in`; `Speaker` uses playback ch2/3, `Headphones` uses ch0/1; `Mic` capture ch0/1, `Line1` capture ch2/3.
- **Dependencies:** Includes `/common/pcm/split.conf`.
- **Integration role:** Converts expanded hardware lanes into practical endpoint names and priorities (`Headphones` preferred for playback, `Mic` for capture).
- **Risks:** Naming (`Mic` as stereo pair) may be semantically surprising; incorrect channel assumptions could route wrong source pair.
- **Study notes:** Compared to `0003`, this revision fully uses split PCM for both playback and capture.

