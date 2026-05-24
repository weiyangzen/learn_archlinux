# Research: sources/multimedia/alsa-ucm-conf/ucm2/Tegra/tegra-hda/tegra-hda-HiFi.conf

Source group: `group-023023-bd066499677b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/tegra-hda/tegra-hda-HiFi.conf`

### Purpose
Defines the Tegra HDA **HiFi** use-case details by importing HDMI codec logic and instantiating four HDMI output macros with per-port ALSA device mappings and priorities.

### Important symbols / configuration
- `Include.hdmi.File "/codecs/hda/hdmi.conf"`
  - Pulls in shared HDA HDMI macro/verb definitions (the local file relies on symbols from this include).
- `If.hdmi1` … `If.hdmi4`
  - Each block uses `Condition { Type AlwaysTrue }`, so all four outputs are always declared.
- `True.Macro.hdmiX.HDMI`
  - Macro invocations likely defined in included `hdmi.conf`.
  - Per-output parameters:
    - `Number`: logical HDMI index (`1..4`)
    - `Device`: ALSA PCM device IDs (`3, 7, 8, 9`)
    - `Priority`: selection precedence (`1100, 1200, 1300, 1400`)

### Dependencies
- Hard dependency on `/codecs/hda/hdmi.conf` for `HDMI` macro definition and behavior.
- Depends on kernel/driver exposing matching PCM device numbers on Tegra HDA.

### Integration role
Acts as the concrete HiFi topology for Tegra HDMI audio endpoints; this is the per-use-case payload referenced by the card-level `tegra-hda.conf`.

### Risks / gotchas
- `AlwaysTrue` enables all HDMI entries regardless of runtime detectability; if device numbering differs on a platform/kernel, routes may appear but fail.
- Static `Device` numbers are fragile across hardware revisions or driver changes.
- Priority ordering biases auto-selection toward `hdmi4` (highest `1400`) unless higher-level policy overrides.

### Study notes
- Verify how `Priority` is consumed by UCM policy on the target stack (PulseAudio/PipeWire interaction path).
- Cross-check `hdmi.conf` macro expansion to understand resulting `SectionDevice` names and verbs.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/tegra-hda/tegra-hda.conf`

### Purpose
Top-level UCM profile entry for Nvidia Tegra HDA card; declares syntax version and registers the `HiFi` use case.

### Important symbols / configuration
- `Syntax 6`
  - Indicates UCM2 syntax level expected by parser.
- `SectionUseCase."HiFi"`
  - `File "/Tegra/tegra-hda/tegra-hda-HiFi.conf"` links to the use-case implementation.
  - `Comment "Play HiFi quality Music"` is descriptive metadata.

### Dependencies
- Depends on existence and correctness of `/Tegra/tegra-hda/tegra-hda-HiFi.conf`.
- Consumed by ALSA UCM loader for the corresponding card name/path mapping.

### Integration role
Serves as the card-level entry point: when `HiFi` is selected, ALSA UCM loads the referenced HiFi config that defines actual HDMI endpoints.

### Risks / gotchas
- Only one declared use case (`HiFi`); no alternative scenarios (voice, low-power, etc.) in this file.
- Path correctness is critical; wrong include path breaks profile loading entirely.

### Study notes
- Confirm how this file is discovered (card name directory mapping under `ucm2/Tegra/tegra-hda/`).
- For troubleshooting load failures, start with syntax/version compatibility and referenced file path resolution.

