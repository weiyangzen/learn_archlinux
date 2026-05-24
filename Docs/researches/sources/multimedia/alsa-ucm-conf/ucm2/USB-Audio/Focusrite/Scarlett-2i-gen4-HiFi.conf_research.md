# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Scarlett-2i-gen4-HiFi.conf

Source group: `group-023035-34bfe74ee93f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Scarlett-18i20-HiFi.conf`
- Purpose: Defines the HiFi device-level playback/capture endpoints for Scarlett 18i20 by splitting large multichannel USB streams into user-facing ALSA UCM `SectionDevice`s.
- Important symbols/config: `SplitPCM` templates (`18i20_stereo_out`, `18i20_mono_in`, `scarlett18i20_stereo_in`, `18i20_adat_out`, `18i20_adat_in`), priorities (`PlaybackPriority`/`CapturePriority`), and explicit channel index mapping (0–19).
- Dependencies: `Include.pcm_split.File "/common/pcm/split.conf"` and runtime vars `DirectPlaybackChannels`/`DirectCaptureChannels` from parent profile.
- Integration role: Supplies all logical endpoints used by the parent use case: analog lines/headphones, S/PDIF, ADAT, and conditional ADAT capture sizing.
- Risks: Heavy reliance on exact channel indices; `UNKNOWN` positions for ADAT reduce semantic channel metadata; wrong `DirectCaptureChannels` would break `Direct 2` sizing; mirrored headphone/line outputs can cause endpoint conflicts if client ignores `ConflictingDevice`.
- Study notes: The `If.adat_in_18ch` block is a key compatibility guard for Gen1/2 (18 capture ch) vs Gen3+ (20 ch).

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Scarlett-18i20.conf`
- Purpose: Top-level card profile selecting generation-specific channel counts and wiring the 18i20 HiFi use case.
- Important symbols/config: `Define.Generation`, `Define.DirectPlaybackChannels`, `Define.DirectCaptureChannels`; USB ID regex selectors (`USB1235:800c/8201/8215/821d`); Gen4 firmware-dependent `bcdDevice` rules adjusting direct channel counts.
- Dependencies: Includes `Scarlett-18i20-HiFi.conf` and `/common/directm.conf`; relies on `${CardComponents}` and `${sys-card:.../bcdDevice}`.
- Integration role: Central dispatcher for hardware variants; ensures downstream HiFi split definitions receive valid channel counts.
- Risks: Regex/device-ID drift can misclassify future hardware/firmware; commented-out 96/192 kHz direct modes indicate unvalidated paths.
- Study notes: Gen4 path is nuanced: nominal 26/26 channels, then reduced based on firmware ranges (`fwp`/`fwc`).

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Scarlett-2i-HiFi.conf`
- Purpose: Generic HiFi split/mapping for Scarlett Solo/2i2/2i4 (non-Gen4 special case).
- Important symbols/config: `scarlett2i_mono_in` (2ch HW → mono logical inputs), conditional `scarlett2i_stereo_out` only when `${var:PlaybackChannels} == 4`, and device labels via `${var:*Name}`.
- Dependencies: `/common/pcm/split.conf`; parent-provided vars (`PlaybackChannels`, names, card id).
- Integration role: Converts one profile into either plain `hw` stereo output (2ch devices) or split dual-stereo outputs (2i4).
- Risks: Conditional behavior means missing/incorrect `PlaybackChannels` var changes endpoint shape; fallback `PlaybackPCM "hw:${CardId}"` bypasses split abstraction for 2ch.
- Study notes: `If.2i4` and `If.line2` gate the second playback pair cleanly, keeping one shared file for several models.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Scarlett-2i-gen4-HiFi.conf`
- Purpose: Gen4-specific HiFi mapping for Scarlett 2i family, especially extra monitor capture channels.
- Important symbols/config: `scarlett2i_mono_in` and `scarlett2i_stereo_in` over `HWChannels 4`; capture devices for mic 1/2 and monitor inputs 3/4; `ConflictingDevice` between stereo monitor (`Line2`) and mono monitor endpoints (`Line3`/`Line4`).
- Dependencies: `/common/pcm/split.conf`; parent sets capture channel count/profile selection.
- Integration role: Exposes Gen4-only routing surface while keeping playback simple (`PlaybackPCM "hw:${CardId}"`).
- Risks: Priorities overlap at 100/200/300/400/500 and may affect auto-selection behavior; conflict rules must be honored by control layers.
- Study notes: Unlike older profile, this file centers on capture flexibility (monitor taps) rather than multiple playback pairs.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Scarlett-2i.conf`
- Purpose: Master profile for Scarlett Solo/2i2/2i4 across generations, selecting names, channel counts, and HiFi file.
- Important symbols/config: Base `Define` block (model/names/profile), USB-ID `If.*` blocks for Solo, 2i4, Gen2/3/4, and Gen4 profile switch to `Scarlett-2i-gen4-HiFi`.
- Dependencies: Includes selected `${var:Profile}.conf` and `/common/directm.conf`; depends on `${CardComponents}` regex matching.
- Integration role: Variant normalization layer that feeds consistent vars into HiFi mapping files.
- Risks: Incorrect USB regex mapping could attach wrong labels/profile; `DirectPlaybackChannels` only set in 2i4 path, so consumers must not assume it exists otherwise.
- Study notes: Clean separation: this file decides identity/capabilities, child HiFi files implement actual stream splits.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Vocaster-One-HiFi.conf`
- Purpose: Defines Vocaster One endpoint layout for dual playback buses and multiple capture taps (mixes, mic, aux, loopbacks).
- Important symbols/config: Split templates for 4ch playback stereo and 10ch capture (mono/stereo views); `USB 1..8` device endpoints with semantic comments.
- Dependencies: `/common/pcm/split.conf`.
- Integration role: Maps podcast/streaming-oriented internal buses into UCM devices.
- Risks: Many same-priority capture endpoints (`100`) may produce non-deterministic defaults in some clients; channel meaning is comment-driven, so index drift is high-impact.
- Study notes: Design exposes both consumer-facing mixes and isolated sources (host mic/aux/loopbacks), useful for broadcast workflows.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Vocaster-One.conf`
- Purpose: Thin top-level profile binding Vocaster One to its HiFi map and direct use case.
- Important symbols/config: `SectionUseCase.HiFi` file reference and `Macro.0.DirectUseCase` with fixed `PlaybackChannels=4`, `CaptureChannels=10`.
- Dependencies: `Vocaster-One-HiFi.conf` and `/common/directm.conf`.
- Integration role: Entry point used by UCM to activate the Vocaster One route topology.
- Risks: Fixed channel assumptions require matching firmware/driver behavior; no conditional hardware branching.
- Study notes: Minimal wrapper pattern mirrors other Focusrite top-level profiles.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Vocaster-Two-HiFi.conf`
- Purpose: Vocaster Two HiFi endpoint mapping with expanded capture matrix (host/guest/aux/bluetooth/loopbacks).
- Important symbols/config: 4ch playback stereo split; 14ch capture mono/stereo split; `USB 1..11` endpoints including stereo mic pair and multiple mix/loopback buses.
- Dependencies: `/common/pcm/split.conf`.
- Integration role: Exposes the richer internal routing of dual-host Vocaster hardware to ALSA UCM userspace.
- Risks: Broad use of equal capture priorities can complicate default-device selection; wrong channel interpretation can cross-wire sources (e.g., Bluetooth vs loopback).
- Study notes: Compared with Vocaster One, this adds guest mic, stereo mic pair endpoint, Bluetooth feed, and a second loopback pair.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Focusrite/Vocaster-Two.conf`
- Purpose: Top-level Vocaster Two profile selecting HiFi map and direct mode channel counts.
- Important symbols/config: `Macro.0.DirectUseCase` fixed at `PlaybackChannels=4`, `CaptureChannels=14`.
- Dependencies: `Vocaster-Two-HiFi.conf` and `/common/directm.conf`.
- Integration role: UCM entry profile for Vocaster Two; provides the direct stream envelope consumed by HiFi split devices.
- Risks: No generation/firmware conditionals, so compatibility depends on stable USB audio interface layout.
- Study notes: Same minimal wrapper structure as Vocaster One, differing only in capture channel count and HiFi file target.

