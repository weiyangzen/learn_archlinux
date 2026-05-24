# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-hda-dsp/sof-hda-dsp.conf

Source group: `group-022962-d48655c15223`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-hda-dsp/Hdmi.conf`
- **Purpose**: Declares HDMI PCM endpoints for `sof-hda-dsp` by reusing codec-level HDMI logic and instantiating 3 HDMI outputs.
- **Important symbols/config**
  - `Include.hdmi.File "/codecs/hda/hdmi.conf"`: imports shared HDMI macro definitions.
  - `If.hdmi1/2/3` with `AlwaysTrue`: unconditional creation of HDMI mappings.
  - `True.Macro...HDMI { Number N; Device D; Priority P; }`: maps HDMI logical number to ALSA device (`3/4/5`) with increasing priorities (`500/600/700`).
- **Dependencies**: Requires `/codecs/hda/hdmi.conf` macro implementation and matching PCM devices on the card.
- **Integration role**: Included by `HiFi.conf` to expose HDMI playback devices in the verb.
- **Risks**
  - `True.Macro.hdmi1.HDMI` label is reused in all three blocks (likely benign labeling, but confusing for maintainers).
  - `AlwaysTrue` assumes all 3 HDMI devices exist; absent hardware may rely on downstream handling.
- **Study notes**: Verify how `HDMI` macro handles missing devices and whether macro-instance labels need uniqueness.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-hda-dsp/HiFi-sof.conf`
- **Purpose**: Adds SOF DSP post-processing controls (DRC/EQ FIR/IIR) into analog playback device sections (headphone/speaker).
- **Important symbols/config**
  - `DefineMacro.SofAnalogPlaybackControl`: builds endpoint-specific control/blob variable names dynamically.
  - `If.endpoint_with_drc` (`ControlExists` on DRC switch): applies DRC switch + DRC/IIR/FIR blobs in `EnableSequence`.
  - Fallback `False.If.endpoint_with_eq`: applies IIR/FIR only when DRC controls are absent.
  - `If.hp` / `If.spk`: conditionally merges into `SectionDevice."Headphones"` and `"Speaker"` when `hpvol/spkvol` vars are empty.
  - Headphone uses `drcswitch=off`; speaker uses `drcswitch=on`.
- **Dependencies**: Depends on variables/control names defined in `dsp.conf` and on sections coming from `/HDA/HiFi-analog.conf`.
- **Integration role**: Included by `HiFi.conf` to extend base HDA analog routes with SOF-specific DSP programming.
- **Risks**
  - Control-name mismatch across firmware/topology can silently skip tuning (guarded by `ControlExists`).
  - Blob paths/values are indirect; wrong variable expansion can apply wrong tuning.
