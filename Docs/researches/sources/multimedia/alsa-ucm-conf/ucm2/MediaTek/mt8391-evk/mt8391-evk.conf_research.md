# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8391-evk/mt8391-evk.conf

Source group: `group-022976-6324b0eac42c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8391-evk/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM device-level routing/policy for MT8391 EVK: playback endpoints (`Speaker`, `Headphones`, `Line2`, `Line4`) and capture endpoints (`Headset`, `Mic1`, `Mic2`, `Line1`, `Line3`).

**Important symbols/configuration**
- `SectionDevice."<name>"`: per-endpoint behavior and metadata.
- `ConflictingDevice`: mutual exclusion rules:
  - `Speaker` vs `Headphones`
  - `Headset` vs `Mic1`
- `EnableSequence` / `DisableSequence`: ALSA mixer control transactions (`cset`) for route activation/deactivation.
- `Value` fields:
  - Priority arbitration: `PlaybackPriority` / `CapturePriority` (higher value preferred).
  - Stream shape: `PlaybackChannels` / `CaptureChannels`.
  - Device nodes: `PlaybackPCM` / `CapturePCM`.
  - Jack-based availability: `JackControl` on headphones/headset mic.
- Variable usage:
  - `hw:${CardId},${var:PlayDevN}`
  - `hw:${CardId},${var:CapDevN}`
  - `${var:CapChanN}`

**Dependencies**
- Depends on UCM variables defined upstream (`PlayDevN`, `CapDevN`, `CapChanN`) and runtime `CardId`.
- Depends on kernel/ASoC control names existing exactly as referenced (`LOL Mux`, `HP Mux`, `MISO0_MUX`, etc.).
- Depends on jack controls being exported (`Headphone Jack`, `Headset Mic Jack`) for auto-selection behavior.

**Integration role**
- Acts as the main endpoint map for the board’s `HiFi` use case.
- Bridges abstract UCM devices to concrete PCM device numbers and codec/interconnect mux settings.
- Priority values shape default endpoint choice when multiple devices are valid.

**Risks**
- Control-name drift in driver/codec DAPM widgets will break enable/disable sequences silently at runtime.
- `Headset` capture channel count comes from `${var:CapChanN}` (set to `1` elsewhere), so headset capture is mono unless overridden.
- `Mic2`/`Line*` sections have no route `cset` sequences; correctness relies on boot/static routing.

**Study notes**
- Compare each `cset` target against `amixer controls` on actual hardware.
- Validate conflict handling by toggling `Speaker`/`Headphones` and `Headset`/`Mic1`.
- Confirm whether mono headset capture is intentional board policy or a default fallback.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8391-evk/init.conf`

**Purpose**
Provides use-case registration and board boot-time audio path initialization for MT8391 EVK.

**Important symbols/configuration**
- `Syntax 4`: UCM2 syntax version.
- `SectionUseCase."HiFi"`:
  - `File "/MediaTek/mt8391-evk/HiFi.conf"`
  - Comment documents intent (“Play high quality music”).
- `BootSequence`: fixed startup routing via many `cset` entries:
  - Downlink mappings (`ADDA_DL_*`, `I2SOUT0_*`, `PCM_0_PB_*`)
  - Uplink mappings (`UL0_*`, `UL1_*`, `UL2_*`, `UL4_*`)
  - Mux defaults: `I2S_IN0_Mux` and `I2S_OUT0_Mux` set to `Dummy_Widget`.

**Dependencies**
- Depends on the referenced `HiFi.conf` existing at the given UCM path.
- Depends on all listed mixer controls/widgets being present in the MT8391 audio machine driver topology.

**Integration role**
- Entry point that binds the `HiFi` use case and establishes baseline signal graph before per-device toggles occur.
- Ensures consistent channel plumbing across ADDA/I2S/PCM interfaces during boot.

**Risks**
- Hardcoded control names/values are fragile across kernel driver revisions.
- `Dummy_Widget` defaults may disable or park certain I2S paths unless later reconfigured by active devices/use cases.
- Missing boot `cset` execution can cause downstream device sections to appear misconfigured even when their local sequences are correct.

**Study notes**
- Treat this file as “global baseline”; debug endpoint issues by checking boot controls first.
- Capture a post-boot `amixer contents` snapshot to verify all routing assumptions.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8391-evk/mt8391-evk.conf`

**Purpose**
Top-level board UCM config: defines reusable variables and includes initialization/use-case definitions.

**Important symbols/configuration**
- `Syntax 4`
- `Define`:
  - `PlayDevN "0"`
  - `CapDevN "4"`
  - `CapChanN "1"`
- `Include.init.File "/MediaTek/mt8391-evk/init.conf"`

**Dependencies**
- Depends on include path resolution for `init.conf`.
- Variables are consumed by `HiFi.conf` device PCM/channel templates.

**Integration role**
- Board-level parameterization layer.
- Centralizes PCM device indices and default capture channel count used across the use case.

**Risks**
- Wrong `PlayDevN`/`CapDevN` values misroute all default playback/capture endpoints.
- `CapChanN "1"` globally influences sections that reference it (notably `Headset`), potentially creating unexpected mono capture.

**Study notes**
- When porting to another MT8391-based design, this is the first file to retune (device numbers/channel defaults).
- Keep variable changes synchronized with real ALSA PCM enumeration (`aplay -l` / `arecord -l`).

