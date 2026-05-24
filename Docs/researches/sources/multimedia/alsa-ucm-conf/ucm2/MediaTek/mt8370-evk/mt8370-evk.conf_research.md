# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8370-evk/mt8370-evk.conf

Source group: `group-022973-d0bf31354b56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8370-evk/HiFi.conf`

**Purpose**
- Defines the `HiFi` UCM device topology for MT8370 EVK: playback/capture endpoints, per-device mixer programming (`EnableSequence`/`DisableSequence`), jack-aware routing, and priority-based default selection.

**Important symbols / configuration**
- Conditional outputs:
  - `If.HDMI` gated by `ControlExists` on `HDMI Jack`, exposes `SectionDevice."HDMI1"`.
  - `If.DP` gated by `ControlExists` on `DP Jack`, exposes `SectionDevice."HDMI2"` (commented as DP output).
- Output devices:
  - `Speaker` and `Headphones` both on `PlaybackPCM "hw:${CardId},0"` with conflict mutual exclusion.
  - `HDMI1`/`HDMI2` both on `PlaybackPCM "hw:${CardId},5"` and mux controls (`HDMI_OUT_MUX`, `DPTX_OUT_MUX`).
  - `Line2` (`hw:${CardId},2`) and `Line4` I2S out (`hw:${CardId},6`, 8ch).
- Input devices:
  - `Headset` vs `Mic1` conflict around `PGA_L_Mux` source select (`AIN1` vs `AIN0`) on `CapturePCM "hw:${CardId},10"`.
  - `Mic2` digital mic on `hw:${CardId},14` (2ch).
  - `Line1` PCM in on `hw:${CardId},8`; `Line3` I2S in on `hw:${CardId},11`.
- Priority ordering affects route preference:
  - Playback: Headphones 500 > Speaker 400 > HDMI/DP 300 > Line2 200 > Line4 100.
  - Capture: Headset 500 > Mic1 400 > Mic2 300 > Line1 200 > Line3 100.

**Dependencies**
- ALSA UCM2 syntax and runtime (`alsaucm`/libasound UCM parser).
- Kernel ASoC driver must expose all referenced mixer controls and PCM device numbers.
- Jack detection controls (`HDMI Jack`, `DP Jack`, `Headphone Jack`, `Headset Mic Jack`) must exist/match names exactly.

**Integration role**
- This is the per-use-case device map consumed by `mt8370-evk.conf` via `SectionUseCase."HiFi"`.
- Encodes board policy for endpoint arbitration (conflicts + priorities) and concrete mixer programming for route activation.

**Risks**
- Hardcoded PCM indices (`0,2,5,6,8,10,11,14`) are brittle if driver DAI/PCM numbering changes.
- Control value style mismatch risk (`1/0` vs `Connect/Disconnect` used elsewhere) if control enums differ.
- `SectionDevice."HDMI2"` naming for DP may confuse userspace policy layers expecting distinct naming semantics.
- Missing `DisableSequence` for some capture paths (e.g., `Headset`, `Mic1`) may leave prior mux state persistent.

**Study notes**
- Verify control enum types with `amixer contents` on target board; ensure integer/enumerated values align.
- Confirm jack controls actually appear as CARD iface controls; otherwise conditional HDMI/DP devices never materialize.
- Check how session managers (PipeWire/WirePlumber/UCM consumers) interpret conflicting devices and priorities for auto-switch.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8370-evk/mt8370-evk.conf`

**Purpose**
- Top-level UCM card config for MT8370 EVK: declares syntax version, registers `HiFi` use case file, and applies global `BootSequence` mixer initialization.

**Important symbols / configuration**
- `Syntax 4`: requires UCM syntax v4 support.
- `SectionUseCase."HiFi"` points to `/MediaTek/mt8370-evk/HiFi.conf`.
- `BootSequence` sets baseline routing and gains:
  - Core path defaults (`HP Mux`, `LOL Mux`, ADC/PGA muxes).
  - HDMI/DP mux defaults (`HDMI_OUT_MUX Connect`, `DPTX_OUT_MUX Disconnect`).
  - ETDM in/out clock sources (`a1sys_a2sys`).
  - Initial analog gains (`Lineout Volume 10`, `Headset Volume 2`, `PGA1 Volume 4`).
  - Large set of `Oxxx Iyyy Switch on` entries likely programming SoC interconnect/crossbar matrix paths.

**Dependencies**
- Relies on all named controls being present and writable at boot-time by ASoC machine/codec drivers.
- Requires referenced `HiFi.conf` path to be installed in UCM directory structure.
- Runtime components must support UCM boot verb execution order.

**Integration role**
- Entry point for the card profile: selects available use cases and establishes safe known-good signal graph before per-device activation.
- Provides board-specific static fabric setup likely required for downstream PCM endpoints in `HiFi.conf` to function.

**Risks**
- Boot-time hardwiring many switches to `on` can increase power usage or leak unintended paths if matrix semantics change.
- If any single `cset` fails due to control rename/removal, boot initialization may be partially applied, causing non-obvious audio failures.
- Mixed semantic values (`Connect/Disconnect` here vs numeric in `HiFi.conf`) can break across driver control type changes.
- Fixed gain defaults may be unsafe/suboptimal across different codecs/revisions.

**Study notes**
- Map `Oxxx Iyyy` switches to hardware audio fabric documentation to understand mandatory vs legacy routes.
- Validate idempotency: run `alsaucm` boot repeatedly and compare control state diffs.
- Regression-check after kernel/ASoC updates: control renames and PCM/control index drift are the highest-probability breakpoints.

