# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/glymur/GLYMUR-CRD.conf

Source group: `group-023159-bdfc5f735c71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/glymur/GLYMUR-CRD.conf`

### Purpose
Defines the top-level ALSA UCM card profile for the `glymur` card, selecting available use cases and pulling in shared/init fragments required for bring-up.

### Important symbols/configuration
- `Syntax 4`
  - Declares UCM syntax version expected by parser.
- `SectionUseCase."HiFi"`
  - Exposes a `HiFi` use case.
  - `File "/Qualcomm/glymur/HiFi.conf"` delegates detailed routing/device logic to that file.
  - `Comment "HiFi quality Music."` user-facing description.
- Include directives:
  - `Include.card-init.File "/lib/card-init.conf"`
  - `Include.ctl-remap.File "/lib/ctl-remap.conf"`
  - `Include.wsa-init.File "/codecs/wsa884x/four-speakers/init.conf"`
  - `Include.wsam-init.File "/codecs/qcom-lpass/wsa-macro/four-speakers/init.conf"`

### Dependencies
- Direct dependency on referenced UCM fragments:
  - Qualcomm card-specific use case: `/Qualcomm/glymur/HiFi.conf`
  - Shared library fragments under `/lib/`
  - Codec/speaker init fragments under `/codecs/...`
- Runtime dependency on ALSA UCM2 loader supporting syntax 4 and these include paths.

### Integration role
Acts as an entry-point card descriptor in `ucm2/conf.d/glymur/`, wiring together:
1. A named user use case (`HiFi`), and
2. Low-level initialization/remap includes for controls and speaker codec macros.

This file is orchestration/glue; functional audio behavior is mostly defined in included files.

### Risks
- Missing/renamed include files will break profile load or leave hardware uninitialized.
- Tight coupling to Qualcomm-specific path layout may reduce portability.
- Four-speaker init fragments imply hardware assumptions; mismatched hardware variants could misconfigure audio paths.

### Study notes
- Next key file to inspect for behavior is `/Qualcomm/glymur/HiFi.conf` (actual verbs/devices/routes).
- Validate whether `wsa884x` + `wsa-macro` includes are both required for this board variant or conditional elsewhere.
- Confirm how `card-init.conf` and `ctl-remap.conf` interact with card-specific control names.

