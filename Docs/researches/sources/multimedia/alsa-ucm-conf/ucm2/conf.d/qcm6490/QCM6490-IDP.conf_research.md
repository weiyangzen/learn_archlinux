# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/qcm6490/QCM6490-IDP.conf

Source group: `group-023175-229ac80bfd4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/qcm6490/QCM6490-IDP.conf`

### Purpose
Top-level ALSA UCM2 card profile entry for the Qualcomm `QCM6490-IDP` platform. It defines the exposed use case(s), applies initial mixer settings at boot, and pulls in shared initialization fragments.

### Important Symbols / Configuration
- `Syntax 4`
  - Declares UCM syntax version expected by parser.
- `SectionUseCase."HiFi"`
  - Registers a single use case named `HiFi`.
  - Delegates detailed route/device setup to:
    - `/Qualcomm/qcm6490/QCM6490-IDP/HiFi.conf`
  - Comment: `"HiFi quality Music"`.
- `BootSequence [...]`
  - Immediate control writes (`cset`) on startup:
    - `HPHL Volume = 20`
    - `HPHR Volume = 20`
    - `ADC2 Volume = 10`
  - These are baseline analog/digital gain defaults.
- `Include.*.File`
  - Includes common and codec/macro init snippets:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/codecs/wcd937x/init.conf`
    - `/codecs/wsa883x/init.conf`
    - `/codecs/qcom-lpass/wsa-macro/init.conf`
    - `/codecs/qcom-lpass/rx-macro/init.conf`

### Dependencies
- UCM runtime capable of `Syntax 4`.
- Presence of referenced include files and `HiFi.conf` at expected UCM path roots.
- Kernel/ASoC control names must match exactly:
  - `HPHL Volume`, `HPHR Volume`, `ADC2 Volume`.
- Audio codec stack implied by includes:
  - `wcd937x`, `wsa883x`, and Qualcomm LPASS macro components.

### Integration Role
Acts as the board-specific entrypoint in UCM2 for this hardware variant. It composes:
1. A user-facing playback/capture use case (`HiFi`).
2. Early mixer defaults (`BootSequence`).
3. Shared low-level card/codec initialization through reusable include fragments.

### Risks / Fragility
- Hardcoded `cset` control names can break if kernel control naming changes.
- Fixed volume defaults may be too high/low for some hardware revisions (distortion/noise/capture level issues).
- Missing or moved include fragments will cause partial or failed initialization.
- Only one declared use case (`HiFi`); missing specialized modes (voice, low-power, etc.) must be handled elsewhere if needed.

### Study Notes
- Next file to inspect for behavioral detail: `.../QCM6490-IDP/HiFi.conf`.
- Validate include ordering effects, since init sequencing can affect codec bring-up.
- Cross-check `ctl-remap.conf` for any control aliasing that impacts the `cset` targets.

