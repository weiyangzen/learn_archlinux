# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-hda-dsp/sof-skl_hda_card.conf

Source group: `group-023194-8e76a19d5ecf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-hda-dsp/sof-hda-dsp.conf`

- **Purpose**
  - Top-level ALSA UCM2 card profile for SOF HDA DSP platforms.
  - Establishes default device variables, conditional DMIC behavior, HiFi use case wiring, LED handling, and HDMI IEC61937 persistence.

- **Important symbols / configuration**
  - `Syntax 7`: UCM syntax version.
  - Includes:
    - `/common/ctl/led.conf`
    - `/lib/card-init.conf`
    - `dsp.conf`
    - `/HDA/init.conf`
    - `/common/pcm/hdmi.conf`
  - `Define` defaults:
    - `DeviceMic="Mic"`, `DeviceDmic=""`, `Iec61937Pcms1=""`.
  - `DefineRegex.Iec61937Pcms`: extracts `iec61937-pcm:<csv>` from `${CardComponents}`.
  - `If.devdmic` (trigger: `cfg-dmics:` in card components):
    - remaps internal mic names (`DeviceDmic="Mic1"`, `DeviceMic="Mic2"`),
    - detaches mic LED from simple `Capture Switch`,
    - runs `nhlt-dmic-info` to generate `${var:LibDir}/dmics-nhlt.json`.
  - `SectionUseCase."HiFi"` -> `/Intel/sof-hda-dsp/HiFi.conf`.
  - `If.PlatformMuteLed`: attaches speaker LED to `Master Playback Switch` on `dell-laptop|msi-ec`.
  - `If.dmic` + `ControlExists` for `Dmic0`:
    - boot sets `Dmic0 Capture Volume` to `70%`, switch `on`,
    - applies DSP boot macros: EQ/DRC/Beamformer.
  - HDMI mapping macros for dev IDs `3/4/5`; optional save macro when IEC61937 set contains those IDs.

- **Dependencies**
  - Strong reliance on macros/functions defined in included files (`SetLED`, `SofEqBootSetup`, `SofDrcBootSetup`, `SofBeamformerBootSetup`, `HdmiPCMSave`, `Iec61937Devices`).
  - Runtime dependency on `CardComponents` content and ALSA control names existing exactly as referenced.
  - External helper binary: `nhlt-dmic-info`.

- **Integration role**
  - Acts as orchestration layer: hardware detection -> variable binding -> control init -> use-case entrypoint.
  - Bridges SOF/HDA core setup with board/vendor-specific LED semantics and HDMI passthrough persistence.

- **Risks**
  - Fragile string/regex matching (`cfg-dmics:`, `iec61937-pcm:` format) can silently skip intended paths.
  - Hardcoded control names (`Dmic0 Capture Volume/Switch`, `Master Playback Switch`) may fail on variant codecs.
  - Vendor LED path check tied to specific platform identifiers; unsupported vendors get no mute LED integration.

- **Study notes**
  - Trace macro definitions in included files first; most behavior is delegated there.
  - Validate how `${var:Iec61937Pcms1}` is populated (regex capture propagation).
  - Compare with other SOF card profiles to see whether this file is canonical template or board override.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-hda-dsp/sof-skl_hda_card.conf`

- **Purpose**
  - Same functional role as above: UCM2 profile for a SOF/HDA card variant (name suggests SKL HDA card).

- **Important symbols / configuration**
  - Content is effectively identical to `sof-hda-dsp.conf` in this work item:
    - same includes, defines, regex, DMIC logic, HiFi section, LED/platform handling, Dmic0 boot setup, HDMI IEC61937 macros/condition.

- **Dependencies**
  - Same dependency surface: included macro libraries, ALSA control naming, `CardComponents`, and `nhlt-dmic-info`.

- **Integration role**
  - Likely an alias/variant entrypoint using identical policy, potentially selected by card name matching elsewhere in UCM discovery.

- **Risks**
  - Duplication risk: future fixes may be applied to one file and missed in the other.
  - Same runtime fragility points as the first file (regex and control-name assumptions).

- **Study notes**
  - Confirm whether both files are intentionally duplicated for compatibility naming.
  - If maintaining, consider whether shared include/template indirection exists to reduce drift.

