# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/SolidStateLabs/SSL2-HiFi.conf

Source group: `group-023050-b7c4886219b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [SSL2-HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/SolidStateLabs/SSL2-HiFi.conf)

- **Purpose:** Defines the `HiFi` device topology for SSL2-family USB interfaces at the UCM device level, including output routing differences for 2-out vs 4-out variants and mono input split devices.
- **Important symbols/config:**
  - `Include.pcm_split.File "/common/pcm/split.conf"`: pulls in split-PCM helper macros.
  - `SplitPCM Name "ssl2_mono_in"`: creates a mono capture split wrapper over `${var:DirectCaptureChannels}`.
  - `If.chn4` on `${var:DirectPlaybackChannels} == "4"`:
    - True path creates `ssl2_stereo_out` with duplicated FL/FR positions across 4 HW channels.
    - Exposes `SectionDevice."Line1"` (ch 0/1, higher priority) and `SectionDevice."Line2"` (ch 2/3).
    - False path exposes only `SectionDevice."Line1"` with direct `PlaybackPCM "hw:${CardId}"`.
  - `SectionDevice."Mic1"` and `"Mic2"`: mono capture devices mapped to HW channels 0 and 1 via `SplitPCMDevice`.
- **Dependencies:**
  - Relies on macros from `/common/pcm/split.conf`.
  - Relies on variables set upstream: `DirectPlaybackChannels`, `DirectCaptureChannels`, `CardId`.
- **Integration role:** This file is referenced by the SSL2 use case definition and provides the concrete playback/capture device entries that policy/UI layers can select.
- **Risks/edge cases:**
  - Channel mapping is hardcoded; if firmware/device channel order changes, routing will be wrong.
  - 4-channel output path assumes mirrored FL/FR labeling on channels 2/3; some apps may interpret this unexpectedly.
  - Mic sections only expose channels 0/1 even when capture HW channels >2, so additional inputs are intentionally hidden here.
- **Study notes:**
  - Cross-check `SplitPCM` and `SplitPCMDevice` semantics in `split.conf` to confirm exact ALSA node names/behavior.
  - Verify behavior with both MK I/MK II hardware and old/new firmware where capture channel count differs.

## [SSL2.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/SolidStateLabs/SSL2.conf)

- **Purpose:** Top-level UCM profile for SSL2 devices; computes channel capabilities from device identity/firmware and binds the `HiFi` use case.
- **Important symbols/config:**
  - Defaults: `Define.DirectPlaybackChannels 2`, `Define.DirectCaptureChannels 4`.
  - `If.plus` (regex on `${CardComponents}` = `USB31e9:000[29]`): upgrades playback channels to 4 for matching models.
  - `If.fw` (regex on `${sys-card:device/../bcdDevice}` = `00..`): forces capture channels to 2 for certain firmware version patterns.
  - `SectionUseCase."HiFi"` includes `/USB-Audio/SolidStateLabs/SSL2-HiFi.conf`.
  - `Include.dhw.File "/common/directm.conf"` plus `Macro.0.DirectUseCase`: wires resolved playback/capture channel counts into standard direct-use-case plumbing.
- **Dependencies:**
  - `/common/directm.conf` for `DirectUseCase` macro behavior.
  - Kernel/sysfs-exposed values `CardComponents` and `bcdDevice`.
  - The included `SSL2-HiFi.conf` for concrete device sections.
- **Integration role:** Acts as the selector/normalizer layer: detects hardware variant + firmware constraints, then passes resolved channel counts into shared direct-mode machinery and `HiFi` device definitions.
- **Risks/edge cases:**
  - Device matching is regex-based and narrow; new product IDs may fall back to wrong defaults until updated.
  - Firmware regex `00..` is broad and may overmatch unintended version strings.
  - Configuration correctness depends on stable `CardComponents`/sysfs formats.
- **Study notes:**
  - Validate which exact `bcdDevice` values correspond to the 2-channel capture fallback in commit history/spec docs.
  - Compare with sibling USB-Audio UCM profiles to confirm this detection pattern is consistent and intentional.

