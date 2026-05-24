# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/apq8096/HDMI.conf

Source group: `group-022991-0d39471c2707`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/apq8096/HDMI.conf`

**Purpose**
Defines the `HDMI` UCM verb/device for APQ8096 (DB820c), enabling a simple digital playback route via one mixer control.

**Important symbols/config**
- `SectionVerb`
  - `EnableSequence` / `DisableSequence`: toggles `HDMI Mixer MultiMedia1` (`1`/`0`).
  - `Value.TQ "HiFi"`: marks tone/quality profile label.
- `SectionDevice."HDMI"`
  - `PlaybackPriority 200`: high preference output device.
  - `PlaybackPCM "hw:${CardId}"`: card-level PCM target (no explicit subdevice suffix).

**Dependencies**
- ALSA UCM2 parser (`Syntax 2` declared in parent file).
- Kernel/codec control names must exactly exist: `HDMI Mixer MultiMedia1`.
- `${CardId}` substitution provided by ALSA runtime.

**Integration role**
Acts as a dedicated HDMI playback use case; can be selected independently from analog HiFi flow. Priority suggests it may be preferred when available.

**Risks**
- Hard-coded control name is brittle across kernel/audio driver variants.
- `PlaybackPCM` without explicit device index depends on card default mapping.
- Minimal sequencing (single cset) may be insufficient on boards with additional HDMI path gates.

**Study notes**
- Compare with board DTS/ASoC routing to verify `MultiMedia1` endpoint.
- Check whether HDMI hotplug/profile switching expects extra controls (EDID/IEC958-related paths are not represented here).

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/apq8096/HiFi.conf`

**Purpose**
Defines analog “HiFi” playback/capture setup for DB820c headset/headphone path over SLIMbus, including verb-wide baseline routing plus per-device controls.

**Important symbols/config**
- `SectionVerb` baseline enables:
  - RX path setup: `SLIM RX5/6 MUX -> AIF4_PB`, `RX INT1_2/INT2_2` mappings.
  - Playback gain: `RX5/6 Digital Volume 68` (commented as 0 dB).
  - Mixer enable: `SLIMBUS_6_RX Audio Mixer MultiMedia2 1`.
  - Capture path setup: `MultiMedia3 Mixer SLIMBUS_0_TX 1`, `AIF1_CAP Mixer SLIM TX0 1`, `SLIM TX0 MUX DEC0`, AMIC/ADC2 chain.
- `SectionDevice."Headphones"`
  - Playback-focused subset; `PlaybackPCM "hw:${CardId},1"`, `PlaybackPriority 100`.
  - Disable sequence mutes volumes and resets RX muxes.
- `SectionDevice."Headset"`
  - Capture-focused subset; `CapturePCM "hw:${CardId},2"`, `CaptureChannels 1`, `CapturePriority 100`.
  - Enables TX mixer/capture mux and analog mic chain.

**Dependencies**
- Qualcomm WCD/ASoC control namespace (all `cset name='...'` controls must exist).
- Expected PCM device numbering: playback on `,1`, capture on `,2`.
- SLIMbus links and backend DAIs (`AIF4_PB`, `DEC0`, `SLIMBUS_0_TX`, `SLIMBUS_6_RX`).

**Integration role**
Primary non-HDMI audio use case; combines output (`Headphones`) and input (`Headset`) devices under one verb, allowing policy managers to open playback and capture endpoints with explicit priorities.

**Risks**
- Duplicate/overlapping setup between `SectionVerb` and devices can cause ordering sensitivity or redundant writes.
- Fixed gain values (`68`, `12`) are hardware-specific; wrong calibration can clip or under-drive.
- Disabling only parts of route may leave residual state if multiple devices are active concurrently.
- Hard-coded PCM indices are fragile if ALSA card topology changes.

**Study notes**
- Validate control existence with `amixer -c <card> controls`.
- Confirm `RX5/6 Digital Volume 68 == 0 dB` against codec TLV metadata.
- Test simultaneous headphone playback + headset capture to detect route conflicts.
- Review whether verb-level capture setup should be moved solely to `Headset` for cleaner separation.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/apq8096/apq8096.conf`

**Purpose**
Top-level UCM profile index for APQ8096; declares syntax version and maps user-visible use cases to include files.

**Important symbols/config**
- `Syntax 2`: uses UCM2 format.
- `SectionUseCase."HiFi"` -> `File "/Qualcomm/apq8096/HiFi.conf"`.
- `SectionUseCase."HDMI"` -> `File "/Qualcomm/apq8096/HDMI.conf"`.

**Dependencies**
- Relative include resolution in alsa-ucm-conf tree.
- Referenced files must be present and parse cleanly.

**Integration role**
Entry point loaded by ALSA UCM for this card; governs available scenarios exposed to higher-level audio policy (PulseAudio/PipeWire/ALSA use-case selection).

**Risks**
- If file paths or use-case names drift from package layout/policy expectations, profile loading fails or features disappear.
- Only two use cases exposed; no explicit fallback/voice/low-power variants.

**Study notes**
- Confirm card longname/id mapping selects this profile in target distro packaging.
- Audit whether additional board variants share APQ8096 but require separate UCM overlays.

