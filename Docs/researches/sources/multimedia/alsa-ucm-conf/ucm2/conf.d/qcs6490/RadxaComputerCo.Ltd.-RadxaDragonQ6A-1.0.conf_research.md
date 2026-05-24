# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/qcs6490/RadxaComputerCo.Ltd.-RadxaDragonQ6A-1.0.conf

Source group: `group-023177-6a00c6d44d7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/qcs6490/QCS6490-RB3Gen2.conf`
- **Purpose**: UCM2 top-level card profile for QCS6490 RB3 Gen2, exposing a single `HiFi` use case.
- **Important symbols/config**:
  - `Syntax 4`: uses modern UCM syntax.
  - `SectionUseCase."HiFi"` points to `/Qualcomm/qcs6490/QCS6490-RB3Gen2/HiFi.conf`.
  - Includes shared init/remap plus codec-specific init:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/codecs/wsa883x/init.conf`
    - `/codecs/qcom-lpass/wsa-macro/init.conf`
- **Dependencies**: Relies on referenced `HiFi.conf` and included library/codec init files being present and matching kernel control names.
- **Integration role**: Entry-point selector that binds board identity to Qualcomm + WSA speaker-path initialization chain.
- **Risks**: Missing or mismatched include files can break bring-up; no `BootSequence` means early control defaults depend entirely on included init files.
- **Study notes**: Compare with other qcs6490 board profiles to see which boards require explicit `BootSequence` vs codec init-only boot behavior.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/qcs6490/QCS6490-Radxa-Dragon-Q6A.conf`
- **Purpose**: UCM2 profile for Radxa Dragon Q6A on QCS6490, with `HiFi` path plus explicit boot-time mixer settings.
- **Important symbols/config**:
  - `SectionUseCase."HiFi"` -> `/Qualcomm/qcs6490/QCS6490-Radxa-Dragon-Q6A/HiFi.conf`.
  - `BootSequence` sets:
    - `HPHL Volume = 2`
    - `HPHR Volume = 2`
    - `ADC2 Volume = 10`
  - Includes:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/codecs/wcd938x/init.conf`
    - `/codecs/qcom-lpass/rx-macro/init.conf`
- **Dependencies**: Depends on WCD938x and LPASS RX macro init fragments; mixer control names in `cset` must exist exactly.
- **Integration role**: Board-specific overlay that combines common card init with analog codec + RX macro startup tuning.
- **Risks**: Hardcoded volumes can be wrong across hardware revisions/kernel changes; failing `cset` names may cause partial init or degraded capture/playback.
- **Study notes**: This file is functionally mirrored by the vendor-named alias file below; consistency between both should be maintained.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/qcs6490/QCS6490-Thundercomm-RubikPi3.conf`
- **Purpose**: Minimal UCM2 profile for Thundercomm RubikPi3 on QCS6490 with only `HiFi` and common includes.
- **Important symbols/config**:
  - `SectionUseCase."HiFi"` -> `/Qualcomm/qcs6490/QCS6490-Thundercomm-RubikPi3/HiFi.conf`.
  - Includes only:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
- **Dependencies**: Heavily depends on `HiFi.conf` to carry board/codec specifics, since no codec init includes are declared here.
- **Integration role**: Lightweight dispatcher profile; likely relies on generic or downstream-defined behavior in referenced `HiFi.conf`.
- **Risks**: If codec-specific init is actually required but absent from `HiFi.conf`, audio routes may not initialize correctly.
- **Study notes**: Check the referenced `HiFi.conf` for hidden complexity; this top file alone is intentionally sparse.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/qcs6490/RadxaComputerCo.Ltd.-RadxaDragonQ6A-1.0.conf`
- **Purpose**: Alternate board-identification profile (likely DMI/vendor-string based) mapping to the same Radxa Dragon Q6A audio setup.
- **Important symbols/config**:
  - Same `HiFi` target as `QCS6490-Radxa-Dragon-Q6A.conf`.
  - Same `BootSequence` mixer writes (`HPHL/HPHR/ADC2`).
  - Same include set (`card-init`, `ctl-remap`, `wcd938x`, `rx-macro`).
- **Dependencies**: Identical dependency surface to the other Radxa file; both must track same downstream files.
- **Integration role**: Compatibility alias so different card/board naming schemes resolve to the same UCM behavior.
- **Risks**: Config drift risk if one Radxa file changes and the other does not; duplicated logic increases maintenance burden.
- **Study notes**: Treat these two Radxa files as a pair during audits and updates; consider deduplication patterns if UCM supports indirection.

