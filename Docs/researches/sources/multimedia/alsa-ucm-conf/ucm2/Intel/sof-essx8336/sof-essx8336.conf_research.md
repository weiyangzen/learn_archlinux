# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-essx8336/sof-essx8336.conf

Source group: `group-022960-a00e215551ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-essx8336/Hdmi.conf`

**Purpose**
- Declares HDMI playback endpoints for the `sof-essx8336` UCM profile by reusing shared HDMI macros from `/codecs/hda/hdmi.conf`.

**Important symbols / configuration**
- `Include.hdmi.File "/codecs/hda/hdmi.conf"`: pulls in macro/template definitions (not shown here).
- Three unconditional blocks (`If.hdmi1/2/3` with `AlwaysTrue`) define HDMI devices:
  - HDMI 1: `Device 5`, `Priority 500`
  - HDMI 2: `Device 6`, `Priority 600`
  - HDMI 3: `Device 7`, `Priority 700`
- `Number` appears to be logical HDMI port index used by the included macro.

**Dependencies**
- Hard dependency on `/codecs/hda/hdmi.conf` macro names (`Macro.*.HDMI`).
- Assumes ALSA device nodes `hw:${CardId},5/6/7` are valid on this platform family.

**Integration role**
- Included by `HiFi.conf`; extends the base analog use case with HDMI PCM endpoints.

**Risks**
- Static mapping to devices `5/6/7` can break if kernel/topology enumerates HDMI PCM devices differently.
- `AlwaysTrue` means no runtime capability guard in this file; validity is delegated to included macro behavior.

**Study notes**
- Compare with other Intel SOF UCM HDMI mappings to verify whether `5/6/7` is platform-standard or board-specific.
- Inspect `/codecs/hda/hdmi.conf` to confirm how unavailable HDMI pins are handled.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-essx8336/HiFi.conf`

**Purpose**
- Defines the main HiFi use case devices (speaker, headphones, headset mic, analog mic, optional DMIC) and their enable/disable mixer sequences.

**Important symbols / configuration**
- `SectionVerb.EnableSequence`: global startup safety reset (`disdevall` + explicit switch-off for HP/headset/internal mic/DAC mono mix).
- `If.amic`: when `DeviceDmic` is empty, creates analog `Mic` device.
  - Enables `Differential Mux lin1-rin1` + `Internal Mic Switch`.
- `If.dmic` (`False.SectionDevice."${var:DeviceDmic}"`): when `DeviceDmic` is set, defines digital mic capture on `hw:${CardId},1`.
  - Optional `CaptureChannels 4` if `CardComponents` matches `cfg-dmics:[34]`.
- `SectionDevice."Speaker"` and `"Headphones"`:
  - Mutual conflict.
  - Both use `PlaybackPCM "hw:${CardId}"` and `Headphone Mixer`/`DAC`.
  - Headphones add jack detection/mute linkage: `JackControl "Headphone Jack"`, `JackHWMute "Speaker"`.
- `SectionDevice."Headset"`:
  - Capture path with `Headset Mic Switch` and forces `Digital Mic Mux` to `dmic disable`.
  - Conditionally conflicts with analog `Mic` only when no DMIC is configured.
- Includes HDMI device definitions via `Include.hdmi.File "/Intel/sof-essx8336/Hdmi.conf"`.

**Dependencies**
- Variable contract from top-level profile: `${var:DeviceDmic}`, `${CardId}`, `${CardComponents}`.
- Mixer control names must match kernel codec driver controls (ES8336/ES8316-related path naming).
- Depends on included HDMI file for digital display outputs.

**Integration role**
- Functional policy layer for the `HiFi` use case referenced by `sof-essx8336.conf`.
- Bridges analog codec routing, headset jack policy, DMIC detection, and HDMI expansion.

**Risks**
- Control-name fragility: any kernel/control rename breaks sequences.
- `DeviceDmic` naming (`"Mic"`) may be semantically confusing: DMIC device can share generic mic label.
- Forced `Digital Mic Mux 'dmic disable'` in headset enable sequence is intentional but easy to regress if modified.

**Study notes**
- Validate actual control list with `amixer controls` on target hardware.
- Confirm DMIC channel policy (`4` for `cfg-dmics:[34]`) against topology and user-space expectations.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-essx8336/sof-essx8336.conf`

**Purpose**
- Top-level UCM profile entry for this card: syntax version, boot-time mixer initialization, DMIC capability detection, and HiFi use-case binding.

**Important symbols / configuration**
- `Syntax 6`: selects UCM grammar/version.
- `BootSequence`: initializes codec routing/volumes and capture defaults:
  - Enables left/right headphone mixer DAC switches.
  - Sets `Digital Mic Mux` to `0` (`dmic disable` per comment).
  - Playback volumes: headphone/mixer `100%`, DAC `60%`.
  - Source mux: `DAC Source Mux 0` (LDATA->LDAC, RDATA->RDAC).
  - Disables ALC; sets `ADC Capture Volume 60%`.
- `Define.DeviceDmic ""` then `If.devdmic`:
  - If `CardComponents` contains `cfg-dmics:`, sets `DeviceDmic` to `"Mic"`.
- `SectionUseCase."HiFi"` links to `/Intel/sof-essx8336/HiFi.conf`.
- Extra conditional boot tweak:
  - If DMIC exists and control `Dmic0 Capture Volume` exists, set it to `70%`.

**Dependencies**
- Relies on `${CardComponents}` string content for feature detection.
- Depends on control existence and semantics from SOF + codec driver.
- Pulls use-case behavior from `HiFi.conf`.

**Integration role**
- Entry point that prepares hardware state before any verb/device activation and selects which capture devices are exposed downstream.

**Risks**
- Percent-based volume defaults may be too high/low for some boards; can affect UX/noise floor.
- Capability detection by substring (`cfg-dmics:`) is coarse; malformed component strings could misclassify DMIC presence.
- Mixed numeric/string values for mux controls (`0` vs textual selector elsewhere) require driver-consistent enum mapping.

**Study notes**
- Verify how `CardComponents` is populated on all intended kernels/topologies.
- Check whether boot-time `Digital Mic Mux 0` and headset-time `'dmic disable'` are equivalent on all codec revisions.

