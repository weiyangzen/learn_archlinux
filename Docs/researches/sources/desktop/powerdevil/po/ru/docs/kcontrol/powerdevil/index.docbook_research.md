# Research: sources/desktop/powerdevil/po/ru/docs/kcontrol/powerdevil/index.docbook

Source group: `group-013306-9ab3788423a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/ru/docs/kcontrol/powerdevil/activity.png`
- **Purpose**: PNG screenshot asset for the “Настройка для комнат” section in Russian PowerDevil docs.
- **Important symbols/config**: Binary PNG stream with standard chunks (`IHDR`, `pHYs`, `IDAT`, `IEND`); no editable text metadata visible in this dump.
- **Dependencies**: Referenced by `index.docbook` via `<imagedata fileref="activity.png" format="PNG"/>`.
- **Integration role**: Visual example embedded into generated localized KDE documentation.
- **Risks**:
  - Visual content cannot be reviewed from this raw byte dump alone.
  - If UI changed in newer Plasma, screenshot may be outdated vs current behavior.
  - Binary assets are fragile for diffs/review and can bloat repo history.
- **Study notes**: Validate rendered docs to confirm image still matches Russian text and current UI labels.

## `sources/desktop/powerdevil/po/ru/docs/kcontrol/powerdevil/advanced.png`
- **Purpose**: PNG screenshot asset for the “Дополнительные параметры” section.
- **Important symbols/config**: Standard PNG chunk structure present (`IHDR`/`IDAT`/`IEND`); appears to be a full UI screenshot.
- **Dependencies**: Linked from `index.docbook` by `<imagedata fileref="advanced.png" format="PNG"/>`.
- **Integration role**: Demonstrates advanced PowerDevil settings in localized manual output.
- **Risks**:
  - Content freshness risk (docs are tagged Plasma 5.7 in the docbook).
  - Cannot verify visual correctness/accessibility without decoding the image.
- **Study notes**: Cross-check against current PowerDevil advanced settings panel and battery-threshold UI wording.

## `sources/desktop/powerdevil/po/ru/docs/kcontrol/powerdevil/energy.png`
- **Purpose**: PNG screenshot asset for the “Параметры энергосбережения” section.
- **Important symbols/config**: Valid PNG chunk pattern visible; likely the main “Energy Saving” tab screenshot.
- **Dependencies**: Referenced by `<imagedata fileref="energy.png" format="PNG"/>` in `index.docbook`.
- **Integration role**: Primary visual anchor for profile-based power settings explanation.
- **Risks**:
  - Potential mismatch between screenshot controls and current desktop versions.
  - Binary-only review makes regressions hard to spot in text-based code review.
- **Study notes**: Render and compare with runtime module behavior (AC/Battery/Low Battery tabs).

## `sources/desktop/powerdevil/po/ru/docs/kcontrol/powerdevil/index.docbook`
- **Purpose**: Russian localized DocBook article for KDE System Settings PowerDevil module documentation.
- **Important symbols/configuration**:
  - Doc type: KDE DocBook variant (`kdedbx45.dtd`).
  - Entities: `%addindex "IGNORE"`, `%Russian "INCLUDE"`.
  - Root: `<article id="powerdevil" lang="&language;">`.
  - Metadata: release `&plasma; 5.7`, date `26 августа 2016 г.`.
  - Key section IDs: `kcm_powerdevilconfig`, `energy-saving-setting`, `activity-setting`, `advanced-settings`, `powerdevilrunner`, `runnerwords`.
  - Screenshot links: `energy.png`, `activity.png`, `advanced.png`.
- **Dependencies**:
  - KDE doc toolchain/entity catalog (`&systemsettings;`, `&plasma;`, `&krunner;`, key entities).
  - Local screenshot files in same directory.
- **Integration role**:
  - Ships Russian help content for PowerDevil KCM and runner commands.
  - Connects UI concepts (profiles, activities, advanced battery levels, KRunner keywords) into structured help.
- **Risks**:
  - **Staleness**: content targets Plasma 5.7 (2016), likely diverges from modern UI/options.
  - **Keyword drift**: embedded FIXME comments indicate historical mismatch with runner keywords/source.
  - **Terminology drift**: wording and option names may no longer match translated UI strings.
- **Study notes**:
  - Compare with current upstream English doc + current `PowerDevilRunner.cpp` commands.
  - Verify section IDs and links remain consistent after any doc split/refactor.
  - If modernizing, update screenshots and metadata first, then revalidate command vocabulary.

