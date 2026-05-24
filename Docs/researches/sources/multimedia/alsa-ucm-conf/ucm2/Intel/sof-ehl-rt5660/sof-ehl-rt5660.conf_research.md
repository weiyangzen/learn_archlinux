# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-ehl-rt5660/sof-ehl-rt5660.conf

Source group: `group-022959-b72cfdf7b8b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [Hdmi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-ehl-rt5660/Hdmi.conf)
- **Purpose:** Defines four HDMI/DP playback UCM devices (`HDMI1`..`HDMI4`) for Elkhart Lake, each mapped to a distinct ALSA PCM device.
- **Important symbols/configuration:**
  - `SectionDevice."HDMI1"`..`"HDMI4"` with `PlaybackPCM` as `hw:${CardId},3/4/5/6`.
  - `PlaybackPriority`: `500` for HDMI1, `600` for HDMI2-4.
  - Per-device `If.1` with `Condition { Type ControlExists }` to choose jack control name variant:
    - `"HDMI/DP,pcm=X Jack"` vs `"HDMI/DP, pcm=X Jack"` (space after comma).
- **Dependencies:**
  - Requires ALSA controls exposing HDMI jack kcontrols with one of the two naming formats.
  - Depends on `${CardId}` substitution from UCM runtime.
- **Integration role:**
  - Imported by `HiFi.conf` via `Include.hdmi.File`, extending HiFi use case with HDMI outputs.
  - Enables jack-aware port availability for policy layers (e.g., route selection based on plugged display).
- **Risks:**
  - If neither jack-control name exists, jack detection is ineffective even if PCM exists.
  - Priority asymmetry (`500` vs `600`) can affect auto-selection ordering in policy managers.
- **Study notes:**
  - The dual-name fallback is a compatibility shim for kernel/control naming drift.
  - PCM indices imply codec/machine-driver-specific HDMI pin ordering; verify against card topology when debugging silent outputs.

### [HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-ehl-rt5660/HiFi.conf)
- **Purpose:** Defines the primary HiFi verb devices for speaker/line playback and microphone capture paths on `sof-ehl-rt5660`.
- **Important symbols/configuration:**
  - `SectionVerb {}` present but empty (verb exists without extra verb-level sequences).
  - `SectionDevice."Speaker"` and `"Line"` are mutually exclusive via `ConflictingDevice`.
  - Mixer toggles via `EnableSequence`/`DisableSequence`:
    - Speaker: `"Speaker Switch"`.
    - Lineout: `"Line Out Switch"`.
    - Headset mic: `"Headset Mic2 Switch"`.
  - Capture devices:
    - `"Mic"` uses `CapturePCM "hw:${CardId},1"` with priority `100`.
    - `"Headset"` uses `CapturePCM "hw:${CardId}"` with priority `200`.
  - Includes HDMI devices with `Include.hdmi.File "/Intel/sof-ehl-rt5660/Hdmi.conf"`.
- **Dependencies:**
  - Requires mixer controls with exact names used in `cset`.
  - Depends on card exposing base PCM and capture subdevice `,1`.
- **Integration role:**
  - Implements concrete device behavior for the `HiFi` use case referenced by top-level UCM.
  - Combines analog/I2S endpoints with imported digital HDMI endpoints in one verb.
- **Risks:**
  - Exact-string kcontrol dependency is brittle across codec driver revisions.
  - Empty `SectionVerb` means no shared startup/shutdown sequencing; all behavior is per-device.
  - Headset capture on base `hw:${CardId}` may conflict with expectations if platform maps headset mic elsewhere.
- **Study notes:**
  - Priority values define preferred endpoint ordering, not hard routing.
  - `ConflictingDevice` is key for preventing simultaneous speaker + lineout enable.

### [sof-ehl-rt5660.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-ehl-rt5660/sof-ehl-rt5660.conf)
- **Purpose:** Top-level UCM profile for Intel Elkhart Lake + RT5660 in I2S mode; declares syntax, use case entry, and baseline mixer defaults.
- **Important symbols/configuration:**
  - `Syntax 3` (UCM v3-style file).
  - `SectionUseCase."HiFi"` points to `"/Intel/sof-ehl-rt5660/HiFi.conf"`.
  - `SectionDefaults` enables DAC/recmix path switches (`DAC1 MIX*`, `Stereo DAC MIX*`, `LOUT MIX`, `RECMIX* BST2`).
- **Dependencies:**
  - Requires machine-driver/codec controls matching all `SectionDefaults` `cset` names.
  - Depends on included `HiFi.conf` (which in turn includes `Hdmi.conf`).
- **Integration role:**
  - Acts as profile root consumed by ALSA UCM loader; all runtime device/verb behavior fans out through `HiFi.conf`.
  - `SectionDefaults` establishes always-on internal signal paths that per-device sequences build on.
- **Risks:**
  - Any missing default control can break initialization or leave partial routes.
  - Always-on defaults may increase power usage or expose unintended routing if not balanced by per-device controls.
- **Study notes:**
  - Debug order: load top-level profile -> verify `SectionDefaults` apply cleanly -> validate HiFi device toggles -> validate HDMI jack controls.