- **Study notes**: Trace variable origin (`PostMixerAnalogPlayback*`) in `dsp.conf` and confirm endpoint naming (`Headphone`, `Speaker`) exactly matches target controls.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-hda-dsp/HiFi.conf`
- **Purpose**: Defines HiFi verb behavior, pulls analog/SOF/HDMI sub-configs, and conditionally defines Digital Mic capture device.
- **Important symbols/config**
  - `SectionVerb.EnableSequence [ disdevall "" ]`: resets/cleans device state when enabling verb.
  - Includes:
    - `/HDA/HiFi-analog.conf` (base analog devices)
    - `HiFi-sof.conf` (SOF DSP overlays)
    - `/Intel/sof-hda-dsp/Hdmi.conf` (HDMI devices)
  - `If.dmic`: if `DeviceDmic` is set, creates `SectionDevice."${var:DeviceDmic}"` with:
    - `CapturePCM "hw:${CardId},6"`
    - optional `CaptureChannels` logic from `CardComponents` regex and `SOFIPCVer`
    - capture mixer/volume/switch mapping via `ControlExists` (`Dmic0...` vs legacy `PGA10...` names).
- **Dependencies**: Relies on vars from top-level card file (`DeviceDmic`, `DeviceMic`) and SOF IPC info from `dsp.conf`.
- **Integration role**: Central per-verb assembly file used by top-level `sof-hda-dsp.conf`.
- **Risks**
  - Hardcoded DMIC PCM device `6` may vary on unusual topologies.
  - Channel count inference depends on `CardComponents` string format (`cfg-dmics:*`).
- **Study notes**: Validate expected DMIC controls across firmware versions and confirm IPC3/IPC4 mono/stereo assumptions.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-hda-dsp/dsp.conf`
- **Purpose**: Core SOF DSP variable/control/blob configuration layer; detects control namespace (IPC3/IPC4/HDA/SDW), selects blob defaults, and defines reusable boot/setup macros.
- **Important symbols/config**
  - DMI detection:
    - `SOFVendor/SOFProduct` from sysfs with fallback to board fields.
  - Default `Define` block initializes all control names to `"N/A"`/empty-safe defaults.
  - IPC/control detection:
    - `If.SOFHdaIpc4` / `If.SOFSdwIpc4` sets IPC version and control names.
    - fallback sets IPC3 eq control names (`EQIIR1.0...`, `EQFIR1.0...`).
    - separate probes for DMIC and MicArray processing controls.
  - Blob path and defaults:
    - `BlobPath "${ConfTopDir}/blobs/sof/${var:SOFIPCVer}"`.
    - speaker/headphone defaults assigned; DMIC/SDW defaults intentionally empty.
  - Product/user override include:
    - prefers user config if readable, else product config.
  - Macros:
    - `SofDrcBootSetup`, `SofBeamformerBootSetup`, `SofEqBootSetup` with `ControlExists` guards and optional `FixedBootSequence` blob load.
- **Dependencies**: Sysfs DMI files, ALSA control namespace, blob files under `blobs/sof/*`, and optional product/user conf files.
- **Integration role**: Loaded early by `sof-hda-dsp.conf`; exports variables/macros consumed by HiFi and boot sequences.
- **Risks**
  - Heavy dependence on exact control names; firmware/topology drift can disable processing silently.
  - Missing blob files in selected IPC path can break intended tuning (though many defaults are pass/empty).
  - DMI-based config selection can fail if vendor/product strings differ from expected naming convention.
- **Study notes**: This is the primary compatibility shim between UCM and varying SOF topologies; start here when DSP controls or blobs are not applied.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-hda-dsp/sof-hda-dsp.conf`
- **Purpose**: Top-level card profile entry: sets syntax, imports shared modules, defines use case, initializes DMIC/LED/HDMI behaviors, and runs SOF boot macros.
- **Important symbols/config**
  - `Syntax 7`.
  - Includes:
    - LED control helper, generic card-init, and `dsp.conf`.
    - `HiFi` use case -> `/Intel/sof-hda-dsp/HiFi.conf`.
    - HDA init and common HDMI PCM helpers.
  - Base vars: `DeviceMic`, `DeviceDmic`, `Iec61937Pcms1`.
  - Regex extraction `Iec61937Pcms` from `CardComponents`.
  - `If.devdmic` (when `cfg-dmics:` present):
    - remaps devices (`Mic1`/`Mic2`), attaches LED detach macro, runs `-nhlt-dmic-info`.
  - DMIC boot setup (`If.Dmic0`):
    - sets initial volume/switch and invokes SOF EQ/DRC/Beamformer boot macros.
  - HDMI IEC61937 save:
    - maps HDMI dev 3/4/5 and saves config when passthrough-capable devices present.
- **Dependencies**: Shared includes (`/common`, `/lib`, `/HDA`), `dsp.conf` macros/vars, `CardComponents` metadata, and helper binary `-nhlt-dmic-info`.
- **Integration role**: Entry point for this card profile; orchestrates initialization and links all subordinate configs.
- **Risks**
  - External helper command availability (`-nhlt-dmic-info`) is assumed.
  - Boot-time control writes (`Dmic0 Capture Volume/Switch`) assume controls exist and naming is stable.
  - HDMI IEC61937 behavior depends on correct `CardComponents` encoding and regex extraction.
- **Study notes**: For end-to-end behavior, trace load order here first, then drill into `dsp.conf` (vars/macros) and `HiFi.conf` (device sections).

