# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Beacn/Beacn-Studio-USB1-Link-HiFi.conf

Source group: `group-023030-78e71c8cedda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Beacn/Beacn-Mic-HiFi.conf`
- **Purpose:** Defines the `HiFi` device-level routing for Beacn Mic, exposing stereo headphone playback and stereo mic capture from wider USB channel maps.
- **Important symbols/config:**
  - `Include.pcm_split.File "/common/pcm/split.conf"` brings in `SplitPCM`/`SplitPCMDevice` macros.
  - Macro block creates:
    - `beacn_mic_stereo_out`: Playback, logical 2ch from HW 3ch (`0/1` used, `2` mono side channel).
    - `beacn_mic_stereo_in`: Capture, logical 2ch from HW 4ch (`0/1` used; `2/3` documented as dry mic variants).
  - `SectionDevice."Headphones"` and `SectionDevice."Mic"` both map only channels `0,1` with priority `200`.
- **Dependencies:** `/common/pcm/split.conf`; consumed by parent `Beacn-Mic.conf`.
- **Integration role:** Converts multichannel USB endpoints into default stereo ALSA UCM devices for standard apps.
- **Risks:** Extra raw/processing channels (capture 2/3, playback 2) are hidden from these default devices; advanced workflows may miss them unless another profile exposes them.
- **Study notes:** Clear pattern: define named split PCM once, then expose user-facing `SectionDevice` slices.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Beacn/Beacn-Mic.conf`
- **Purpose:** Top-level UCM card profile entry for Beacn Mic USB.
- **Important symbols/config:**
  - `SectionUseCase."HiFi"` -> `/USB-Audio/Beacn/Beacn-Mic-HiFi.conf`.
  - `Include.dhw.File "/common/directm.conf"`.
  - `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=3 CaptureChannels=4 }`.
- **Dependencies:** `Beacn-Mic-HiFi.conf`, `/common/directm.conf`.
- **Integration role:** Registers both standard `HiFi` and a `Direct` use case matching raw hardware channel counts.
- **Risks:** `Direct` can expose non-consumer channel topology; apps expecting simple stereo may behave unexpectedly if users select it.
- **Study notes:** This file is orchestration-only; no per-channel mapping logic here.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Beacn/Beacn-Studio-USB1-Channels.conf`
- **Purpose:** Central channel-map definitions for Beacn Studio USB1 device variant.
- **Important symbols/config:**
  - Playback `beacn_studio_stereo_out`: logical 2ch over HW 11ch.
    - `0/1` headphones, `3-10` four Link output pairs, `2` unused mono.
  - Capture `beacn_studio_stereo_in`: logical 2ch over HW 12ch.
    - `0/1` mic, `4-11` four Link input pairs, `2/3` unknown mono channels.
- **Dependencies:** `/common/pcm/split.conf`.
- **Integration role:** Shared by USB1 Basic/Link use-case files so they reuse identical channel definitions.
- **Risks:** Comments mark channels `2/3` as unknown; potential future firmware/driver mismatch risk if semantics differ.
- **Study notes:** Good separation of concerns: channel topology isolated from profile exposure policy.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Beacn/Beacn-Studio-USB1-HiFi.conf`
- **Purpose:** USB1 “Basic” profile device exposure (headphones + mic only).
- **Important symbols/config:**
  - `Headphones` playback maps out channels `0/1` from `beacn_studio_stereo_out`.
  - `Mic` capture maps in channels `0/1` from `beacn_studio_stereo_in`.
  - Priorities set to `100`.
- **Dependencies:** Requires split PCM names from `Beacn-Studio-USB1-Channels.conf`.
- **Integration role:** Minimal user-facing profile for non-Link users.
- **Risks:** Link channels intentionally hidden, so users may think hardware has fewer routable streams.
- **Study notes:** Pure `SectionDevice` layer; no macro definitions in-file.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Beacn/Beacn-Studio-USB1-Link-HiFi.conf`
- **Purpose:** USB1 “Link” profile exposing headphones/mic plus four Link stereo pairs for playback and capture.
- **Important symbols/config:**
  - Playback devices:
    - `Line1`=out `9/10` (Link4), `Line2`=`7/8` (Link3), `Line3`=`5/6` (Link2), `Line4`=`3/4` (Link1), plus `Headphones`=`0/1`.
  - Capture devices:
    - `Line5`=in `10/11` (Link4), `Line6`=`8/9`, `Line7`=`6/7`, `Line8`=`4/5`, plus `Mic`=`0/1`.
  - Link device priorities mostly `400`; base mic/headphone `100`.
- **Dependencies:** Uses split PCM names from USB1 channels file; relies on `/common/pcm/split.conf` macros indirectly.
- **Integration role:** Full Dual-PC/Link routing profile for advanced multi-stream setups.
- **Risks:** Naming asymmetry (`Line1..4` playback vs `Line5..8` capture) may confuse tooling/users; comments map correctly but requires careful interpretation.
- **Study notes:** Reverse ordering by comment (Line1 is Link4) is intentional but non-obvious.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Beacn/Beacn-Studio-USB2-HiFi.conf`
- **Purpose:** USB2 “Link” profile defining and exposing four stereo pairs for both playback and capture.
- **Important symbols/config:**
  - Defines split PCMs directly in-file:
    - `beacn_studio_stereo_out` HW 8ch (four FL/FR pairs).
    - `beacn_studio_stereo_in` HW 8ch (four FL/FR pairs).
  - Exposes `Line1..4` playback (channels `6/7`, `4/5`, `2/3`, `0/1`) and `Line5..8` capture with same pair pattern.
  - All sections use `PlaybackPriority 400` (even capture sections).
- **Dependencies:** `/common/pcm/split.conf`.
- **Integration role:** Handles second USB PID mode where device appears as link-only multichannel interface.
- **Risks:** Capture sections using `PlaybackPriority` looks inconsistent; may be intentional UCM quirk or copy/paste issue worth verification.
- **Study notes:** Unlike USB1, no separate mic/headphone device exposure in this profile.

### `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Beacn/Beacn-Studio.conf`
- **Purpose:** Top-level conditional dispatcher for Beacn Studio, selecting profiles by USB PID in `CardComponents`.
- **Important symbols/config:**
  - `If.usb1` needle `USB33ae:0003`:
    - Includes shared channels file.
    - Exposes `SectionUseCase."Basic"` -> USB1-HiFi.
    - Exposes `SectionUseCase."Link"` -> USB1-Link-HiFi.
  - `If.usb2` needle `USB33ae:4003`:
    - Exposes `SectionUseCase."Link"` -> USB2-HiFi.
- **Dependencies:** USB1/USB2 use-case files plus USB1 channels file.
- **Integration role:** Entry point that adapts UCM behavior to which physical USB port/device mode is connected.
- **Risks:** Exact string matching on `CardComponents` is brittle if kernel/device ID presentation changes; wrong match means missing use cases.
- **Study notes:** Good design choice: USB1 channel map centralized once, USB2 self-contained.

