# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc7180/adau7002-max98357a/HiFi.conf

Source group: `group-023002-f3b80ad277b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc7180/adau7002-max98357a/HiFi.conf`

**Purpose**
Defines the `HiFi` device-level routing/profile details for an SC7180 card variant using ADAU7002 (mic path) + MAX98357A (speaker path).

**Important symbols / configuration**
- `SectionDevice."Speaker"`:
  - `PlaybackPCM "hw:${CardId},1"`: speaker playback bound to PCM device `1` on the selected ALSA card.
  - `PlaybackChannels 2`, `PlaybackRate 48000`: fixed stereo 48 kHz playback expectations.
  - `PlaybackPriority 100`: high selection priority for playback endpoint.
- `SectionDevice."Mic"`:
  - `CapturePCM "hw:${CardId},0"`: capture uses PCM device `0`.
  - `CapturePriority 100`: high selection priority for capture endpoint.
- Commented `SectionDevice."HDMI"`:
  - Shows optional HDMI playback mapping to `hw:${CardId},2` with `JackControl "HDMI Jack"`, but currently disabled.

**Dependencies**
- Relies on UCM variable expansion for `${CardId}`.
- Assumes ALSA card exposes PCM indices matching the declared mapping (`0` capture, `1` speaker, optionally `2` HDMI).

**Integration role**
Acts as the concrete device map loaded by the parent SC7180 card UCM profile (`SectionUseCase."HiFi"` in the companion file).

**Risks**
- Hardcoded PCM indices can break if kernel driver order/topology changes.
- Fixed 48 kHz stereo may not match all hardware/runtime capabilities.
- Disabled HDMI section may hide available output unless manually enabled.

**Study notes**
- Verify runtime PCM map with `aplay -l` / `arecord -l` when debugging no-audio issues.
- Priorities (`100`) indicate this profile intends to be the default internal I/O path.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc7180/adau7002-max98357a/sc7180-adau7002-max98357a.conf`

**Purpose**
Top-level UCM card profile descriptor for the SC7180 ADAU7002+MAX98357A sound card variant.

**Important symbols / configuration**
- `Comment`: human-readable card description.
- `Syntax 4`: declares UCM syntax version requirement.
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/sc7180/adau7002-max98357a/HiFi.conf"`: links to the device definitions above.
  - `Comment "Default"`: marks this use case as default-oriented.
- Includes:
  - `Include.card-init.File "/lib/card-init.conf"`
  - `Include.ctl-remap.File "/lib/ctl-remap.conf"`

**Dependencies**
- Depends on shared UCM library snippets under `/lib/` for initialization and control remapping behavior.
- Depends on the referenced `HiFi.conf` path existing and being correctly installed in UCM tree.

**Integration role**
Serves as the entry point ALSA UCM resolves for this card; it binds shared initialization/remap logic with board-specific `HiFi` routing.

**Risks**
- If included `/lib/*.conf` semantics change upstream, behavior may shift without local file changes.
- Absolute-style UCM paths must match install layout; packaging/path mismatches can cause profile load failures.

**Study notes**
- This file is intentionally thin: policy in shared includes, hardware mapping in `HiFi.conf`.
- When extending use cases (e.g., HDMI/headset), this is where additional `SectionUseCase` blocks would be registered.

