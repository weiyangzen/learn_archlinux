# Research: sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/max98090/HiFi.conf

Source group: `group-023013-b36662f51311`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/max98090/HiFi.conf`

**Purpose**
- Defines the `HiFi` UCM2 use-case behavior for a Rockchip/MAX98090 audio card: baseline mixer setup (`SectionVerb`) plus per-endpoint device routing (`SectionDevice` blocks).

**Important symbols / configuration**
- `SectionVerb.Value.MinBufferLevel "512"`: baseline buffering hint for the use case.
- `SectionVerb.EnableSequence`: large init sequence configuring:
  - Speaker playback path defaults on, headphone path defaults off.
  - EQ/biquad features disabled; filter mode set to `Music`.
  - Capture path defaults to internal mic chain (`DMIC Mux=DMIC`, `Int Mic Switch on`, `Headset Mic Switch off`) with ADC gain/volume settings.
  - DC blocking enabled for record/playback paths.
- Device blocks and priorities:
  - `Speaker` (`PlaybackPriority 100`, `PlaybackPCM "hw:${CardId}"`, volume control `Speaker Volume`).
  - `Headphones` (`PlaybackPriority 200`, jack-aware via `JackControl "Headphone Jack"`).
  - `HDMI` (`PlaybackPriority 300`, `PlaybackPCM "hw:${CardId},1"`, `JackControl "HDMI Jack"`).
  - `Mic` (`CapturePriority 100`, internal mic toggle).
  - `Headset` (`CapturePriority 200`, switches from internal mic to headset mic and flips `DMIC Mux` to `ADC`).

**Dependencies**
- ALSA UCM2 parser (`Syntax 2` referenced in parent file).
- Kernel/codec controls must exist with exact names used in `cset` commands (e.g., `Headphone Left Switch`, `DMIC Mux`, `HDMI Switch`).
- Relies on ALSA card ID interpolation `${CardId}` and expected PCM device indices (`0` and `1`).

**Integration role**
- Acts as the concrete behavior implementation for the Rockchip Veyron `HiFi` use case, defining how userspace profile selection maps to low-level codec mixer changes and PCM target selection.

**Risks / fragility**
- High sensitivity to control-name drift across kernel/codec versions; any missing/renamed kcontrol can break route activation.
- Hardcoded gain values (`MIC2 Volume`, ADC boosts/volumes) may be suboptimal per board variant.
- `DMIC Mux` toggling between `DMIC` and `ADC` assumes fixed signal topology.
- Duplicate speaker mixer `cset` lines in `SectionVerb` are harmless but suggest config drift and can obscure intent.

**Study notes**
- Priorities (`100/200/300`) indicate fallback/preference order inside UCM device selection logic.
- `JackControl` marks jack-detect-capable outputs; useful when tracing auto-switch behavior.
- The `Headset` capture profile is the key route-change sequence for external mic insertion.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/max98090/max98090.conf`

**Purpose**
- Top-level UCM profile entry for the card, declaring syntax and mapping the `HiFi` use case to its implementation file.

**Important symbols / configuration**
- `Syntax 2`: UCM2 format.
- `Comment "Rockchip Veyron card"`: identifies target platform/card family.
- `SectionUseCase."HiFi"`:
  - `File "/Rockchip/max98090/HiFi.conf"`
  - `Comment "Default"`

**Dependencies**
- Depends directly on `HiFi.conf` path correctness within UCM search layout.
- Requires ALSA userspace to load this card profile and resolve UCM includes.

**Integration role**
- Minimal dispatcher/manifest file: exposes a single default use case and delegates all routing logic to `HiFi.conf`.

**Risks / fragility**
- Single-use-case design; no alternate use-case fallback if `HiFi.conf` fails.
- Absolute-style UCM include path must match package install layout exactly.

**Study notes**
- This file is intentionally small; meaningful behavior analysis should focus on `HiFi.conf`.
- For debugging profile-load issues, verify this file is discovered first, then confirm referenced include path resolution.

