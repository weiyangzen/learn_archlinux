# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8196-sof/nau8825-nau8318/HiFi.conf

Source group: `group-022970-8845a8c641c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8196-sof/nau8825-nau8318/HiFi.conf`

- **Purpose:** Defines the `HiFi` verb behavior and per-endpoint device routing/policy for this MT8196 + NAU8825/NAU8318 profile.
- **Important symbols/config:**
  - `SectionVerb.EnableSequence` runs `disdevall ""` to clear/disable previously active devices when entering the verb.
  - Playback devices:
    - `Speaker` → `PlaybackPCM "hw:${CardId},0"`, priority `100`.
    - `Headphones` → `PlaybackPCM "hw:${CardId},1"`, `JackControl "Headphone Jack"`, priority `200`, plus jack switch toggles via `cset "Headphone Jack Switch"`.
  - Capture devices:
    - `Mic1` (front) → `CapturePCM "hw:${CardId},2"`, priority `200`.
    - `Mic2` (rear) → `CapturePCM "hw:${CardId},4"`, priority `100`.
    - `Mic3` (headset) → `CapturePCM "hw:${CardId},3"`, `JackControl "Headset Mic Jack"`, priority `300`, plus `Headset Mic Switch` toggles.
- **Dependencies:** ALSA UCM2 engine, valid `${CardId}` substitution, kernel/driver-exposed PCM device indices `0/1/2/3/4`, and mixer controls with exact names used in `cset`/`JackControl`.
- **Integration role:** This is the concrete endpoint map used by the parent card profile’s `HiFi` use case; priorities influence default endpoint selection when multiple options exist.
- **Risks:**
  - Hardcoded PCM indices are brittle across topology/driver changes.
  - Exact control-name coupling (`Headphone Jack Switch`, `Headset Mic Switch`) can break if control naming changes.
  - `disdevall` can unintentionally disrupt active paths if sequencing assumptions change.
- **Study notes:** Validate with `alsaucm` verb/device transitions and `amixer/snd_ctl` control listing; confirm jack events map to the declared `JackControl` names.

## `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8196-sof/nau8825-nau8318/sof-mt8196-nau8825-nau8318.conf`

- **Purpose:** Top-level UCM card profile entry for this sound card; declares syntax level and links the `HiFi` use case plus shared init/remap includes.
- **Important symbols/config:**
  - `Comment "MT8196 NAU8825 NAU8318 sound card"`.
  - `Syntax 4` (UCM syntax version requirement).
  - `SectionUseCase."HiFi"` points to `/MediaTek/mt8196-sof/nau8825-nau8318/HiFi.conf` with comment `Default`.
  - Includes:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/MediaTek/mt8196-sof/init.conf`
- **Dependencies:** ALSA UCM include resolution, presence of referenced include files, and compatibility with syntax version 4.
- **Integration role:** Acts as the card’s root descriptor; wires common initialization/control-remapping and delegates actual endpoint definitions to `HiFi.conf`.
- **Risks:**
  - Missing or changed include files can break profile load.
  - If syntax support differs in target userspace, parse/load failures occur.
  - Behavior is distributed across includes, increasing debugging complexity.
- **Study notes:** When tracing startup issues, inspect include order effects first (`card-init`/`ctl-remap`/board `init`) before endpoint-level debugging in `HiFi.conf`.

